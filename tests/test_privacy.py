import io
import unittest

from rowguard.engine import scan
from rowguard.render import as_json, summary
from rowguard.report import report


class Privacy(unittest.TestCase):
    def test_redaction(self):
        result = scan(io.StringIO("secret_name\n=secret_value\n=secret_value\n"), limit=1)
        for render in (report, as_json, summary):
            payload = render(result)
            self.assertNotIn("secret", payload)
            self.assertIn("formula", payload)
            self.assertIn("omitted", payload)
