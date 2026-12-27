"""Etapa 2 — divisão estratificada da base consolidada (TCC, § 3.2.2)."""

import json
import platform
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd
import sklearn
from sklearn.model_selection import train_test_split

from .prepare import sha256

BASE = Path("artifacts/etapa-1/base.csv")
CLEANING = Path("results/etapa-1/limpeza.json")
OUTPUT = Path("artifacts/etapa-2")
SEED = 42
PERIODS = ("antes_2021", "2021")
CLASSES = ("0", "1", "2")


def apportion(total, weights):
    """Maiores restos com aritmética inteira e desempate na ordem dos pesos."""
    denominator = sum(weights)
    counts = [total * w // denominator for w in weights]
    order = sorted(range(len(weights)), key=lambda i: -(total * weights[i] % denominator))
    for i in order[:total - sum(counts)]:
        counts[i] += 1
    return counts


def sizes(total):
    reference_pool, validation, audit = apportion(total, [30, 30, 40])
    # 5%, 12,5% e 12,5% da base equivalem a pesos 2:5:5 dentro dos 30%.
    pilot, reference, calibration = apportion(reference_pool, [2, 5, 5])
    return {
        "piloto": pilot,
        "referencia": reference,
        "calibracao": calibration,
        "validacao": validation,
        "auditoria": audit,
    }


def split(base):
    if not base.id.is_unique or not base.text.is_unique:
        raise ValueError("ID ou texto duplicado na base consolidada")
    if not base.labels.isin(CLASSES).all() or not base.year.between(2007, 2021).all():
        raise ValueError("Classe ou ano fora da base descrita no TCC")

    pool = base.sort_values("id").copy()
    pool["period"] = np.where(pool.year < 2021, *PERIODS)
    targets = sizes(len(pool))
    parts = {}
    for name in ("auditoria", "validacao", "piloto", "calibracao"):
        strata = pool.labels + "_" + pool.period
        pool, selected = train_test_split(
            pool, test_size=targets[name], stratify=strata, random_state=SEED
        )
        parts[name] = selected
    parts["referencia"] = pool
    return {name: parts[name].sort_values("id") for name in targets}


def intersections(base, parts):
    """Exige uma cobertura completa e disjunta, inclusive para o texto literal."""
    for column in ("id", "text"):
        combined = pd.concat([part[column] for part in parts.values()], ignore_index=True)
        if not combined.is_unique or set(combined) != set(base[column]):
            raise ValueError(f"Cobertura incompleta ou sobreposição em {column}")
    sets = {
        name: {key: set(part[key]) for key in ("id", "text", "repository")}
        for name, part in parts.items()
    }
    return {
        f"{a}__{b}": {key: len(sets[a][key] & sets[b][key]) for key in sets[a]}
        for a, b in combinations(parts, 2)
    }


def counts(part):
    grouped = part.groupby(["labels", "period"]).size()
    return {
        label: {p: int(grouped.get((label, p), 0)) for p in PERIODS}
        for label in CLASSES
    }


def partition(source=BASE, output=OUTPUT, cleaning=CLEANING):
    expected = json.loads(cleaning.read_text(encoding="utf-8"))
    digest = sha256(source)
    if digest != expected["sha256"]["base.csv"]:
        raise ValueError("SHA-256 da base diverge do relatório da etapa 1")
    base = pd.read_csv(source, dtype={"id": str, "labels": str}, keep_default_na=False)
    if len(base) != expected["consolidada"]["registros"]:
        raise ValueError("Contagem divergente da etapa 1")

    parts = split(base)
    report = {
        "base_sha256": digest,
        "registros": len(base),
        "semente": SEED,
        "python": platform.python_version(),
        "numpy": np.__version__,
        "pandas": pd.__version__,
        "scikit-learn": sklearn.__version__,
        "intersecoes": intersections(base, parts),
        "particoes": {},
    }
    output.mkdir(parents=True, exist_ok=True)
    for name, part in parts.items():
        path = output / f"{name}.csv"
        part.to_csv(
            path, columns=["id", "source_record", "labels", "period"],
            index=False, lineterminator="\n",
        )
        report["particoes"][name] = {
            "registros": len(part),
            "repositorios": part.repository.nunique(),
            "estratos": counts(part),
            "sha256": sha256(path),
        }
    (output / "particionamento.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
    return report


if __name__ == "__main__":
    for name, data in partition()["particoes"].items():
        print(f"{name}: {data['registros']} registros")
