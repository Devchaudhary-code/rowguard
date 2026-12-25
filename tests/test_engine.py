import io
import unittest

from rowguard.contract import compile_contract
from rowguard.engine import scan


class Engine(unittest.TestCase):
    def check(self, data, **options):
        spec = compile_contract(dict(version=1, columns={"a": {}, "b": {}}, **options))
        return scan(io.StringIO(data), spec, limit=0)

    def test_bad_rows(self):
        r = self.check("a,b\n=x, y\n1\n3,4,=z\n")
        self.assertEqual(r.bad_rows, 3)
        self.assertEqual(r.counts, {"width": 2, "formula": 2, "padding": 1})
        self.assertFalse(r.samples)
