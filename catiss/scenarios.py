"""Etapa 4 — montagem dos pares de validação e auditoria (R04, § 3.2.4)."""

import csv
import json
import platform
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

import numpy as np

from .partition import BASE, CLASSES, OUTPUT as PARTITIONS, PERIODS, apportion
from .prepare import sha256

REPORT = Path("results/etapa-2/particionamento.json")
OUTPUT = Path("artifacts/etapa-4")
PARTS = {"validacao": (600, 100), "auditoria": (1200, 200)}
REPLICAS = 5
FAULTS = ("texto_vazio", "texto_ausente", "rotulo_invalido")


def load_inputs(base, partitions):
    report = json.loads(REPORT.read_text(encoding="utf-8"))
    if sha256(base) != report["base_sha256"]:
        raise ValueError("SHA-256 da base divergente da etapa 2")
    with base.open(encoding="utf-8", newline="") as stream:
        records = {row["id"]: row for row in csv.DictReader(stream)}
    if len(records) != report["registros"] or len({r["text"] for r in records.values()}) != len(records):
        raise ValueError("IDs ou textos duplicados na base")

    pools = {}
    seen = set()
    for part in ("referencia", *PARTS):
        path = partitions / f"{part}.csv"
        expected = report["particoes"][part]
        if sha256(path) != expected["sha256"]:
            raise ValueError(f"SHA-256 divergente em {part}")
        with path.open(encoding="utf-8", newline="") as stream:
            pool = sorted(csv.DictReader(stream), key=lambda row: row["id"])
        for row in pool:
            key = row["id"]
            original = records[key]
            period = PERIODS[int(original["year"] == "2021")]
            if (key in seen or row["period"] != period or row["labels"] not in CLASSES
                    or any(row[k] != original[k] for k in ("source_record", "labels"))):
                raise ValueError(f"Registro duplicado ou incompatível em {part}: {key}")
            seen.add(key)
        pools[part] = pool
    sources = {"base": report["base_sha256"]}
    sources.update({name: report["particoes"][name]["sha256"] for name in pools})
    return records, pools, sources


