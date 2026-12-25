import unittest

from rowguard.headers import check_header, compare
from rowguard.results import Result


class Headers(unittest.TestCase):
    def test_invalid(self):
        r = Result()
        check_header(["", "a", "a", "=x"], r)
        self.assertEqual([x["column"] for x in r.samples], [1, 3, 4])

    def test_order(self):
        spec = {"columns": {"b": {}, "a": {}}}
        r = Result()
        compare(["a", "b"], spec, r)
        self.assertFalse(r.counts)
        compare(["a", "c"], dict(spec, ordered=True), r)
        self.assertEqual(r.counts, {"unexpected": 1, "missing": 1, "order": 1})
