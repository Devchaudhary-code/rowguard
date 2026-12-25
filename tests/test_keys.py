import unittest

from rowguard.errors import InputError
from rowguard.keys import Keys


class KeysTest(unittest.TestCase):
    def test_identity(self):
        k = Keys()
        for pair in (("x|y", "z"), ("x", "y|z"), ("", "z"), ("", "z")):
            self.assertFalse(k.repeated(0, pair))
        self.assertTrue(k.repeated(0, ("x", "y|z")))
        self.assertFalse(k.repeated(1, ("x", "y|z")))

    def test_budget(self):
        with self.assertRaises(InputError):
            Keys(10).repeated(0, ["x"])
