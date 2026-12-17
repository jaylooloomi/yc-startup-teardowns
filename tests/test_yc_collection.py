import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.request import Request

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "tools" / "collect_yc.py"
SPEC = importlib.util.spec_from_file_location("collect_yc", CLI)
yc = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = yc
SPEC.loader.exec_module(yc)
FIXTURE = ROOT / "tests" / "fixtures" / "yc-company.html"


class CollectTests(unittest.TestCase):
    def execute(self, *args):
        return subprocess.run([sys.executable, str(CLI), *args], capture_output=True, text=True)

    def test_cli_fixture_returns_labelled_metadata(self):
        run = self.execute("example-company", "--fixture", str(FIXTURE))
        self.assertEqual(run.returncode, 0, run.stderr)
        obj = json.loads(run.stdout)
        self.assertEqual(obj["transport"], "fixture")
        self.assertEqual(obj["source_url"], yc.company_url("example-company"))
        self.assertEqual(obj["page_metadata"]["title"], "Example & Company")
        self.assertEqual(obj["page_metadata"]["description"], "Fixture only.")
        self.assertNotIn("not metadata", run.stdout)

    def test_requires_explicit_mode_and_refuses_invalid_slug(self):
        self.assertNotEqual(self.execute("example-company").returncode, 0)
        run = self.execute("../anything", "--fixture", str(FIXTURE))
        self.assertNotEqual(run.returncode, 0)
        self.assertEqual(run.stdout, "")

    def test_exclusive_output_preserves_author_work(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "authored.json"
            target.write_text("existing work", encoding="utf-8")
            args = ("example", "--fixture", str(FIXTURE), "--output")
            self.assertNotEqual(self.execute(*args, str(target)).returncode, 0)
            self.assertEqual(target.read_text(encoding="utf-8"), "existing work")
            self.assertNotEqual(self.execute(*args, str(Path(folder) / "research.md")).returncode, 0)
            fresh = Path(folder) / "fresh.json"
            run = self.execute(*args, str(fresh))
            self.assertEqual(run.returncode, 0, run.stderr)
            self.assertEqual(json.loads(fresh.read_text(encoding="utf-8"))["kind"], "raw-source-metadata")

    def test_redirect_validation_runs_before_redirect(self):
        handler = yc.SameCompanyHost()
        req = Request(yc.company_url("demo"))
        for url in ("http://www.ycombinator.com/companies/demo", "https://example.org/companies/demo",
                    "https://www.ycombinator.com@localhost/companies/demo",
                    "https://www.ycombinator.com/companies/demo?secret=1",
                    "https://www.ycombinator.com/private", "/companies/%2e%2e/other"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                handler.redirect_request(req, None, 302, "Found", {}, url)
        accepted = handler.redirect_request(req, None, 302, "Found", {}, yc.company_url("demo-new"))
        self.assertEqual(accepted.full_url, yc.company_url("demo-new"))

    def test_fixture_adapter_never_opens_network(self):
        with patch.object(yc, "build_opener", side_effect=AssertionError("No network")):
            self.assertEqual(yc.collect("example", yc.OfflineFixture(FIXTURE))["transport"], "fixture")

    def test_invalid_responses_rejected(self):
        class Fake:
            def fetch(self, slug):
                return yc.SourceResponse(yc.company_url(slug), "text/html", self.body, "fixture")
        fake = Fake()
        for body in (b"", b"x" * (yc.MAX_BYTES + 1), b"<html>junk</html>"):
            fake.body = body
            with self.assertRaises(ValueError):
                yc.collect("demo", fake)


if __name__ == "__main__":
    unittest.main()
