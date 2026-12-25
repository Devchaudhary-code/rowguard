import unittest

from scripts.verify import private_artifact


class ReleaseGate(unittest.TestCase):
    def test_private_artifacts(self):
        for name in ("private-customer.JSON", "docs/PRIVATE-test.json", "a.RePoRt.JsOn",
                     "private/x", "nested/Private/y.txt", ".ENV.bak", "raw/data.CSV",
                     "examples/raw/user.csv", "test.KEY", "output.html"):
            with self.subTest(name=name):
                self.assertTrue(private_artifact(name))

    def test_public_fixtures(self):
        for name in ("examples/orders.csv", "examples/orders.json", "tests/test_privacy.py"):
            self.assertFalse(private_artifact(name))
