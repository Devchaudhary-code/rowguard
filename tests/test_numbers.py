import unittest

from rowguard.numbers import amount


class Numbers(unittest.TestCase):
    def test_exact(self):
        self.assertGreater(amount("9007199254740992.01"), amount("9007199254740992"))

    def test_invalid(self):
        for value in ("", "1e2", "NaN", "inf", "1,23", "1.", "9" * 129):
            with self.subTest(value=value):
                self.assertIsNone(amount(value))
