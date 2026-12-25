import unittest

from rowguard.types import valid


class Types(unittest.TestCase):
    def test_formats(self):
        for kind, good, bad in [
            ("integer", "-9", "2.0"), ("decimal", "2.0", "2,0"),
            ("email", "a+b@example.org", "a@@b.org"),
            ("boolean", "TRUE", "0"), ("date", "2024-01-31", "2024-02-31")
        ]:
            with self.subTest(kind=kind):
                self.assertTrue(valid(kind, good))
                self.assertFalse(valid(kind, bad))

    def test_unknown(self):
        with self.assertRaises(ValueError):
            valid("custom", "abc")
