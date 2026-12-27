"""Etapa 1 — consolidação do CSV de teste do CatIss (TCC, § 3.2.1)."""

import csv
import hashlib
import json
import platform
from pathlib import Path

import pandas as pd

SOURCE = Path("data/test_clean_concat_200.csv")
OUTPUT = Path("artifacts/etapa-1")
PREFIX = r"^time (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z) author \S+ repo (\S+) title "


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def read_source(path):
    # O leitor CSV preserva texto literal, inclusive "NA", aspas e espaços.
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.reader(stream, strict=True)
        if next(rows, None) != ["text", "labels"]:
            raise ValueError("Cabeçalho esperado: text,labels")
        records = []
        for number, row in enumerate(rows, start=1):
            if len(row) != 2:
                raise ValueError(f"Registro {number} sem exatamente dois campos")
            records.append(row)

    if not records:
        raise ValueError("CSV sem registros")
    df = pd.DataFrame(records, columns=["text", "labels"])
    df.index = pd.RangeIndex(1, len(df) + 1, name="source_record")
    problems = {
        "textos_ausentes": df.text.eq(""),
        "textos_em_branco": df.text.ne("") & df.text.str.strip().eq(""),
        "rotulos_ausentes": df.labels.eq(""),
        "rotulos_invalidos": ~df.labels.isin(["", "0", "1", "2"]),
    }
    counts = {key: int(mask.sum()) for key, mask in problems.items()}
    if any(counts.values()):
        raise ValueError(f"Entrada inválida, sem exclusão automática: {counts}")

    metadata = df.text.str.extract(PREFIX)
    timestamp = pd.to_datetime(
        metadata[0], format="%Y-%m-%dT%H:%M:%SZ", errors="coerce", utc=True
    )
    invalid = timestamp.isna() | metadata[1].isna()
    if invalid.any():
        raise ValueError(f"Data ou repositório inválido no registro {df.index[invalid][0]}")
    df["created_at"] = metadata[0]
    df["year"] = timestamp.dt.year
    df["repository"] = metadata[1]
    return df, counts


def describe(df):
    return {
        "registros": len(df),
        "repositorios": df.repository.nunique(),
        "classes": df.labels.value_counts().sort_index().to_dict(),
        "anos": {str(k): v for k, v in df.year.value_counts().sort_index().items()},
    }


def prepare(source=SOURCE, output=OUTPUT):
    df, checks = read_source(source)
    conflict = df.groupby("text", sort=False).labels.transform("nunique").gt(1)
    duplicate = df.duplicated(["text", "labels"])
    # O grupo conflitante sai por inteiro, inclusive repetições do mesmo par.
    clean = df.loc[~conflict & ~duplicate].copy()
    if clean.empty:
        raise ValueError("Nenhum registro restou após excluir os conflitos")

    ids = clean.text.map(lambda text: hashlib.sha256(text.encode("utf-8")).hexdigest())
    clean.insert(0, "id", ids)
    if not clean.id.is_unique:
        raise ValueError("Identificadores repetidos na base consolidada")
    removed = df.loc[conflict | duplicate, ["labels"]].copy()
    removed["reason"] = conflict.loc[removed.index].map({True: "conflito", False: "duplicata"})

    output.mkdir(parents=True, exist_ok=True)
    clean.to_csv(output / "base.csv", index_label="source_record", lineterminator="\n")
    removed.to_csv(output / "exclusoes.csv", lineterminator="\n")
    report = {
        "python": platform.python_version(),
        "pandas": pd.__version__,
        "entrada": {"arquivo": source.name, "sha256": sha256(source), **describe(df)},
        "validacao": checks,
        "limpeza": {
            "duplicatas_excedentes_na_entrada": int(duplicate.sum()),
            "textos_conflitantes": df.loc[conflict, "text"].nunique(),
            "registros_excluidos_por_conflito": int(conflict.sum()),
            "duplicatas_ja_excluidas_por_conflito": int((duplicate & conflict).sum()),
            "duplicatas_remanescentes_excluidas": int((duplicate & ~conflict).sum()),
        },
        "consolidada": describe(clean),
        "sha256": {name: sha256(output / name) for name in ("base.csv", "exclusoes.csv")},
    }
    (output / "limpeza.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
    )
    return report


if __name__ == "__main__":
    result = prepare()
    print(f"{result['consolidada']['registros']} registros consolidados em {OUTPUT}")
