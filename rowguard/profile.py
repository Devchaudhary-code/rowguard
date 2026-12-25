from .types import KINDS, valid


class Candidate:
    def __init__(self):
        self.kinds = list(KINDS)
        self.present = 0
        self.empty = 0

    def observe(self, value):
        if not value.strip():
            self.empty += 1
            return
        self.present += 1
        if len(value) > 1 and value[0] == "0" and value[1].isdigit():
            self.kinds = ["text"]
        self.kinds = [k for k in self.kinds if valid(k, value)]

    def rule(self):
        return {"type": self.kinds[0] if self.present else "text",
                "required": bool(self.present and not self.empty)}


def infer(stream, delimiter="comma"):
    from .errors import InputError
    from .headers import check_header
    from .results import Result
    from .source import records

    rows = records(stream, delimiter)
    names = next(rows, [])
    result = Result()
    check_header(names, result)
    if result.counts:
        raise InputError("Fix header issues before inference.")
    candidates = {name: Candidate() for name in names}
    count = 0
    for count, row in enumerate(rows, 1):
        if len(row) != len(names):
            raise InputError("Fix inconsistent row widths before inference.")
        for candidate, value in zip(candidates.values(), row):
            candidate.observe(value)
    if not count:
        raise InputError("Inference needs at least one data record after the header.")
    return {"version": 1, "columns": {k: v.rule() for k, v in candidates.items()}}
