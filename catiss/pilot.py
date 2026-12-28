"""Lote exclusivo do piloto e seleção do artefato (R03, § 3.2.3)."""

import json
from fractions import Fraction
from pathlib import Path
from statistics import median

import pandas as pd
from sklearn.model_selection import train_test_split

from .partition import BASE, OUTPUT, SEED, counts
from .prepare import sha256

ROOT = Path("artifacts/etapa-3")
REPORT = Path("results/etapa-2/particionamento.json")
NAMES = ("pytorch-fp32", "onnx-fp32", "onnx-int8")
METRICS = ("macro_f1", "recall_bug", "recall_melhoria", "recall_duvida")
LIMIT = Fraction(1, 100)


def sample(base=BASE, pilot=OUTPUT / "piloto.csv", report=REPORT):
    prior = json.loads(report.read_text(encoding="utf-8"))
    if sha256(pilot) != prior["particoes"]["piloto"]["sha256"]:
        raise ValueError("Manifesto do piloto divergente da etapa 2")
    if sha256(base) != prior["base_sha256"]:
        raise ValueError("Base divergente da etapa 2")
    pool = pd.read_csv(pilot, dtype=str, keep_default_na=False).sort_values("id")
    if not pool.id.is_unique or len(pool) != prior["particoes"]["piloto"]["registros"]:
        raise ValueError("IDs duplicados ou contagem incorreta no piloto")
    _, batch = train_test_split(
        pool, test_size=600, stratify=pool.labels + "_" + pool.period, random_state=SEED
    )
    columns = ["id", "source_record", "labels", "text"]
    data = pd.read_csv(base, usecols=columns, dtype=str, keep_default_na=False)
    result = batch.merge(data, how="left", validate="one_to_one", sort=False)
    if result.text.isna().any() or not result.text.is_unique:
        raise ValueError("Texto repetido ou registro do piloto sem correspondência")
    return result


def schedule():
    for i in range(3):
        for position, name in enumerate(NAMES[i:] + NAMES[:i], 1):
            yield i + 1, position, name


def scores(truth, predictions):
    """Usa frações para que uma perda de exatamente 0,01 seja aceita."""
    if set(truth) != {0, 1, 2} or not set(predictions) <= {0, 1, 2}:
        raise ValueError("Classe ausente no lote ou predição inválida")
    matrix = [[0] * 3 for _ in range(3)]
    for actual, predicted in zip(truth, predictions, strict=True):
        matrix[actual][predicted] += 1
    f1, recall = [], []
    for i, row in enumerate(matrix):
        hits = row[i]
        recall.append(Fraction(hits, sum(row)))
        f1.append(Fraction(2 * hits, sum(row) + sum(r[i] for r in matrix)))
    return dict(zip(METRICS, [sum(f1) / 3, *recall])), matrix


def select(runs, metrics):
    """Exige predições estáveis antes de comparar o custo das alternativas."""
    original = NAMES[0]
    summary = {}
    for name in NAMES:
        group = [run for run in runs if run["modelo"] == name]
        if name != original and any("erro" in run for run in group):
            summary[name] = {"elegivel": False, "motivo": "incompatibilidade"}
            continue
        if sorted(run["repeticao"] for run in group) != [1, 2, 3]:
            raise ValueError("Repetições incompletas")
        if len({run["predicoes_sha256"] for run in group}) != 1:
            raise ValueError(f"Predições divergentes entre repetições de {name}")
        losses = {key: metrics[original][key] - metrics[name][key] for key in METRICS}
        summary[name] = {
            "elegivel": all(delta <= LIMIT for delta in losses.values()),
            "original_menos_alternativa": {k: float(v) for k, v in losses.items()},
            "mediana_ns": median(run["duracao_ns"] for run in group),
            "pico_bytes": max(run["pico_bytes"] for run in group),
        }
    ranking = {
        name: (row["mediana_ns"], row["pico_bytes"])
        for name, row in summary.items() if row["elegivel"]
    }
    best = [name for name, cost in ranking.items() if cost == min(ranking.values())]
    if len(best) > 1 and original not in best:
        raise ValueError("Empate apenas entre otimizações. Consultar o autor (P07).")
    return best[0], summary


if __name__ == "__main__":
    batch = sample()
    print(counts(batch))
