import csv
import json
import unittest
from collections import Counter
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from catiss.partition import BASE, OUTPUT as PARTITIONS, partition
from catiss.prepare import prepare, sha256
from catiss.scenarios import faults, generate, plan, quotas, transform

RESULTS = Path("results/etapa-4")


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


class ScenarioTests(unittest.TestCase):
    def test_shortage_before_any_draw(self):
        pool = [{"labels": "0", "period": "antes_2021"}] * 3004
        with self.assertRaisesRegex(ValueError, "3004 disponíveis para 3005"):
            plan(pool, 3, 1200, [5014, 4130, 867])

    def test_rounding_ties(self):
        self.assertEqual(list(quotas(3, 5, [1, 1, 1]).values()), [2, 2, 1])

    def test_rejects_unverified_source(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / "base.csv"
            path.write_text("alterado", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                generate(root / "lotes", base=path)
            self.assertFalse((root / "lotes").exists())

    def test_individual_faults_preserve_source(self):
        row = {"id": "1", "text": "texto", "labels": "2"}
        original = row.copy()
        self.assertNotIn("text", transform(row, "texto_ausente"))
        self.assertEqual(transform(row, "texto_vazio")["text"], "")
        self.assertEqual(transform(row, "rotulo_invalido")["labels"], -1)
        self.assertEqual(row, original)
        with self.assertRaises(ValueError):
            transform(row, "desconhecida")
        with self.assertRaises(ValueError):
            faults(14, np.random.default_rng(10))


class ScenarioEvidenceTests(unittest.TestCase):
    def test_reproduce_and_inspect_all_pairs(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            base, partitions = BASE, PARTITIONS
            if not base.exists():
                prepare(output=root / "base")
                base = root / "base/base.csv"
            if not all((partitions / f"{p}.csv").exists()
                       for p in ("validacao", "auditoria", "referencia")):
                partitions = root / "particoes"
                partition(base, partitions)
            output = root / "lotes"
            report = generate(output, base, partitions)
            expected = json.loads((RESULTS / "cenarios.json").read_text(encoding="utf-8"))
            for key in ("fontes_sha256", "classes_referencia", "capacidade",
                        "reutilizacao", "lotes_csv_sha256"):
                self.assertEqual(report[key], expected[key])
            index = read_csv(RESULTS / "lotes.csv")
            self.assertEqual(index, read_csv(output / "lotes.csv"))
            source = {row["id"]: row for row in read_csv(base)}
            self.check_batches(index, output, source, partitions, report)

    def check_batches(self, index, output, source, partitions, report):
        self.assertEqual(len(index), 60)
        by_key = {(r["particao"], r["cenario"], int(r["replica"])): r for r in index}
        totals = {}
        for part, size, initial in [("validacao", 600, 100), ("auditoria", 1200, 200)]:
            allowed = {row["id"] for row in read_csv(partitions / f"{part}.csv")}
            groups = {}
            for s in range(6):
                scenario = f"S{s}"
                used = set()
                for r in range(1, 6):
                    with self.subTest(part=part, scenario=scenario, replica=r):
                        info = by_key[part, scenario, r]
                        self.assertEqual(int(info["semente"]), initial + 5*s + r - 1)
                        stem = f"{part}/s{s}-r{r}"
                        path = output / f"{stem}.jsonl"
                        manifest = output / f"manifestos/{stem}.json"
                        self.assertEqual(sha256(path), info["lote_sha256"])
                        self.assertEqual(sha256(manifest), info["manifesto_sha256"])
                        meta = json.loads(manifest.read_text(encoding="utf-8"))
                        for key, value in info.items():
                            if key != "manifesto_sha256":
                                self.assertEqual(str(meta[key]), value)
                        with path.open(encoding="utf-8") as stream:
                            items = [json.loads(line) for line in stream]
                        ids = [row["id"] for row in items]
                        self.assertEqual(ids, meta["ids"])
                        self.assertEqual(len(ids), size)
                        self.assertEqual(len(set(ids)), size)
                        self.assertTrue(set(ids) <= allowed)
                        self.assertTrue(used.isdisjoint(ids))
                        used.update(ids)
                        self.check_contents(items, source, meta, s, size)
                groups[scenario] = used
            totals[part] = Counter(key for group in groups.values() for key in group)
            reuse = report["reutilizacao"][part]
            self.assertEqual(len(totals[part]), reuse["ids_distintos"])
            self.assertEqual(sum(v > 1 for v in totals[part].values()), reuse["ids_em_varios_cenarios"])
            for a, b in combinations(groups, 2):
                self.assertEqual(len(groups[a] & groups[b]), reuse["intersecoes"][f"{a}_{b}"])
        self.assertTrue(set(totals["validacao"]).isdisjoint(totals["auditoria"]))
        texts = {part: {source[k]["text"] for k in ids} for part, ids in totals.items()}
        self.assertTrue(texts["validacao"].isdisjoint(texts["auditoria"]))

    def check_contents(self, items, source, meta, scenario, size):
        observed = []
        strata = Counter()
        for line, item in enumerate(items, 1):
            row = source[item["id"]]
            label = int(row["labels"])
            strata[int(row["year"]) < 2021, label] += 1
            expected = {"id": row["id"], "labels": label, "text": row["text"]}
            if "text" not in item:
                fault = "texto_ausente"
                del expected["text"]
            elif item["text"] == "":
                fault = "texto_vazio"
                expected["text"] = ""
            elif item["labels"] == -1:
                fault = "rotulo_invalido"
                expected["labels"] = -1
            else:
                fault = None
            self.assertEqual(item, expected)
            if fault:
                observed.append({"linha": line, "id": row["id"], "tipo": fault})
        self.assertEqual(observed, meta["transformacoes"])
        count = Counter(change["tipo"] for change in observed)
        for fault in ("texto_vazio", "texto_ausente", "rotulo_invalido"):
            self.assertEqual(count[fault], size // 15 if scenario == 1 else 0)
            self.assertEqual(count[fault], meta[fault])

        old, recent = [[strata[p, i] for i in range(3)] for p in (True, False)]
        labels = [a+b for a, b in zip(old, recent)]
        self.assertEqual(labels, [meta[f"classe_{i}_origem"] for i in range(3)])
        self.assertEqual([sum(old), sum(recent)], [meta["antes_2021"], meta["2021"]])
        if scenario == 2:
            self.assertEqual(old, recent)
            self.assertEqual(old, [150, 124, 26] if size == 600 else [300, 248, 52])
        elif scenario == 3:
            self.assertEqual(sum(recent), 0)
            self.assertEqual(old, [300, 248, 52] if size == 600 else [601, 495, 104])
        elif scenario == 4:
            self.assertEqual(labels, [size * 3 // 4, size // 8, size // 8])
        elif scenario == 5:
            self.assertEqual(labels, [size * 9 // 10, size // 20, size // 20])
