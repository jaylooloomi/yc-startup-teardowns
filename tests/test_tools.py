import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
sys.path.insert(0, str(TOOLS))
import check_consistency  # noqa: E402


def run(script, *args):
    return subprocess.run([sys.executable, str(TOOLS / script), *args],
                          capture_output=True, text=True, encoding="utf-8")


class FindSourceTests(unittest.TestCase):
    def test_matches_slug_name_and_tag(self):
        for query in ("plyxl", "PLYXL", "manufacturing"):
            result = run("find_source.py", query, "--batch", "w27")
            self.assertEqual(result.returncode, 0, result.stderr)
            data = json.loads(result.stdout)
            self.assertEqual(data["batch"], "W27")
            self.assertFalse(data["full_cohort"])
            self.assertIn("plyxl", [row["slug"] for row in data["matches"]])

    def test_no_match_returns_empty_list(self):
        result = run("find_source.py", "no-such-company-zz", "--batch", "W27")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout)["matches"], [])

    def test_rejects_unknown_or_unsafe_batch(self):
        for batch in ("X99", "../W27", "W 27"):
            result = run("find_source.py", "plyxl", "--batch", batch)
            self.assertNotEqual(result.returncode, 0, batch)


class ImportDirectoryTests(unittest.TestCase):
    HEADER = "slug,name,batch,url\n"

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)

    def importer(self, rows, count, out="out", date="2026-12-14"):
        csv = self.tmp / "in.csv"
        csv.write_text(self.HEADER + "".join(rows), encoding="utf-8")
        return run("import_directory.py", str(csv), "--output", str(self.tmp / out),
                   "--expected-count", str(count), "--snapshot-date", date)

    @staticmethod
    def row(slug, batch):
        return f"{slug},{slug.title()},{batch},https://www.ycombinator.com/companies/{slug}\n"

    def test_groups_by_cohort_and_writes_index(self):
        rows = [self.row("beta", "Winter 2027"), self.row("alpha", "Winter 2027"),
                self.row("gamma", "Summer 2026"), self.row("delta", "")]
        result = self.importer(rows, 4)
        self.assertEqual(result.returncode, 0, result.stderr)
        out = self.tmp / "out"
        w27 = json.loads((out / "W27.json").read_text(encoding="utf-8"))
        self.assertEqual([r["slug"] for r in w27["sources"]], ["alpha", "beta"])
        index = json.loads((out / "index.json").read_text(encoding="utf-8"))
        self.assertEqual((index["total"], index["unassigned"]), (4, 1))
        self.assertEqual([b["batch"] for b in index["batches"]], ["W27", "S26"])

    def test_refuses_existing_output(self):
        (self.tmp / "out").mkdir()
        result = self.importer([self.row("alpha", "Winter 2027")], 1)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(list((self.tmp / "out").iterdir()), [])

    def test_rejects_bad_inputs(self):
        cases = [
            ([self.row("alpha", "Winter 2027")], 2, "2026-12-14"),       # count mismatch
            ([self.row("alpha", "Winter 2027")], 1, "14/12/2026"),       # date format
            ([self.row("alpha", "Winter 2027")] * 2, 2, "2026-12-14"),   # duplicate
            (["alpha,Alpha,Winter 2027,https://evil.example/alpha\n"], 1, "2026-12-14"),
        ]
        for i, (rows, count, date) in enumerate(cases):
            result = self.importer(rows, count, out=f"out{i}", date=date)
            self.assertNotEqual(result.returncode, 0, i)
            self.assertFalse((self.tmp / f"out{i}").exists(), i)


class ConsistencyTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp()) / "repo"
        for part in ("data", "sources", "batches", "schemas", "reports"):
            shutil.copytree(ROOT / part, self.tmp / part)
        self.addCleanup(shutil.rmtree, self.tmp.parent)

    def edit(self, rel, change):
        path = self.tmp / rel
        data = json.loads(path.read_text(encoding="utf-8"))
        change(data)
        path.write_text(json.dumps(data), encoding="utf-8")

    def test_repository_is_consistent(self):
        self.assertEqual(check_consistency.check(ROOT), [])

    def test_detects_missing_teardown(self):
        (self.tmp / "batches" / "W27" / "plyxl.md").unlink()
        errors = check_consistency.check(self.tmp)
        self.assertTrue(any("plyxl" in e and "not found" in e for e in errors), errors)

    def test_detects_invalid_status(self):
        self.edit("data/index.json", lambda d: d[0].update(experiment_status="done"))
        self.assertTrue(any("experiment_status" in e for e in check_consistency.check(self.tmp)))

    def test_detects_manifest_artifact_mismatch(self):
        def point_elsewhere(d):
            for s in d["sources"]:
                if s["slug"] == "operon":
                    s["artifact"] = "batches/W27/plyxl.md"
        self.edit("sources/yc/W27/manifest.json", point_elsewhere)
        errors = check_consistency.check(self.tmp)
        self.assertTrue(any("operon" in e and "manifest artifact" in e for e in errors), errors)

    def test_detects_index_entry_missing_from_catalog(self):
        self.edit("data/index.json", lambda d: d[0].update(slug="not-a-real-company"))
        errors = check_consistency.check(self.tmp)
        self.assertTrue(any("not found in data/catalog" in e for e in errors), errors)

    def test_accepts_manifest_verified_company_outside_snapshot(self):
        index = json.loads((self.tmp / "data" / "index.json").read_text(encoding="utf-8"))
        manifest = json.loads((self.tmp / "sources" / "yc" / "W27" / "manifest.json").read_text(encoding="utf-8"))
        snapshot = {r["slug"] for r in json.loads((self.tmp / "data" / "catalog" / "W27.json").read_text(encoding="utf-8"))["sources"]}
        outside = [s["slug"] for s in manifest["sources"] if s["slug"] not in snapshot and s.get("artifact")]
        self.assertTrue(outside, "fixture needs a manifest-only teardown")
        self.assertTrue(set(outside) <= {i["slug"] for i in index})
        self.assertEqual(check_consistency.check(self.tmp), [])

    def test_detects_catalog_count_mismatch(self):
        self.edit("data/catalog/W27.json", lambda d: d.update(count=d["count"] + 1))
        self.assertTrue(any("count mismatch" in e for e in check_consistency.check(self.tmp)))

    def test_cli_exit_code(self):
        self.edit("data/index.json", lambda d: d.append(dict(d[0])))
        result = run("check_consistency.py", "--root", str(self.tmp))
        self.assertEqual(result.returncode, 1)
        self.assertIn("listed twice", result.stderr)


if __name__ == "__main__":
    unittest.main()
