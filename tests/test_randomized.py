import csv
import io
import random
import unittest

from rowguard.source import DELIMITERS, records


class RoundTrip(unittest.TestCase):
    def test_rows(self):
        rng = random.Random(422)
        for dialect, sep in DELIMITERS.items():
            stream = io.StringIO(newline="")
            rows = [["".join(rng.choices('xß猫\n\r\t,";|', k=rng.randrange(20)))
                     for _ in range(7)] for _ in range(500)]
            csv.writer(stream, delimiter=sep).writerows(rows)
            stream.seek(0)
            self.assertEqual(list(records(stream, dialect)), rows)
