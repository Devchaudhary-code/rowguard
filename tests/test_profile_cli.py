import json
import tempfile
import unittest
from pathlib import Path

from tests.test_cli import invoke


class ProfileCLI(unittest.TestCase):
    def test_orders(self):
        run = invoke("profile", "examples/orders.csv")
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn(b"3 records | 6 columns", run.stdout)
        self.assertNotIn(b"order_id", run.stdout)

    def test_bom(self):
        data = "\ufeffname;value\nMünchen;3.50\n".encode()
        run = invoke("profile", "-", "-d", "semicolon", "-f", "json", data=data)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertNotIn("München".encode(), run.stdout)
        self.assertEqual(json.loads(run.stdout)["columns"][1]["type"], "decimal")

    def test_status(self):
        data = b"a\n=1\n"
        run = invoke("profile", "-", data=data)
        self.assertEqual(run.returncode, 0)
        self.assertIn(b"formula=1", run.stdout)
        self.assertNotIn(b"PASS", run.stdout)
        self.assertEqual(invoke("check", "-", data=data).returncode, 1)

    def test_exclusive(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "summary.html"
            args = ("profile", "-", "-f", "html", "-o", str(path))
            run = invoke(*args, data=b"x\n1\n")
            self.assertEqual(run.returncode, 0)
            self.assertFalse(run.stdout)
            content = path.read_bytes()
            self.assertIn(b"Column profile", content)
            self.assertEqual(invoke(*args, data=b"a,b\n1,2\n").returncode, 2)
            self.assertEqual(path.read_bytes(), content)

    def test_atomic_parse(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "summary.json"
            run = invoke("profile", "-", "-o", str(path), data=b"a,b\n1,2\nsecret\n")
            self.assertEqual(run.returncode, 2)
            self.assertFalse(path.exists())
            self.assertIn(b"record 2", run.stderr)
            self.assertNotIn(b"secret", run.stderr)

    def test_encoding(self):
        run = invoke("profile", "-", data=b"x\nsensitive\xff")
        self.assertEqual(run.returncode, 2)
        self.assertFalse(run.stdout)
        self.assertNotIn(b"sensitive", run.stderr)

    def test_contract_flags(self):
        for flag, value in (("-c", "private.json"), ("--limit", "3")):
            run = invoke("profile", "-", flag, value, data=b"a\nb\n")
            self.assertEqual(run.returncode, 2)
            self.assertNotIn(b"private", run.stderr)

    def test_duplicate_flags(self):
        for args in (("-f", "json", "--format=text"), ("-d", "tab", "-d", "pipe")):
            self.assertEqual(invoke("profile", "-", *args, data=b"a\nb\n").returncode, 2)

    def test_catalog(self):
        run = invoke("profile", "examples/profile.csv", "-f", "json")
        self.assertEqual(run.returncode, 0, run.stderr)
        data = json.loads(run.stdout)
        self.assertEqual(data["rows"], 4)
        self.assertEqual([x["filled_percent"] for x in data["columns"]], [100, 75, 75, 75])
        self.assertEqual(data["columns"][3]["multiline"], 1)

    def test_inference_parity(self):
        path = "examples/profile.csv"
        profile = json.loads(invoke("profile", path, "-f", "json").stdout)
        draft = json.loads(invoke("infer", path).stdout)
        self.assertEqual([x["type"] for x in profile["columns"]],
                         [x["type"] for x in draft["columns"].values()])
