import unittest

from rowguard.overview import Column


class Metrics(unittest.TestCase):
    def measure(self, *values):
        column = Column()
        for value in values:
            column.observe(value)
        return column.export(1)

    def test_blanks(self):
        item = self.measure("", "  ", "0", "false")
        self.assertEqual((item["filled"], item["blank"]), (2, 2))
