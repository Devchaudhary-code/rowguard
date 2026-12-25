"""Each case is a complete JSON document or a partial version 1 contract."""
import json
import unittest
from pathlib import Path

from rowguard.config import decode
from rowguard.errors import InputError


class RejectedContracts(unittest.TestCase):
    pass


def rejection(case):
    def run(self):
        if "raw" in case:
            payload = case["raw"]
        else:
            spec = {"version": 1, "columns": {"x": case.get("rule", {})}}
            spec.update(case.get("table", {}))
            payload = json.dumps(spec)
        with self.assertRaises(InputError):
            decode(payload.encode("utf-8"))
    return run


for line in Path(__file__).with_name("rejected.jsonl").read_text(encoding="utf-8").splitlines():
    case = json.loads(line)
    name = "test_" + case["name"]
    if hasattr(RejectedContracts, name):
        raise ValueError(f"Duplicate contract case {name}")
    setattr(RejectedContracts, name, rejection(case))
