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
