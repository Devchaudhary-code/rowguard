import json
import tempfile
import unittest
from pathlib import Path

from tests.test_cli import invoke


class ContractWorkflows(unittest.TestCase):
    def check(self, data, **spec):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'rules.json'
            path.write_text(json.dumps(dict(version=1, **spec)), encoding='utf-8')
            return invoke('check', '-', '-f', 'json', '-c', str(path), data=data)

    def test_conflicting_choices(self):
        for rule in (dict(type='integer', choices=['N/A']),
                     dict(type='integer', min='2', choices=['1', '2']),
                     dict(max_length=2, choices=['EUR'])):
            with self.subTest(rule=rule):
                run = self.check(b'qty\n""\n', columns={'qty': rule})
                self.assertEqual(run.returncode, 2)
                self.assertFalse(run.stdout)

    def test_ragged_keys(self):
        run = self.check(b'id,qty\nX,2,extra\nX,3\n', columns={'id': {}, 'qty': {}}, key=['id'])
        self.assertEqual(run.returncode, 1)
        result = json.loads(run.stdout)
        self.assertEqual(result['counts'], {'width': 1, 'duplicate_key': 1})
        self.assertEqual(result['bad_rows'], 2)
        self.assertEqual(result['samples'][-1]['record'], 2)

    def test_truncated_key(self):
        run = self.check(b'id,qty\nX\nX,3\n', columns={'id': {}, 'qty': {}}, key=['id', 'qty'])
        self.assertEqual(run.returncode, 1)
        self.assertEqual(json.loads(run.stdout)['counts'], {'width': 1})
