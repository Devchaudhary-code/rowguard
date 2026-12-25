"""Executable examples for real import workflows."""
import io
import json
import unittest
from pathlib import Path

from rowguard.config import decode
from rowguard.engine import scan


class Starters(unittest.TestCase):
    def exercise(self, name, example):
        contract = decode((ROOT / (name + ".json")).read_bytes())
        clean = scan(io.StringIO(example["pass"]), contract)
        self.assertFalse(clean.counts)
        self.assertGreater(clean.rows, 0)
        broken = scan(io.StringIO(example["review"]), contract)
        self.assertEqual(dict(broken.counts), example["issues"])


ROOT = Path(__file__).resolve().parents[1] / "examples" / "starters"
for file in sorted(ROOT.glob("*.json")):
    example = json.loads(file.with_suffix(".case").read_text(encoding="utf-8"))
    setattr(Starters, "test_" + file.stem,
            lambda self, n=file.stem, ex=example: self.exercise(n, ex))
