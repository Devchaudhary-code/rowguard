import unittest

from rowguard.fields import problems


class Fields(unittest.TestCase):
    def test_bounds(self):
        rule = dict(type="decimal", min="1", max="2")
        for value, expected in (("0", ["below_min"]), ("1", []), ("2.01", ["above_max"]),
                                ("x", ["type"]), ("", [])):
            self.assertEqual(list(problems(value, rule)), expected)

    def test_text(self):
        self.assertEqual(list(problems(" ", dict(required=True))), ["padding", "required"])
        self.assertEqual(list(problems("abc", dict(max_length=1, choices=["a"]))),
                         ["choice", "length"])
