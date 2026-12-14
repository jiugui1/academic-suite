"""Offline CLI tests. Run from the repository root with unittest discovery."""

import csv
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest


SCRIPTS = Path(__file__).resolve().parents[1] / "academic-suite-open" / "scripts"


class ToolTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()

    def invoke(self, script, *args, expected=0):
        result = subprocess.run(
            [sys.executable, "-I", "-X", "utf8", SCRIPTS / script, *args],
            cwd=self.root,
            capture_output=True,
            encoding="utf-8",
            timeout=15,
        )
        self.assertEqual(
            result.returncode, expected, f"{result.stdout}\n{result.stderr}"
        )
        self.assertNotIn("Traceback", result.stderr)
        return result

    def write_csv(self, name, rows):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8-sig", newline="") as stream:
            csv.writer(stream).writerows(rows)
        return path


class OverlapTests(ToolTest):
    def test_pairwise_counts_exclude_empty_and_duplicate_keys(self):
        first = self.write_csv("first.csv", [
            ["id"], [" token-001 "], ["token-001"], ["token-002"], [" "], [],
        ])
        second = self.write_csv("second.csv", [["id"], ["token-002"]])
        empty = self.write_csv("empty.csv", [["id"]])
        result = self.invoke("check_overlap.py", first, second, empty, "--json")
        self.assertNotIn("token-", result.stdout + result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["mode"], "id")
        self.assertEqual(report["groups"], [
            dict(group=1, rows=5, missing=2, unique=2, duplicates=1),
            dict(group=2, rows=1, missing=0, unique=1, duplicates=0),
            dict(group=3, rows=0, missing=0, unique=0, duplicates=0),
        ])
        self.assertEqual(report["pairs"], [
            dict(left=1, right=2, overlap=1, left_pct=50, right_pct=100),
            dict(left=1, right=3, overlap=0, left_pct=0, right_pct=None),
            dict(left=2, right=3, overlap=0, left_pct=0, right_pct=None),
        ])

    def test_text_mode_collapses_whitespace_only(self):
        left = self.write_csv("left.csv", [
            ["key"], ["alpha,\n\tbeta"], ["Case"], ["007"], ["dot."],
        ])
        right = self.write_csv("right.csv", [
            ["text"], ["alpha, beta"], ["case"], ["7"], ["dot"],
        ])
        for mode, count in [("id", 0), ("text", 1)]:
            with self.subTest(mode=mode):
                result = self.invoke(
                    "check_overlap.py", left, right, "-c", "key", "-c", "text",
                    "--mode", mode, "--json",
                )
                self.assertEqual(json.loads(result.stdout)["pairs"][0]["overlap"], count)

    def test_invalid_csv_does_not_echo_fields(self):
        valid = self.write_csv("valid.csv", [["id"], ["valid-token"]])
        invalid = self.root / "invalid.csv"
        for content in [b"id,id\nbad-token,x\n", b"id\nbad-token,x\n", b"id\nbad-token\xff"]:
            with self.subTest(content=content):
                invalid.write_bytes(content)
                result = self.invoke("check_overlap.py", valid, invalid, expected=2)
                self.assertEqual(result.stdout, "")
                self.assertTrue(result.stderr)
                self.assertNotIn("token", result.stderr)


