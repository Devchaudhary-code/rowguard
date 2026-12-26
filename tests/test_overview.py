import io
import unittest

from rowguard.errors import InputError
from rowguard.overview import Column, overview


class Metrics(unittest.TestCase):
    def measure(self, *values):
        column = Column()
        for value in values:
            column.observe(value)
        return column.export(1)

    def test_blanks(self):
        item = self.measure("", "  ", "0", "false")
        self.assertEqual((item["filled"], item["blank"]), (2, 2))

    def test_types(self):
        self.assertIsNone(self.measure("", " ")["type"])
        self.assertEqual(self.measure("007", "12")["type"], "text")
        self.assertEqual(self.measure("1", "2.50")["type"], "decimal")

    def test_extrema(self):
        item = self.measure("🙂", "é", "  ", "XYZ")
        self.assertEqual((item["shortest"], item["longest"]), (1, 3))
        self.assertIsNone(self.measure("")["longest"])
        self.assertIsNone(self.measure("")["shortest"])

    def test_padding(self):
        item = self.measure(" ", " a\x00\x00 ", "ok")
        self.assertEqual(item["blank"], 1)
        self.assertEqual(item["padding"], 2)
        self.assertEqual(item["nul"], 1)

    def test_formula_count(self):
        item = self.measure("-1.20", "=1", "\u200b@abc", "A+B", "+2")
        self.assertEqual(item["formula"], 2)

    def test_multiline(self):
        item = self.measure("a\r\nb", "c\nd\ne", "f\rg", "ok")
        self.assertEqual(item["multiline"], 3)

    def test_completeness(self):
        self.assertEqual(self.measure("a", "b", "")["filled_percent"], 66.67)
        self.assertEqual(self.measure("")["filled_percent"], 0)
        self.assertIsNone(self.measure()["filled_percent"])


class Tables(unittest.TestCase):
    def test_headers(self):
        for data in ("", "secret,secret\n", "@secret\n", ",secret\n"):
            with self.subTest(data=data), self.assertRaises(InputError) as caught:
                overview(io.StringIO(data))
            self.assertNotIn("secret", str(caught.exception))

    def test_no_rows(self):
        result = overview(io.StringIO("a,b\n"))
        self.assertEqual(result["rows"], 0)
        self.assertEqual([x["column"] for x in result["columns"]], [1, 2])
        self.assertTrue(all(x["type"] is None for x in result["columns"]))

    def test_width(self):
        for tail in ("x", "x,y,z"):
            data = 'a,b\n"x\ny",1\n' + tail
            with self.assertRaisesRegex(InputError, "record 2"):
                overview(io.StringIO(data))

    def test_semicolon(self):
        data = 'id;item;cost\n001;"a;b";9.50\n002;hat;1\n'
        result = overview(io.StringIO(data), "semicolon")
        self.assertEqual(result["rows"], 2)
        self.assertEqual([c["type"] for c in result["columns"]],
                         ["text", "text", "decimal"])

    def test_dialects(self):
        for delimiter, sep in (("tab", "\t"), ("pipe", "|")):
            data = f'a{sep}b\r\n1{sep}"one\r\ntwo"\r\n'
            result = overview(io.StringIO(data, newline=""), delimiter)
            self.assertEqual(result["rows"], 1)
            self.assertEqual(result["columns"][1]["multiline"], 1)

    def test_stream(self):
        class Source:
            def __init__(self):
                self.rows = iter(["code\n"] + [f"{i}\n" for i in range(500)])

            def readline(self, limit):
                return next(self.rows, "")

        result = overview(Source())
        self.assertEqual(result["rows"], 500)
        self.assertLess(len(str(result)), 500)

    def test_parser_error(self):
        with self.assertRaises(InputError):
            overview(io.StringIO('a,b\n1,2\n3,"open'))
