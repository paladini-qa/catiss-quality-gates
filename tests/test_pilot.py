import json
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import f1_score, recall_score

from catiss.benchmark import verify_files
from catiss.inference import FILES, LENGTH, predict
from catiss.pilot import LIMIT, METRICS, NAMES, ROOT, sample, schedule, scores, select
from catiss.prepare import sha256


class PilotTests(unittest.TestCase):
    def test_isolation_and_digest(self):
        with tempfile.TemporaryDirectory() as tmp:
            base, pilot, report = (Path(tmp) / name for name in ("base", "pilot", "report"))
            rows = pd.DataFrame({
                "id": [str(i) for i in range(606)],
                "source_record": range(606),
                "labels": [0, 1, 2] * 202,
                "period": ["antes_2021", "2021"] * 303,
            })
            rows.to_csv(pilot, index=False)
            rows.loc[606] = ["fora", 606, 0, "2021"]
            rows["text"] = "texto " + rows.id
            rows.drop(columns="period").to_csv(base, index=False)
            report.write_text(json.dumps({
                "base_sha256": sha256(base),
                "particoes": {"piloto": {"registros": 606, "sha256": sha256(pilot)}},
            }))
            lot = sample(base, pilot, report)
            self.assertTrue(lot.equals(sample(base, pilot, report)))
            self.assertNotIn("fora", lot.id.values)
            self.assertEqual(lot.groupby(["labels", "period"]).size().tolist(), [100] * 6)
            pilot.write_text("corrompido")
            with self.assertRaises(ValueError):
                sample(base, pilot, report)

    def test_only_features_reach_model_and_partial_batch(self):
        sizes = []

        def forward(inputs):
            sizes.append(len(inputs["input_ids"]))
            return np.tile([1, 2, 0], (sizes[-1], 1))

        features = dict.fromkeys(["input_ids", "attention_mask"], np.ones((101, LENGTH)))
        self.assertEqual(predict(forward, features), [1] * 101)
        self.assertEqual(sizes, [100, 1])
        with self.assertRaises(ValueError):
            predict(forward, dict(features, labels=[0] * 101))
        with self.assertRaises(ValueError):
            predict(lambda _: np.full((100, 3), np.nan), features)

    def test_metrics_and_invalid_records(self):
        result, matrix = scores([0, 0, 1, 2], [0, 1, 0, 0])
        self.assertEqual(matrix[0], [1, 1, 0])
        self.assertEqual(result["macro_f1"], Fraction(2, 15))
        self.assertEqual(result["recall_bug"], Fraction(1, 2))
        self.assertEqual(result["recall_duvida"], 0)
        for truth, preds in [([0, 1], [0, 1]), ([0, 1, 2], [0, 1]), ([0, 1, 2], [0, 1, 3])]:
            with self.assertRaises(ValueError):
                scores(truth, preds)


class SelectionTests(unittest.TestCase):
    def setUp(self):
        self.runs = [
            dict(modelo=name, repeticao=i, ordem=j, predicoes_sha256=name,
                 duracao_ns=10, pico_bytes=5)
            for i, j, name in schedule()
        ]
        self.metrics = {name: dict.fromkeys(METRICS, Fraction(3, 4)) for name in NAMES}

    def test_rotation_and_ties(self):
        self.assertEqual(len(self.runs), 9)
        for name in NAMES:
            self.assertEqual(sorted(r["ordem"] for r in self.runs if r["modelo"] == name), [1, 2, 3])
        self.assertEqual(select(self.runs, self.metrics)[0], NAMES[0])
        self.runs[0]["pico_bytes"] = 8
        with self.assertRaisesRegex(ValueError, "Empate"):
            select(self.runs, self.metrics)
        self.runs[2]["pico_bytes"] = 7
        self.assertEqual(select(self.runs, self.metrics)[0], NAMES[1])

    def test_individual_losses_equality_and_median(self):
        for run in self.runs:
            if run["modelo"] == NAMES[2]:
                run["duracao_ns"] = [9, 7, 100][run["repeticao"] - 1]
        for key in METRICS:
            baseline = self.metrics[NAMES[0]][key]
            for loss, expected in [(LIMIT, 2), (LIMIT + Fraction(1, 100000), 0), (-2 * LIMIT, 2)]:
                self.metrics[NAMES[2]][key] = baseline - loss
                self.assertEqual(select(self.runs, self.metrics)[0], NAMES[expected])
            self.metrics[NAMES[2]][key] = baseline

    def test_incompatible_optimizations_and_unstable_predictions(self):
        for run in self.runs:
            if run["modelo"] != NAMES[0]:
                run["erro"] = "incompatível"
        self.assertEqual(select(self.runs, self.metrics)[0], NAMES[0])
        self.runs[0]["predicoes_sha256"] = "outro"
        with self.assertRaisesRegex(ValueError, "divergentes"):
            select(self.runs, self.metrics)


class EvidenceTests(unittest.TestCase):
    report = Path("results/etapa-3/piloto.json")

    def test_replay_selection_from_confusion_matrices(self):
        report = json.loads(self.report.read_text(encoding="utf-8"))
        runs = report["execucoes"]
        self.assertEqual([(r["repeticao"], r["ordem"], r["modelo"]) for r in runs], list(schedule()))
        metrics = {}
        for run in runs:
            truth, predictions = [], []
            for i, row in enumerate(run["matriz"]):
                for j, n in enumerate(row):
                    truth.extend([i] * n)
                    predictions.extend([j] * n)
            self.assertEqual(len(truth), 600)
            values, _ = scores(truth, predictions)
            metrics[run["modelo"]] = values
            independent = [f1_score(truth, predictions, average="macro"),
                           *recall_score(truth, predictions, average=None)]
            for key, expected in zip(METRICS, independent, strict=True):
                self.assertAlmostEqual(run["metricas"][key], expected)
                self.assertEqual(run["metricas"][key], float(values[key]))
        winner, summary = select(runs, metrics)
        self.assertEqual(summary, report["comparacao"])
        self.assertEqual(report["congelado"], {
            "modelo": winner, "arquivo": FILES[winner],
            "sha256": report["arquivos_sha256"][FILES[winner]],
        })

    @unittest.skipUnless((ROOT / "piloto.json").exists(), "Artefatos locais do piloto ausentes")
    def test_local_predictions_and_frozen_model(self):
        report = json.loads(self.report.read_text(encoding="utf-8"))
        verify_files(ROOT, report)
        batch = sample().drop(columns="text")
        self.assertEqual(batch.to_csv(index=False, lineterminator="\n"),
                         (ROOT / "lote.csv").read_text(encoding="utf-8"))
        for run in report["execucoes"]:
            path = ROOT / f"{run['repeticao']}-{run['modelo']}.json"
            self.assertEqual(sha256(path), run["predicoes_sha256"])
            predictions = json.loads(path.read_text())
            _, matrix = scores(batch.labels.astype(int).tolist(), predictions)
            self.assertEqual(matrix, run["matriz"])