class EvidenceTests(ToolTest):
    header = ["claim_id", "location", "path", "sha256"]

    def evidence(self, *args, expected=0):
        result = self.invoke("check_evidence.py", *args, "--json", expected=expected)
        return json.loads(result.stdout)

    def test_snapshot_and_review_group_claims_by_file(self):
        manifest = self.write_csv("bundle/claims.csv", [
            self.header,
            ["A", "Table 1", "data/a.bin", ""],
            ["B", "Figure 2", "data/a.bin", ""],
            ["C", "Section 3", "b.txt", ""],
        ])
        original = manifest.read_bytes()
        first = manifest.parent / "data" / "a.bin"
        first.parent.mkdir()
        first.write_bytes(b"\x00\xff\r\n")
        second = manifest.parent / "b.txt"
        second.write_bytes(b"baseline\n")
        snapshot = manifest.with_name("snapshot.csv")
        saved = self.evidence(manifest, "--snapshot", snapshot.name)
        self.assertEqual(saved["status"], "ok")
        self.assertEqual(Path(saved["snapshot"]), snapshot)
        self.assertEqual(manifest.read_bytes(), original)
        with snapshot.open(encoding="utf-8", newline="") as stream:
            header, *rows = csv.reader(stream)
        self.assertEqual(header, self.header)
        for row, file in zip(rows, [first, first, second], strict=True):
            self.assertEqual(row[3], hashlib.sha256(file.read_bytes()).hexdigest())

        clean = self.evidence(snapshot)
        self.assertEqual(clean["status"], "ok")
        self.assertEqual((clean["rows"], clean["files"]), (3, 2))
        self.assertEqual(clean["affected"], [])
        first.write_bytes(b"revised")
        second.unlink()
        review = self.evidence(snapshot, "--snapshot", "next.csv", expected=1)
        self.assertEqual(review["status"], "needs_review")
        self.assertEqual(
            [(item["claim_id"], item["status"]) for item in review["affected"]],
            [("A", "changed"), ("B", "changed"), ("C", "missing")],
        )
        self.assertIsNone(review["snapshot"])
        self.assertFalse(snapshot.with_name("next.csv").exists())

    def test_snapshot_refuses_to_overwrite_existing_file(self):
        manifest = self.write_csv("claims.csv", [self.header, ["A", "Intro", "a.txt", ""]])
        (self.root / "a.txt").write_bytes(b"sample")
        target = self.root / "existing.csv"
        target.write_bytes(b"preserve")
        report = self.evidence(manifest, "--snapshot", target.name, expected=2)
        self.assertEqual(report["status"], "error")
        self.assertEqual(target.read_bytes(), b"preserve")

    def test_verification_requires_valid_sha256(self):
        for digest in ["", "abc", "z" * 64]:
            with self.subTest(digest=digest):
                manifest = self.write_csv("claims.csv", [
                    self.header, ["A", "Intro", "a.txt", digest],
                ])
                self.assertEqual(self.evidence(manifest, expected=2)["status"], "error")

    def test_manifest_rejects_unsafe_relative_paths(self):
        for name in ["../outside.txt", r"..\outside.txt", "NUL.txt", "file:stream"]:
            with self.subTest(name=name):
                manifest = self.write_csv("bundle/claims.csv", [
                    self.header, ["A", "Intro", name, ""],
                ])
                report = self.evidence(manifest, "--snapshot", "new.csv", expected=2)
                self.assertEqual(report["status"], "error")
                self.assertFalse(manifest.with_name("new.csv").exists())


class AccuracyTests(ToolTest):
    def accuracy(self, n, runs, mean, *options, expected=0):
        result = self.invoke(
            "check_accuracy.py", "--n", str(n), "--runs", str(runs), "--mean", mean,
            *options, expected=expected,
        )
        return result.stdout.splitlines()

    def test_rounding_includes_both_endpoints_and_respects_trailing_zeros(self):
        # One correct answer out of eight is exactly 12.5 percent.
        lower = self.accuracy(8, 1, "12%")[-1]
        upper = self.accuracy(8, 1, "13")[-1]
        self.assertEqual(lower, upper)
        # The example gives the total, number of runs and correct answers per run.
        self.assertEqual(re.findall(r"\d+", lower), ["1", "1", "1"])
        precise = self.accuracy(8, 1, "12.0")[-1]
        self.assertEqual(re.findall(r"\d+", precise), ["8"])

    def test_sample_and_population_standard_deviations(self):
        # Scores of 40% and 60% have sample SD 14.14 and population SD 10.
        for sd, sample_ok in [("14.14", True), ("10.00", False)]:
            with self.subTest(sd=sd):
                sample, population = self.accuracy(10, 2, "50", "--sd", sd)[-2:]
                feasible, infeasible = (sample, population) if sample_ok else (population, sample)
                self.assertIn("[4, 6]", feasible)
                self.assertNotIn("[", infeasible)

    def test_search_limit_is_distinct_from_incompatibility(self):
        options = ("--mode", "population", "--sd", "10", "--max-nodes", "1")
        limited = self.accuracy(10, 2, "50", *options)[-1]
        self.assertNotIn("[", limited)
        self.assertEqual(re.findall(r"\d+", limited), ["1"])
        impossible = self.accuracy(10, 2, "50", "--mode", "population", "--sd", "9")[-1]
        self.assertNotEqual(limited, impossible)
        self.assertNotIn("[", impossible)

    def test_invalid_arguments(self):
        for args in [(0, 1, "50"), (5, 0, "50"), (5, 2, "101"), (5, 2, "5e1")]:
            with self.subTest(args=args):
                self.assertEqual(self.accuracy(*args, expected=2), [])


if __name__ == "__main__":
    unittest.main()
