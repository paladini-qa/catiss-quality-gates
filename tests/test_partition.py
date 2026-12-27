import csv
import json
import unittest
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory

import pandas as pd

from catiss.partition import BASE, CLASSES, PERIODS, apportion, intersections, partition, sizes, split
from catiss.prepare import prepare, sha256


def fixture():
    return pd.DataFrame([
        {
            "id": str(i),
            "text": f"issue {i}",
            "labels": str(i % 3),
            "year": 2020 if i % 6 < 3 else 2021,
            "repository": "org/projeto",
        }
        for i in range(1200)
    ])


class PartitionTests(unittest.TestCase):
    def test_rounding_preserves_both_levels_and_breaks_ties_in_order(self):
        self.assertEqual(apportion(80084, [30, 30, 40]), [24025, 24025, 32034])
        self.assertEqual(sizes(80084), {
            "piloto": 4004, "referencia": 10011, "calibracao": 10010,
            "validacao": 24025, "auditoria": 32034,
        })
        for n in range(1, 121):
            self.assertEqual(sum(sizes(n).values()), n)

    def test_joint_stratification_and_order_independence(self):
        base = fixture()
        parts = split(base)
        again = split(base.iloc[::-1])
        for name, df in parts.items():
            self.assertEqual(len(df), sizes(len(base))[name])
            self.assertEqual(df.id.tolist(), again[name].id.tolist())
            grouped = df.groupby(["labels", "period"]).size()
            self.assertEqual(len(grouped), 6)
            self.assertTrue((grouped == len(df) // 6).all())
        for shared in intersections(base, parts).values():
            self.assertEqual(shared, {"id": 0, "text": 0, "repository": 1})

    def test_invalid_input_is_not_silently_assigned(self):
        for field, value in [("id", "1"), ("text", "issue 1"), ("year", 2022), ("labels", "3")]:
            base = fixture()
            base.loc[0, field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                split(base)

    def test_missing_records_and_overlap_are_rejected(self):
        base = fixture()
        parts = split(base)
        for field in ("id", "text"):
            modified = parts["piloto"].copy()
            modified.loc[modified.index[0], field] = parts["auditoria"][field].iloc[0]
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, field):
                intersections(base, {**parts, "piloto": modified})
        with self.assertRaises(ValueError):
            intersections(base, {**parts, "piloto": parts["piloto"].iloc[1:]})

    def test_digest_checked_before_writing(self):
        with TemporaryDirectory() as temp:
            source = Path(temp) / "base.csv"
            source.write_text("alterado")
            output = Path(temp) / "resultado"
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                partition(source, output)
            self.assertFalse(output.exists())


class DatasetTests(unittest.TestCase):
    def test_manifest_coverage_and_reproducibility(self):
        expected = json.loads(Path("results/etapa-2/particionamento.json").read_text())
        with TemporaryDirectory() as temp:
            root = Path(temp)
            source = BASE
            if not source.exists():
                prepare(output=root / "input")
                source = root / "input/base.csv"
            report = partition(source, root)
            self.assertEqual(report["semente"], 42)
            self.assertEqual(report["particoes"], expected["particoes"])
            self.assertEqual(report["intersecoes"], expected["intersecoes"])
            self.assertEqual(len(report["intersecoes"]), 10)
            with source.open(encoding="utf-8", newline="") as stream:
                rows = {r["id"]: r for r in csv.DictReader(stream)}
            self.assertEqual(len(rows), 80084)
            texts = set()
            for name, data in report["particoes"].items():
                path = root / f"{name}.csv"
                self.assertEqual(sha256(path), data["sha256"])
                observed = Counter()
                with path.open(encoding="utf-8", newline="") as stream:
                    for record in csv.DictReader(stream):
                        original = rows.pop(record["id"])
                        texts.add(original["text"])
                        self.assertEqual(record["source_record"], original["source_record"])
                        self.assertEqual(record["labels"], original["labels"])
                        period = "2021" if original["year"] == "2021" else "antes_2021"
                        self.assertEqual(record["period"], period)
                        observed[record["labels"], period] += 1
                self.assertEqual(sum(observed.values()), data["registros"])
                for label in CLASSES:
                    for period in PERIODS:
                        self.assertEqual(observed[label, period], data["estratos"][label][period])
            self.assertFalse(rows)
            self.assertEqual(len(texts), 80084)

    def test_available_counts_for_planned_samples(self):
        # Verifica apenas a capacidade. Nenhum lote experimental é sorteado aqui.
        parts = json.loads(Path("results/etapa-2/particionamento.json").read_text())["particoes"]
        self.assertGreaterEqual(parts["piloto"]["registros"], 600)
        self.assertGreaterEqual(parts["calibracao"]["registros"], 6000)
        self.assertGreaterEqual(parts["validacao"]["registros"], 6000)
        reference = [sum(parts["referencia"]["estratos"][k].values()) for k in CLASSES]
        for name, n in [("validacao", 600), ("auditoria", 1200)]:
            strata = parts[name]["estratos"]
            self.assertGreaterEqual(parts[name]["registros"], 5 * n)  # S0 e S1
            for size, periods in [(n // 2, PERIODS), (n, ["antes_2021"])]:  # S2 e S3
                for label, quota in zip(CLASSES, apportion(size, reference), strict=True):
                    for period in periods:
                        self.assertGreaterEqual(strata[label][period], 5 * quota)
            for weights in ([75, 12.5, 12.5], [90, 5, 5]):  # S4 e S5
                for label, percent in zip(CLASSES, weights, strict=True):
                    self.assertGreaterEqual(sum(strata[label].values()), 5 * n * percent / 100)
