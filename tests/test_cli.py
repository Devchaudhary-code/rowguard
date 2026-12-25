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
