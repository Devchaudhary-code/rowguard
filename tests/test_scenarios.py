"""Portable conformance cases. Each line is a separate unittest."""
import io
import json
import unittest
from pathlib import Path

from rowguard.contract import compile_contract
from rowguard.engine import scan
from rowguard.errors import InputError


class Scenarios(unittest.TestCase):
    def exercise(self, case):
        spec = case.get("contract")
        if spec is not None:
            spec = compile_contract({"version": 1, **spec})
        stream = io.StringIO(case["csv"], newline="")
        result = scan(stream, spec, case.get("delimiter", "comma"))
        self.assertEqual(dict(result.counts), case.get("issues", {}))
        self.assertEqual(result.bad_rows, case.get("affected", 0))
        if "rows" in case:
            self.assertEqual(result.rows, case["rows"])


def scenario(case):
    def run(self):
        if case.get("invalid"):
            with self.assertRaises(InputError):
                self.exercise(case)
        else:
            self.exercise(case)
    return run


for path in sorted(Path(__file__).with_name("scenarios").glob("*.jsonl")):
    for line in path.read_text(encoding="utf-8").splitlines():
        case = json.loads(line)
        name = f"test_{path.stem}_{case['name']}"
        if hasattr(Scenarios, name):
            raise ValueError(f"Duplicate scenario {name}")
        setattr(Scenarios, name, scenario(case))
