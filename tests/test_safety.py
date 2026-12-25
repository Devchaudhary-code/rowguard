import unittest

from rowguard.safety import formula


class Safety(unittest.TestCase):
    def test_prefixes(self):
        for value in ("=1+1", " @x", "\ufeff+sum", "－abc", "\t1", "-1+2"):
            self.assertTrue(formula(value))

    def test_ledger(self):
        for value in ("-10.00", "+3", "a=b", "", "alpha"):
            self.assertFalse(formula(value))
