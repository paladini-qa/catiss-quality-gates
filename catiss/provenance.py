"""Conferência opcional com as partições brutas indicadas em data/README.md."""

import csv
import io
import json
import tarfile
from collections import Counter
from pathlib import Path

from .prepare import OUTPUT, SOURCE, sha256

ORIGINALS = Path("artifacts/originais")
LABELS = {"0": "bug", "1": "enhancement", "2": "question"}


def records(archive, split):
    name = f"github-labels-top3-803k-{split}.csv"
    # Ler o CSV diretamente do arquivo, sem descompactar caminhos no disco.
    with tarfile.open(archive, "r:gz") as tar:
        for member in tar:
            if member.name == name and member.isfile():
                # Algumas descrições brutas excedem o limite padrão do módulo csv.
                previous = csv.field_size_limit(16 * 1024 * 1024)
                try:
                    content = tar.extractfile(member)
                    with io.TextIOWrapper(content, encoding="utf-8-sig", newline="") as stream:
                        yield from csv.DictReader(stream, strict=True)
                finally:
                    csv.field_size_limit(previous)
                return
    raise ValueError(f"Não foi possível encontrar {name}")


def compare_test(original, processed):
    counts = Counter()
    urls = []
    for number, (raw, item) in enumerate(zip(original, processed, strict=True), start=1):
        repo = raw["repository_url"].removeprefix("https://api.github.com/repos/")
        prefix = (
            f"time {raw['issue_created_at']} author {raw['issue_author_association']} "
            f"repo {repo} title "
        )
        if not raw["issue_url"] or not item["text"].startswith(prefix):
            raise ValueError(f"Origem divergente no registro {number}")
        code = item["labels"]
        if code not in LABELS or raw["issue_label"] != LABELS[code]:
            raise ValueError(f"Classe divergente no registro {number}")
        counts[code] += 1
        urls.append(raw["issue_url"])
    if set(counts) != set(LABELS):
        raise ValueError("Não foi possível verificar todas as classes")
    return urls, counts


def verify(source=SOURCE, originals=ORIGINALS, output=OUTPUT):
    test = originals / "github-labels-top3-803k-test.tar.gz"
    train = originals / "github-labels-top3-803k-train.tar.gz"
    base = output / "base.csv"
    report = json.loads((output / "limpeza.json").read_text(encoding="utf-8"))
    hashes = {p.name: sha256(p) for p in (test, train, source, base)}
    if (report["entrada"]["sha256"] != hashes[source.name]
            or report["sha256"]["base.csv"] != hashes[base.name]):
        raise ValueError("Arquivos diferentes dos registrados na limpeza. Refaça a preparação.")

    with source.open(encoding="utf-8-sig", newline="") as f:
        urls, counts = compare_test(records(test, "test"), csv.DictReader(f))
    with base.open(encoding="utf-8", newline="") as f:
        retained = [urls[int(row["source_record"]) - 1] for row in csv.DictReader(f)]

    test_urls = set(urls)
    shared = set()
    train_count = 0
    for row in records(train, "train"):
        url = row["issue_url"]
        if not url:
            raise ValueError("Registro de treino sem issue_url")
        train_count += 1
        if url in test_urls:
            shared.add(url)
    if not train_count:
        raise ValueError("Partição de treino vazia")

    result = {
        "sha256": hashes,
        "rotulos_por_codigo": LABELS,
        "pares_conferidos": dict(sorted(counts.items())),
        "registros_treino_bruto": train_count,
        "urls_distintas_teste": len(test_urls),
        "urls_distintas_consolidadas": len(set(retained)),
        "urls_comuns_treino_teste": len(shared),
        "urls_comuns_treino_consolidada": len(shared.intersection(retained)),
        "registros_consolidados_com_url_no_treino": sum(url in shared for url in retained),
    }
    (output / "origem.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
    return result


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
