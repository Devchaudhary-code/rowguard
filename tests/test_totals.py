import unittest

from rowguard.totals import Totals


class Reconcile(unittest.TestCase):
    def test_precision(self):
        totals = Totals([{}, {"total": "0.01"}, {"total": "9"}])
        for number in ("9" * 100, "0.01", "-" + "9" * 100):
            totals.observe(["id", number, "2"])
        self.assertEqual(list(totals.mismatches()), [3])

    def test_optional(self):
        totals = Totals([{"total": "0"}])
        for row in ([], [""], ["1"], ["-1"]):
            totals.observe(row)
        self.assertFalse(list(totals.mismatches()))
