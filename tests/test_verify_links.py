"""Pruebas de regresion para tools/verify_links.py.

Se ejecutan con:
    python -m unittest tests.test_verify_links -v
"""

import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import verify_links  # noqa: E402


class TestVerifyLinks(unittest.TestCase):
    def test_verifier_returns_zero(self):
        """El corpus actual debe pasar la verificacion completa sin hallazgos."""
        verify_links.findings.clear()
        rc = verify_links.main()
        self.assertEqual(rc, 0, "verify_links reporto hallazgos")

    def test_model_integrity_no_findings(self):
        """El bloque I no debe generar hallazgos sobre schema/model.yaml."""
        verify_links.findings.clear()
        verify_links.check_model()
        model_findings = [f for f in verify_links.findings if f[0] == "I"]
        self.assertEqual(model_findings, [], f"Hallazgos de modelo: {model_findings}")

    def test_stage_count(self):
        html_files = sorted(f for f in os.listdir(verify_links.OUT) if f.endswith(".html"))
        verify_links.findings.clear()
        stages, refs = verify_links.check_structure(html_files)
        self.assertEqual(len(stages), 24)
        self.assertEqual(len(refs), 12)

    def test_adr_markdown_in_sync(self):
        """adr/*.md debe tener un archivo por cada ADR de R04, con su titulo."""
        from reference_a import ADRS
        adr_dir = os.path.join(ROOT, "adr")
        files = sorted(f for f in os.listdir(adr_dir) if f.endswith(".md"))
        self.assertEqual(len(files), len(ADRS))
        for adr in ADRS:
            path = os.path.join(adr_dir, f"{adr[0]}.md")
            self.assertTrue(os.path.exists(path), f"falta {adr[0]}.md")
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
            self.assertIn(adr[1], text)
            self.assertIn("## Decisión", text)

    def test_corpus_meta_counts_in_sync(self):
        """Los conteos de corpus_meta deben coincidir con el corpus real."""
        import sys
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import corpus_meta  # noqa: E402
        import schema_model  # noqa: E402
        import reference_a  # noqa: E402

        model = schema_model.load()
        self.assertEqual(corpus_meta.TABLES, len(list(schema_model.tables(model))))
        self.assertEqual(corpus_meta.ADRS, len(reference_a.ADRS))
        self.assertEqual(corpus_meta.N_STAGES, 24)
        self.assertEqual(corpus_meta.N_REFS, 12)
        # 72 prompts = 3 por etapa x 24
        prompt_files = []
        for dirpath, _, files in os.walk(os.path.join(ROOT, "prompts")):
            for f in files:
                if f.endswith(".md") and f != "README.md":
                    prompt_files.append(f)
        self.assertEqual(corpus_meta.N_PROMPTS, len(prompt_files))

    def test_root_markdown_consolidated(self):
        """La raiz conserva solo AGENTS.md y README.md como documentos .md."""
        root_md = sorted(f for f in os.listdir(ROOT) if f.endswith(".md"))
        self.assertEqual(root_md, ["AGENTS.md", "README.md"])


class TestVerifyLinksNegative(unittest.TestCase):
    """Demuestra que el verificador detecta inconsistencias (sale con hallazgos)."""

    def setUp(self):
        verify_links.findings.clear()

    def tearDown(self):
        verify_links.findings.clear()

    def test_model_detects_bad_fk(self):
        import shutil
        import tempfile

        tmpdir = tempfile.mkdtemp()
        try:
            bad_model = os.path.join(tmpdir, "model.yaml")
            shutil.copyfile(verify_links.MODEL, bad_model)
            with open(bad_model, encoding="utf-8") as fh:
                text = fh.read()
            text = text.replace("fk: core.inquilinos", "fk: core.nope", 1)
            with open(bad_model, "w", encoding="utf-8") as fh:
                fh.write(text)

            orig = verify_links.MODEL
            verify_links.MODEL = bad_model
            try:
                verify_links.check_model()
            finally:
                verify_links.MODEL = orig

            self.assertTrue(
                any(b == "I" for b, _ in verify_links.findings),
                "check_model no detecto la FK rota",
            )
        finally:
            shutil.rmtree(tmpdir, ignore_errors=True)

    def test_index_detects_bad_summary(self):
        import json
        import shutil
        import tempfile

        tmpdir = tempfile.mkdtemp()
        try:
            docs = os.path.join(tmpdir, "docs")
            os.makedirs(docs)
            with open(os.path.join(docs, "index.json"), "w", encoding="utf-8") as fh:
                json.dump(
                    {"resumen": {"etapas": 0, "referencias": 12, "prompts": 72, "archivos_html": 0}},
                    fh,
                )

            orig = verify_links.DOCS
            verify_links.DOCS = docs
            try:
                verify_links.check_index([])
            finally:
                verify_links.DOCS = orig

            self.assertTrue(
                any(b == "G" for b, _ in verify_links.findings),
                "check_index no detecto el resumen inconsistente",
            )
        finally:
            shutil.rmtree(tmpdir, ignore_errors=True)

    def test_prompts_detects_missing_packs(self):
        import shutil
        import tempfile

        tmpdir = tempfile.mkdtemp()
        try:
            prompts = os.path.join(tmpdir, "prompts")
            os.makedirs(prompts)

            orig = verify_links.PROMPTS
            verify_links.PROMPTS = prompts
            try:
                verify_links.check_prompts({}, set())
            finally:
                verify_links.PROMPTS = orig

            self.assertTrue(
                any(b == "E" for b, _ in verify_links.findings),
                "check_prompts no detecto los packs faltantes",
            )
        finally:
            shutil.rmtree(tmpdir, ignore_errors=True)

    def test_structure_detects_bad_h1(self):
        import shutil
        import tempfile

        tmpdir = tempfile.mkdtemp()
        try:
            out = os.path.join(tmpdir, "out")
            os.makedirs(out)
            with open(os.path.join(out, "E00_X.html"), "w", encoding="utf-8") as fh:
                fh.write("<h1>a</h1><h1>b</h1>")

            orig = verify_links.OUT
            verify_links.OUT = out
            try:
                verify_links.check_structure(["E00_X.html"])
            finally:
                verify_links.OUT = orig

            self.assertTrue(
                any(b == "A" for b, _ in verify_links.findings),
                "check_structure no detecto el h1 duplicado",
            )
        finally:
            shutil.rmtree(tmpdir, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()