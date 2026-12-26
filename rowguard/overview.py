"""One-pass positional statistics. Never retain header names in the result."""
from .profile import Candidate
from .safety import formula


class Column:
    def __init__(self):
        self.candidate = Candidate()
        self.shortest = self.longest = None
        self.multiline = 0
        self.padding = self.nul = self.formulas = 0

    def observe(self, value):
        self.candidate.observe(value)
        self.multiline += "\n" in value or "\r" in value
        self.formulas += formula(value)
        self.padding += value.strip() != value
        self.nul += "\x00" in value
        if value.strip():
            size = len(value)
            self.shortest = size if self.shortest is None else min(size, self.shortest)
            self.longest = size if self.longest is None else max(size, self.longest)

    def export(self, position):
        total = self.candidate.present + self.candidate.empty
        return {
            "filled_percent": round(100 * self.candidate.present / total, 2) if total else None,
            "column": position,
            "type": self.candidate.rule()["type"] if self.candidate.present else None,
            "shortest": self.shortest,
            "longest": self.longest,
            "multiline": self.multiline,
            "formula": self.formulas,
            "padding": self.padding,
            "nul": self.nul,
            "filled": self.candidate.present,
            "blank": self.candidate.empty,
        }
