import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


def invoke(*args, data=b""):
    return subprocess.run([sys.executable, "-m", "rowguard", *args],
                          input=data, capture_output=True, timeout=15)


class CLI(unittest.TestCase):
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
