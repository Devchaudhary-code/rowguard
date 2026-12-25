from decimal import Context, Decimal

from .numbers import amount


class Totals:
    """128 input digits, up to 126 fractional places and 6 carry digits."""

    def __init__(self, rules):
        self.context = Context(prec=270)
        self.expected = {i: amount(rule["total"]) for i, rule in enumerate(rules)
                         if "total" in rule}
        self.sums = {i: Decimal(0) for i in self.expected}

    def observe(self, row):
        for i in self.expected:
            if i < len(row) and row[i].strip():
                value = amount(row[i])
                if value is not None:
                    self.sums[i] = self.context.add(self.sums[i], value)

    def mismatches(self):
        for i, expected in self.expected.items():
            if self.sums[i] != expected:
                yield i + 1
