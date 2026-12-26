"""One-pass positional statistics. Never retain header names in the result."""
from .profile import Candidate


class Column:
    def __init__(self):
        self.candidate = Candidate()
        self.shortest = self.longest = None

    def observe(self, value):
        self.candidate.observe(value)
        if value.strip():
            size = len(value)
            self.shortest = size if self.shortest is None else min(size, self.shortest)
            self.longest = size if self.longest is None else max(size, self.longest)

    def export(self, position):
        return {
            "column": position,
            "type": self.candidate.rule()["type"] if self.candidate.present else None,
            "shortest": self.shortest,
            "longest": self.longest,
            "filled": self.candidate.present,
            "blank": self.candidate.empty,
        }
