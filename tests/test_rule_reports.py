import io
import unittest

from rowguard.contract import compile_contract
from rowguard.engine import scan
from rowguard.render import as_json, summary
from rowguard.report import report


class RuleReports(unittest.TestCase):
    def test_formats(self):
        spec = compile_contract({
            "version": 1,
            "columns": {
                "secret_code": {"format": "digits", "min_length": 12},
                "price": {"type": "decimal", "scale": 2},
                "start": {"type": "date", "latest": "2025-12-31"},
                "end": {"type": "date", "earliest": "2025-01-01"},
            },
            "less_equal": [["start", "end"]],
        })
        data = "secret_code,price,start,end\nsecret,2.555,2026-01-01,2024-01-01\n"
        expected = {"format", "too_short", "scale", "late", "early", "comparison"}
        for cap in (0, 1, 6):
            result = scan(io.StringIO(data), spec, limit=cap)
            self.assertEqual(len(result.samples), cap)
            self.assertEqual(result.bad_rows, 1)
            self.assertEqual(set(result.counts), expected)
            for render in (summary, report, as_json):
                text = render(result)
                self.assertNotIn("secret", text)
                self.assertNotIn("2.555", text)
                for code in expected:
                    self.assertIn(code, text)

    def test_reordered(self):
        spec = compile_contract({
            "version": 1,
            "columns": {"low": {"type": "integer"}, "high": {"type": "integer"}},
            "less_equal": [["low", "high"]],
        })
        result = scan(io.StringIO("high,low\n1,2\n"), spec)
        self.assertEqual(result.samples, [{"record": 1, "column": 1, "code": "comparison"}])
