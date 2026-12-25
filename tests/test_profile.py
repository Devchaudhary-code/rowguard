import io
import unittest

from rowguard.contract import compile_contract
from rowguard.errors import InputError
from rowguard.profile import infer


class Inference(unittest.TestCase):
    def test_inference(self):
        data = "id,cost,day,notes\n007,1,2024-01-01,\n008,1.3,,\n"
        fields = compile_contract(infer(io.StringIO(data)))["columns"]
        self.assertEqual([f["type"] for f in fields.values()],
                         ["text", "decimal", "date", "text"])
        self.assertEqual([f["required"] for f in fields.values()], [True, True, False, False])

    def test_ambiguous(self):
        for data in ("a,a\n", "=a\n", "a,b\n1", ""):
            with self.assertRaises(InputError):
                infer(io.StringIO(data))

    def test_header_only(self):
        with self.assertRaisesRegex(InputError, "data record"):
            infer(io.StringIO("sku,price\n"))