def quotas(scenario, size, reference):
    """Cada chave representa (classe, período). None deixa a dimensão livre."""
    if scenario in (0, 1):
        return {(None, None): size}
    if scenario in (2, 3):
        periods = PERIODS if scenario == 2 else PERIODS[:1]
        amounts = apportion(size // len(periods), reference)
        return {(k, p): n for p in periods for k, n in zip(CLASSES, amounts, strict=True)}
    weights = {4: (6, 1, 1), 5: (18, 1, 1)}[scenario]
    return {(k, None): n for k, n in zip(CLASSES, apportion(size, weights), strict=True)}


def plan(pool, scenario, size, reference):
    targets = quotas(scenario, size, reference)
    groups = {key: [] for key in targets}
    for row in pool:
        key = (row["labels"] if scenario >= 2 else None,
               row["period"] if scenario in (2, 3) else None)
        if key in groups:
            groups[key].append(row)
    capacity = {}
    for key, n in targets.items():
        required = REPLICAS * n
        available = len(groups[key])
        if available < required:
            raise ValueError(f"S{scenario} {key}: {available} disponíveis para {required} solicitados")
        name = "/".join(value or "*" for value in key)
        capacity[name] = {"disponiveis": available, "necessarios": required}
    return targets, groups, capacity


def draw(targets, groups, rng):
    """Retira os registros sorteados do conjunto disponível para a próxima réplica."""
    batch = []
    for key, n in targets.items():
        group = groups[key]
        order = rng.permutation(len(group))
        batch.extend(group[i] for i in order[:n])
        groups[key] = [group[i] for i in order[n:]]
    rng.shuffle(batch)
    return batch


def faults(size, rng):
    if size % 15:
        raise ValueError("Não é possível dividir 20% em três grupos iguais")
    each = size // 15
    positions = rng.permutation(size)[:3 * each]
    return {int(pos): FAULTS[i // each] for i, pos in enumerate(positions)}


def transform(original, fault):
    item = {"id": original["id"], "text": original["text"], "labels": int(original["labels"])}
    if fault == "texto_vazio":
        item["text"] = ""
    elif fault == "texto_ausente":
        del item["text"]
    elif fault == "rotulo_invalido":
        item["labels"] = -1
    elif fault is not None:
        raise ValueError(f"Falha desconhecida: {fault}")
    return item


def save_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8", newline="\n")


def save_batch(output, part, scenario, replica, seed, batch, changes, records):
    stem = f"{part}/s{scenario}-r{replica}"
    path = output / f"{stem}.jsonl"
    manifest = output / f"manifestos/{stem}.json"
    identifiers = [row["id"] for row in batch]
    with path.open("w", encoding="utf-8", newline="\n") as stream:
        for i, key in enumerate(identifiers):
            item = transform(records[key], changes.get(i))
            stream.write(json.dumps(item, ensure_ascii=False) + "\n")
    labels = Counter(row["labels"] for row in batch)
    periods = Counter(row["period"] for row in batch)
    violations = Counter(changes.values())
    summary = {
        "particao": part, "cenario": f"S{scenario}", "replica": replica,
        "semente": seed, "registros": len(batch),
        **{f"classe_{k}_origem": labels[k] for k in CLASSES},
        **{p: periods[p] for p in PERIODS},
        **{fault: violations[fault] for fault in FAULTS},
        "lote_sha256": sha256(path),
    }
    save_json(manifest, {
        **summary, "ids": identifiers,
        "transformacoes": [
            {"linha": i + 1, "id": identifiers[i], "tipo": fault}
            for i, fault in sorted(changes.items())
        ],
    })
    return {**summary, "manifesto_sha256": sha256(manifest)}


def reuse(ids):
    frequency = Counter(key for group in ids.values() for key in group)
    return {
        "ocorrencias": frequency.total(),
        "ids_distintos": len(frequency),
        "ids_em_varios_cenarios": sum(n > 1 for n in frequency.values()),
        "intersecoes": {f"{a}_{b}": len(ids[a] & ids[b]) for a, b in combinations(ids, 2)},
    }


def generate(output=OUTPUT, base=BASE, partitions=PARTITIONS):
    records, pools, sources = load_inputs(base, partitions)
    labels = Counter(row["labels"] for row in pools["referencia"])
    reference = [labels[k] for k in CLASSES]
    # Conferir todas as cotas antes de gravar qualquer lote.
    plans = {(part, s): plan(pools[part], s, size, reference)
             for part, (size, _) in PARTS.items() for s in range(6)}
    report = {
        "python": platform.python_version(), "numpy": np.__version__,
        "gerador": "PCG64", "fontes_sha256": sources, "classes_referencia": reference,
        "capacidade": {}, "reutilizacao": {},
    }
    index = []
    output.mkdir(parents=True, exist_ok=False)
    for part, (size, initial) in PARTS.items():
        (output / part).mkdir()
        (output / "manifestos" / part).mkdir(parents=True)
        ids = {}
        report["capacidade"][part] = {}
        for s in range(6):
            targets, groups, capacity = plans[part, s]
            report["capacidade"][part][f"S{s}"] = capacity
            used = set()
            for r in range(1, REPLICAS + 1):
                seed = initial + REPLICAS * s + r - 1
                rng = np.random.Generator(np.random.PCG64(seed))
                batch = draw(targets, groups, rng)
                used.update(row["id"] for row in batch)
                if len(used) != r * size:
                    raise ValueError(f"Tamanho ou repetição indevida em {part}, S{s}, réplica {r}")
                changes = faults(size, rng) if s == 1 else {}
                index.append(save_batch(output, part, s, r, seed, batch, changes, records))
            ids[f"S{s}"] = used
        report["reutilizacao"][part] = reuse(ids)

    path = output / "lotes.csv"
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=index[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(index)
    report["lotes_csv_sha256"] = sha256(path)
    save_json(output / "cenarios.json", report)
    return report


if __name__ == "__main__":
    result = generate(Path(sys.argv[1]) if len(sys.argv) > 1 else OUTPUT)
    print(json.dumps(result["reutilizacao"], indent=2))
