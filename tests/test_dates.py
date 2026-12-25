import unittest

from rowguard.dates import iso_date


class Dates(unittest.TestCase):
    def test_leap_year(self):
        self.assertTrue(iso_date("2000-02-29"))
        self.assertFalse(iso_date("1900-02-29"))

    def test_strict_format(self):
        for value in ("20240101", "2024-W01-1", "2024-1-2", "0000-01-01"):
            self.assertFalse(iso_date(value))
