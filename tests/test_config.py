import unittest

from rowguard.config import decode
from rowguard.errors import InputError


class Config(unittest.TestCase):
    def test_invalid(self):
        for raw in (b'{"x":{"a":1,"a":2}}', b"\xff", b"[" * 5000, b"x" * 262145):
            with self.assertRaises(InputError):
                decode(raw)

    def test_bom(self):
        self.assertIn("x", decode(b'\xef\xbb\xbf{"version":1,"columns":{"x":{}}}')["columns"])
