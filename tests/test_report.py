import unittest

from rowguard.report import report, table
from rowguard.results import Result


class Report(unittest.TestCase):
    def test_escape(self):
        html = table("<x>", ["<x>"], [["<x>"]])
        self.assertNotIn("<x>", html)
        self.assertEqual(html.count("&lt;x&gt;"), 3)

    def test_policy(self):
        html = report(Result())
        self.assertIn("default-src 'none'", html)
        self.assertNotIn("<script", html)
        self.assertIn("PASS", html)
