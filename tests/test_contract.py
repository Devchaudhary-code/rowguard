import unittest

from rowguard.contract import compile_contract
from rowguard.errors import InputError


class Contract(unittest.TestCase):
    def test_bad_rules(self):
        for rule in ({"reqired": True}, {"type": "money"}, {"unique": 1},
                     {"max_length": True}, {"choices": ["a", "a"]},
                     {"type": "decimal", "min": "2", "max": "1"}, {"min": 3}):
            with self.subTest(rule=rule), self.assertRaises(InputError):
                compile_contract({"version": 1, "columns": {"x": rule}})

    def test_bad_tables(self):
        for patch in ({"version": True}, {"columns": {}}, {"min_rows": -1},
                      {"columns": {" ": {}}}, {"extra": 0}, {"ordered": 1}):
            with self.assertRaises(InputError):
                compile_contract({"version": 1, "columns": {"x": {}}, **patch})

    def test_choice_safety(self):
        for spec in ({"x": {"choices": ["=x"]}}, {"=x": {}}):
            with self.assertRaises(InputError):
                compile_contract({"version": 1, "columns": spec})
        compile_contract({"version": 1, "columns": {
            "x": {"type": "integer", "choices": ["-1", "2"]}}})

    def test_format_policy(self):
        for rule in ({"format": "unknown"}, {"format": []},
                     {"type": "integer", "format": "digits"},
                     {"format": "digits", "choices": ["1A"]}):
            with self.subTest(rule=rule), self.assertRaises(InputError):
                compile_contract({"version": 1, "columns": {"code": rule}})

    def test_comparison_budget(self):
        names = [f"field{i}" for i in range(34)]
        spec = {"version": 1, "columns": {k: {"type": "date"} for k in names},
                "less_equal": [[names[0], k] for k in names[1:]]}
        with self.assertRaises(InputError):
            compile_contract(spec)
        spec["less_equal"].pop()
        self.assertEqual(len(compile_contract(spec)["less_equal"]), 32)
