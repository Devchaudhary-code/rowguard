"""One-pass positional statistics. Never retain header names in the result."""
from .profile import Candidate


class Column:
    def __init__(self):
        self.candidate = Candidate()

    def observe(self, value):
        self.candidate.observe(value)

    def export(self, position):
        return {
            "column": position,
            "filled": self.candidate.present,
            "blank": self.candidate.empty,
        }
