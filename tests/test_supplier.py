import json
import unittest

from tests.test_cli import invoke


class Supplier(unittest.TestCase):
    def test_correct_missing_currency(self):
        data = b'order_id;line;shipped;amount;note\n004;1;;3.50;"Private\nparcel"\n'
        args = ('check', '-', '-d', 'semicolon', '-c', 'examples/orders.json')
        for fmt in ('json', 'text', 'html'):
            with self.subTest(fmt=fmt):
                run = invoke(*args, '-f', fmt, data=data)
                self.assertEqual(run.returncode, 1, run.stderr)
                self.assertNotIn(b'Private', run.stdout)
                self.assertNotIn(b'order_id', run.stdout)
                if fmt == 'json':
                    report = json.loads(run.stdout)
                    self.assertEqual(report['counts'], {'missing': 1})
                    self.assertEqual(report['samples'][0]['contract_column'], 5)
                else:
                    self.assertIn(b'contract column 5', run.stdout.lower())
        fixed = data.replace(b';note', b';currency;note').replace(b'3.50;', b'3.50;EUR;')
        self.assertEqual(invoke(*args, data=fixed).returncode, 0)
