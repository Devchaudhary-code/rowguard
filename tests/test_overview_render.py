import io
import json
import unittest

from rowguard.overview import overview
from rowguard.overview_render import as_json


class Rendering(unittest.TestCase):
    def setUp(self):
        self.data = overview(io.StringIO("secret_label,b\nsecret_value,1\n,2\n"))

    def test_json(self):
        output = as_json(self.data)
        self.assertEqual(json.loads(output), self.data)
        self.assertEqual(output, as_json(dict(reversed(list(self.data.items())))))
        self.assertTrue(output.endswith("\n"))
