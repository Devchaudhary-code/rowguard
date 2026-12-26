import io
import json
import unittest

from rowguard.overview import overview
from rowguard.overview_render import as_json, summary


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
