import io
import unittest

from rowguard.errors import InputError
from rowguard.source import records


class Source(unittest.TestCase):
    def test_quoted(self):
        data = 'a;b\r\n"x;y";"q""u\nz"\r\n'
        self.assertEqual(list(records(io.StringIO(data), "semicolon")),
                         [["a", "b"], ["x;y", 'q"u\nz']])

    def test_limits(self):
        for data in ('"open', "," * 256, "a" * 131073, "a" * 262145):
            with self.assertRaises(InputError):
                list(records(io.StringIO(data)))

    def test_multiline_limit(self):
        field = '"' + ("a" * 60000 + "\n") * 2 + '"'
        with self.assertRaisesRegex(InputError, "Record exceeds"):
            list(records(io.StringIO(",".join([field] * 10))))
