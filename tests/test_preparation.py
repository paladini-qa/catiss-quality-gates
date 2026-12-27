import csv
import io
import json
import tarfile
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from catiss.prepare import SOURCE, prepare, sha256
from catiss.provenance import LABELS, compare_test, verify


PREFIX = "time 2021-01-01T12:00:00Z author NONE repo org/projeto title "


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


class PreparationTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.source = self.root / "input.csv"
        self.output = self.root / "resultado"

    def write(self, rows):
        with self.source.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(["text", "labels"])
            writer.writerows(rows)

    def test_conflicts_precede_duplicates_and_keep_first_occurrence(self):
        a, b = PREFIX + "a", PREFIX + 'espaços, "aspas" body NA  '
        self.write([(a, 0), (a, 0), (b, 1), (a, 2), (b, 1), (b.strip(), 2)])
        result = prepare(self.source, self.output)
        self.assertEqual(result["limpeza"]["duplicatas_excedentes_na_entrada"], 2)
        self.assertEqual(result["limpeza"]["duplicatas_ja_excluidas_por_conflito"], 1)
        kept = read_csv(self.output / "base.csv")
        self.assertEqual([r["source_record"] for r in kept], ["3", "6"])
        self.assertEqual(kept[0]["text"], b)
        self.assertEqual(kept[0]["repository"], "org/projeto")
        self.assertEqual(kept[0]["year"], "2021")
        self.assertEqual(kept[0]["created_at"], "2021-01-01T12:00:00Z")
        excluded = read_csv(self.output / "exclusoes.csv")
        self.assertEqual([r["reason"] for r in excluded], ["conflito"] * 3 + ["duplicata"])

    def test_invalid_rows_stop_without_silent_removal(self):
        for row in [("", 0), ("   ", 1), (PREFIX, ""), (PREFIX, 3), (PREFIX, "1.0"),
                    ("sem metadados", 0), (PREFIX.replace("01-01", "02-30"), 0),
                    (PREFIX, 1, "extra"), (PREFIX,)]:
            with self.subTest(row=row):
                self.write([(PREFIX + "válido", 0), row])
                with self.assertRaises(ValueError):
                    prepare(self.source, self.output)
                self.assertFalse(self.output.exists())

    def test_rejects_empty_data_and_wrong_header(self):
        for content in ["", "text,labels\n", "labels,text\n1,t\n"]:
            self.source.write_text(content, encoding="utf-8")
            with self.assertRaises(ValueError):
                prepare(self.source, self.output)

    def test_ids_are_stable_under_reordering(self):
        rows = [(PREFIX + "a", 0), (PREFIX + "b", 1)]

        def ids(data):
            self.write(data)
            prepare(self.source, self.output)
            return {r["text"]: r["id"] for r in read_csv(self.output / "base.csv")}

        self.assertEqual(ids(rows), ids(reversed(rows)))

    def test_checks_original_labels_metadata_and_length(self):
        raw = [self.raw(i) for i in range(3)]
        valid = [{"labels": str(i), "text": PREFIX} for i in range(3)]
        with self.assertRaisesRegex(ValueError, "Classe divergente"):
            compare_test(raw, [dict(valid[0], labels="1"), *valid[1:]])
        with self.assertRaisesRegex(ValueError, "Origem divergente"):
            compare_test(raw, [dict(valid[0], text="x"), *valid[1:]])
        with self.assertRaises(ValueError):
            compare_test(raw, valid[:-1])

    def raw(self, code):
        return dict(issue_created_at="2021-01-01T12:00:00Z", issue_author_association="NONE",
                    repository_url="https://api.github.com/repos/org/projeto",
                    issue_url=f"org/projeto/issues/{code}", issue_label=LABELS[str(code)])

    def test_provenance_detects_overlap_and_stale_base(self):
        self.write([(PREFIX + str(i), i) for i in range(3)])
        prepare(self.source, self.output)
        for split, codes in [("test", [0, 1, 2]), ("train", [1, 1])]:
            stream = io.StringIO()
            writer = csv.DictWriter(stream, fieldnames=self.raw(0).keys())
            writer.writeheader()
            writer.writerows(self.raw(i) for i in codes)
            payload = stream.getvalue().encode()
            name = f"github-labels-top3-803k-{split}"
            with tarfile.open(self.root / f"{name}.tar.gz", "w:gz") as archive:
                member = tarfile.TarInfo(f"{name}.csv")
                member.size = len(payload)
                archive.addfile(member, io.BytesIO(payload))
        report = verify(self.source, self.root, self.output)
        self.assertEqual(report["urls_comuns_treino_consolidada"], 1)
        self.assertEqual(report["registros_consolidados_com_url_no_treino"], 1)
        (self.output / "base.csv").write_text("alterado")
        with self.assertRaises(ValueError):
            verify(self.source, self.root, self.output)


class RealDatasetTests(unittest.TestCase):
    def test_tcc_counts_and_traceability(self):
        with TemporaryDirectory() as temp:
            out = Path(temp)
            before = sha256(SOURCE)
            report = prepare(SOURCE, out)
            self.assertEqual(before, sha256(SOURCE))
            self.assertEqual(report, json.loads((out / "limpeza.json").read_text(encoding="utf-8")))
            self.assertEqual(report["entrada"]["registros"], 80518)
            self.assertEqual(report["entrada"]["repositorios"], 37817)
            self.assertEqual(report["limpeza"]["duplicatas_excedentes_na_entrada"], 159)
            self.assertEqual(report["limpeza"]["textos_conflitantes"], 137)
            self.assertEqual(report["consolidada"]["classes"], {"0": 40109, "1": 33036, "2": 6939})
            original = read_csv(SOURCE)
            clean = read_csv(out / "base.csv")
            removed = read_csv(out / "exclusoes.csv")
            self.assertEqual(len(clean), 80084)
            self.assertEqual(len(removed), 434)
            expected = json.loads(Path("results/etapa-1/limpeza.json").read_text(encoding="utf-8"))
            self.assertEqual(report["sha256"], expected["sha256"])
            self.assertEqual(len({r["id"] for r in clean}), len(clean))
            self.assertEqual(len({r["text"] for r in clean}), len(clean))
            self.assertEqual(sorted(int(r["source_record"]) for r in clean + removed),
                             list(range(1, len(original) + 1)))
            for item in clean:
                src = original[int(item["source_record"]) - 1]
                self.assertEqual((item["text"], item["labels"]), (src["text"], src["labels"]))
                self.assertTrue(item["text"].startswith("time " + item["created_at"] + " author "))
                self.assertIn(" repo " + item["repository"] + " title ", item["text"])
            for filename, digest in report["sha256"].items():
                self.assertEqual(sha256(out / filename), digest)
