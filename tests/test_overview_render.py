import io
import json
import unittest

from rowguard.overview import overview
from rowguard.overview_render import as_json, report, summary


class Rendering(unittest.TestCase):
    def setUp(self):
        self.data = overview(io.StringIO("secret_label,b\nsecret_value,1\n,2\n"))

    def test_json(self):
        output = as_json(self.data)
        self.assertEqual(json.loads(output), self.data)
        self.assertEqual(output, as_json(dict(reversed(list(self.data.items())))))
        self.assertTrue(output.endswith("\n"))

    def test_summary(self):
        text = summary(self.data)
        self.assertIn("PROFILE | 2 records | 2 columns", text)
        self.assertIn("#1 text | 1 filled | 1 blank", text)
        self.assertIn("#2 integer | 2 filled | 0 blank", text)

    def test_missing_ranges(self):
        text = summary(overview(io.StringIO('x\n""\n')))
        self.assertIn("0.00% | length n/a", text)
        self.assertIn("n/a | length n/a", summary(overview(io.StringIO("x\n"))))

    def test_indicators(self):
        text = summary(overview(io.StringIO('x\n" =test\x00\nx"\n')))
        for indicator in ("formula", "padding", "nul", "multiline"):
            self.assertIn(indicator + "=1", text)

    def test_redaction(self):
        for render in (report, summary, as_json):
            with self.subTest(render=render.__name__):
                self.assertNotIn("secret", render(self.data))

    def test_offline(self):
        page = report(self.data)
        self.assertIn("default-src 'none'", page)
        self.assertNotIn("<script", page)
        self.assertIn("Run check", page)
        self.assertEqual(page.count("<table>"), 2)

    def test_tied_coverage(self):
        data = overview(io.StringIO("a,b,c\nx,,\ny,,\n"))
        for render in (report, summary):
            self.assertIn("Most blanks: column 2 (2 of 2)", render(data))

    def test_coverage_messages(self):
        for render in (report, summary):
            self.assertIn("Header only", render(overview(io.StringIO("x\n"))))
            self.assertIn("No blank cells", render(overview(io.StringIO("x\n1\n"))))
