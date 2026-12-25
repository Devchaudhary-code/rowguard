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

    def test_volume(self):
        self.assertEqual(self.check("a,b\n").counts, {"too_few": 1})
        self.assertFalse(self.check("a,b\n", min_rows=0).counts)
        self.assertEqual(self.check("a,b\n1,2\n", min_rows=0, max_rows=0).counts,
                         {"too_many": 1})

    def test_key(self):
        r = self.check("b,a\n1,x\n2,x\n1,x\n1,\n", key=["a", "b"])
        self.assertEqual(r.counts, {"duplicate_key": 1, "blank_key": 1})

    def test_unique(self):
        spec = {"columns": {"a": {"unique": True}}}
        r = scan(io.StringIO("a\n1\n1\n1\n"), spec)
        self.assertEqual(r.counts, {"duplicate": 2})

    def test_reconciliation(self):
        spec = compile_contract({"version": 1, "columns": {
            "net": {"type": "decimal", "total": "3.01"}, "name": {}}})
        r = scan(io.StringIO("name,net\na,1.00\nb,2.00\n"), spec)
        self.assertEqual(r.bad_rows, 0)
        self.assertEqual(r.samples, [{"code": "total", "column": 2, "record": 0}])
