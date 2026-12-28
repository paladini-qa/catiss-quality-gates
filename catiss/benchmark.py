"""Execução isolada e registro do piloto da etapa 3."""

import hashlib
import json
import os
import platform
import subprocess
import sys
from datetime import datetime
from importlib.metadata import distributions
from pathlib import Path

import numpy as np

from .inference import BATCH, FILES, LENGTH, MODEL, THREADS, encode
from .partition import SEED, counts
from .pilot import NAMES, REPORT, ROOT, sample, schedule, scores, select
from .prepare import sha256

WEIGHTS_SHA256 = "e362c324de13d04dfe002371a391a20453b6ec490a65d3364910a6d23fea3d6e"


def text_hash(path):
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def save(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n",
                    encoding="utf-8", newline="\n")


def worker(action, root):
    print(datetime.now().isoformat(timespec="seconds"), action, flush=True)
    result = subprocess.run(
        [sys.executable, "-m", "catiss.inference", action, str(root)],
        env=dict(os.environ, OMP_NUM_THREADS=str(THREADS), MKL_NUM_THREADS=str(THREADS),
                 HF_HUB_OFFLINE="1", TOKENIZERS_PARALLELISM="false"),
        stdout=subprocess.PIPE, text=True, check=True,
    )
    if action in NAMES:
        return json.loads(result.stdout)


def prepare(root):
    batch = sample()
    manifest = root / "lote.csv"
    batch.drop(columns="text").to_csv(manifest, index=False, lineterminator="\n")
    inputs = encode(batch.text)
    np.savez(root / "entradas.npz", **inputs)
    args = json.loads((MODEL / "model_args.json").read_text(encoding="utf-8"))
    if (args["max_seq_length"], args["eval_batch_size"]) != (LENGTH, BATCH):
        raise ValueError("Parâmetros divergentes do modelo original")
    worker("export", root)
    worker("quantize", root)
    return batch


def benchmark(root=ROOT):
    if (root / "piloto.json").exists():
        raise FileExistsError("Piloto registrado. Use outro diretório para reproduzir.")
    weights = root / FILES[NAMES[0]]
    if sha256(weights) != WEIGHTS_SHA256:
        raise ValueError("SHA-256 dos pesos diverge do Google Drive do CatIss")
    batch = prepare(root)
    paths = [Path("catiss/benchmark.py"), Path("catiss/inference.py"), Path("catiss/pilot.py"),
             Path("catiss/partition.py"), Path("requirements-piloto.txt"),
             MODEL / "config.json", MODEL / "tokenizer.json", MODEL / "model_args.json"]
    report = {
        "inicio": datetime.now().astimezone().isoformat(),
        "ambiente": {
            "os": platform.platform(), "cpu": platform.processor(),
            "python": platform.python_version(),
            "pacotes": dict(sorted((d.name, d.version) for d in distributions())),
        },
        "parametros": {
            "semente": SEED, "threads_intra": THREADS, "threads_inter": 1,
            "tokens": LENGTH, "batch": BATCH, "opset": 17,
            "truncamento": "direita", "padding": "direita", "dispositivo": "CPU",
        },
        "etapa_2_sha256": text_hash(REPORT),
        "fontes_sha256": {p.as_posix(): text_hash(p) for p in paths},
        "arquivos_sha256": {f: sha256(root / f) for f in (*FILES.values(), "lote.csv", "entradas.npz")},
        "estratos": counts(batch),
        "execucoes": [],
    }
    truth = batch.labels.astype(int).tolist()
    metrics = {}
    for repeat, position, name in schedule():
        run = worker(name, root)
        predictions = run.pop("predicoes")
        metrics[name], matrix = scores(truth, predictions)
        path = root / f"{repeat}-{name}.json"
        save(path, predictions)
        run.update(modelo=name, repeticao=repeat, ordem=position, matriz=matrix,
                   predicoes_sha256=sha256(path),
                   metricas={k: float(v) for k, v in metrics[name].items()})
        report["execucoes"].append(run)
        save(root / "medicoes.json", report)
        print(run["duracao_ns"], run["pico_bytes"], flush=True)

    verify_files(root, report)
    winner, report["comparacao"] = select(report["execucoes"], metrics)
    filename = FILES[winner]
    report["congelado"] = {
        "modelo": winner, "arquivo": filename,
        "sha256": report["arquivos_sha256"][filename],
    }
    report["fim"] = datetime.now().astimezone().isoformat()
    save(root / "piloto.json", report)
    print(report["congelado"])


def verify_files(root, report):
    for filename, digest in report["arquivos_sha256"].items():
        if sha256(root / filename) != digest:
            raise ValueError(f"Arquivo divergente do piloto: {filename}")
    for filename, digest in report["fontes_sha256"].items():
        if text_hash(Path(filename)) != digest:
            raise ValueError(f"Fonte divergente do piloto: {filename}")


if __name__ == "__main__":
    benchmark(Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT)
