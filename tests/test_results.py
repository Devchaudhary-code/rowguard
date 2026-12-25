import unittest

from rowguard.results import Result


class Results(unittest.TestCase):
    def test_counts(self):
        for limit in (0, 3, 10):
            result = Result(limit)
            self.assertEqual(result.export()["status"], "pass")
            for i in range(10):
                result.add("required", i + 1, 2)
            data = result.export()
            self.assertEqual(data["status"], "review")
            self.assertEqual(data["omitted"], 10 - limit)
            self.assertEqual(data["counts"], {"required": 10})
