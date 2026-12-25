import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from rowguard.cli import main


def invoke(*args, data=b""):
    return subprocess.run([sys.executable, "-m", "rowguard", *args],
                          input=data, capture_output=True, timeout=15)


class CLI(unittest.TestCase):
    def test_ambiguous_options(self):
        for flags in (("-c", "secret.json", "--contract", "examples/orders.json"),
                      ("-d", "tab", "--delimiter=comma"), ("-fjson", "-ftext"),
                      ("--limit", "0", "--limit", "1"), ("--lim", "1"),
                      ("-o", "secret", "--output", "secret2"), ("--secret",)):
            with self.subTest(flags=flags), tempfile.TemporaryDirectory() as tmp:
                # Direct any possible output into the test directory.
                args = [str(Path(tmp) / s) if s in ("secret", "secret2") else s for s in flags]
                run = invoke("check", "examples/orders.csv", *args)
                self.assertEqual(run.returncode, 2)
                self.assertNotIn(b"secret", run.stderr)
                self.assertFalse(run.stdout)
                self.assertFalse(list(Path(tmp).iterdir()))

    def test_invalid_options_before_open(self):
        with patch("rowguard.cli.source") as source, patch("sys.stderr"):
            for args in (("--limit", "-1"), ("-c", "missing-contract.json")):
                self.assertEqual(main(["check", "-", *args]), 2)
                source.assert_not_called()

    def test_stdout_failure(self):
        with patch("sys.stdout") as stdout, patch("sys.stderr"):
            stdout.buffer.flush.side_effect = BrokenPipeError()
            self.assertEqual(main(["check", "examples/orders.csv"]), 2)
            stdout.buffer.close.assert_called_once()

    def test_examples(self):
        for file, status in (("orders", 0), ("review", 1)):
            run = invoke("check", f"examples/{file}.csv", "-c", "examples/orders.json",
                         "-f", "json")
            self.assertEqual(run.returncode, status, run.stderr)
            report = json.loads(run.stdout)
            self.assertEqual(report["rows"], 3)
            self.assertEqual(sum(report["counts"].values()), status * 6)

    def test_stdin(self):
        for delim, sep in (("tab", "\t"), ("pipe", "|"), ("semicolon", ";")):
            data = f"\ufeffa{sep}b\nx{sep}y\n".encode()
            run = invoke("check", "-", "-d", delim, data=data)
            self.assertEqual(run.returncode, 0)
            self.assertIn(b"2 columns", run.stdout)

    def test_failures(self):
        for args in (("check", "secret-location.csv"), ("check", "-", "--limit", "-1"),
                     ("check", "-", "--limit", "1001"), ("check", "-")):
            run = invoke(*args, data=b"secret\xff")
            self.assertEqual(run.returncode, 2)
            self.assertFalse(run.stdout)
            self.assertNotIn(b"secret", run.stderr)
            self.assertNotIn(b"Traceback", run.stderr)

    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as root:
            contract = str(Path(root) / "rules.json")
            data = b"date\n2024-01-03\n"
            self.assertEqual(invoke("infer", "-", "-o", contract, data=data).returncode, 0)
            run = invoke("check", "-", "-c", contract, data=b"date\nyesterday\n")
            self.assertEqual(run.returncode, 1)
            self.assertIn(b"type:", run.stdout)

    def test_collision(self):
        with tempfile.TemporaryDirectory() as root:
            file = Path(root) / "source.csv"
            file.write_bytes(b"a\n1\n")
            run = invoke("check", str(file), "-o", str(file))
            self.assertEqual(run.returncode, 2)
            self.assertEqual(file.read_bytes(), b"a\n1\n")

    def test_html(self):
        run = invoke("check", "-", "-f", "html", "--limit", "0", data=b"a\n@private\n")
        self.assertEqual(run.returncode, 1)
        self.assertIn(b"1 additional findings omitted", run.stdout)
        self.assertNotIn(b"private", run.stdout)

    def test_missing_columns(self):
        data = b"order_id,line,amount,note\nA,1,2.50,ok\n"
        for fmt in ("json", "text", "html"):
            run = invoke("check", "-", "-c", "examples/orders.json", "-f", fmt, data=data)
            self.assertEqual(run.returncode, 1, run.stderr)
            self.assertNotIn(b"currency", run.stdout)
            if fmt == "json":
                issues = json.loads(run.stdout)["samples"]
                self.assertEqual([(i["column"], i["contract_column"]) for i in issues],
                                 [(0, 3), (0, 5)])
            else:
                self.assertIn(b"contract column 5", run.stdout)

    def test_lint(self):
        run = invoke("lint", "examples/orders.json")
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(run.stdout.splitlines(), [b"VALID | 6 columns"])

    def test_lint_failure(self):
        with tempfile.TemporaryDirectory() as root:
            file = Path(root) / "secret.json"
            file.write_text('{"version":1,"columns":{"private_name":{"typo":1}}}')
            run = invoke("lint", str(file))
            self.assertEqual(run.returncode, 2)
            self.assertFalse(run.stdout)
            self.assertNotIn(b"secret", run.stderr)
            self.assertNotIn(b"private_name", run.stderr)

    def test_invoice_walkthrough(self):
        args = ("check", "-", "-c", "examples/starters/invoices.json")
        data = b"invoice,issued,due,gross\nI1,2026-03-01,2026-02-01,8.35\n"
        run = invoke(*args, data=data)
        self.assertEqual(run.returncode, 1)
        self.assertIn(b"record 1 / column 3 / comparison", run.stdout)
        amended = data.replace(b"2026-02-01", b"2026-04-01")
        self.assertEqual(invoke(*args, data=amended).returncode, 0)
