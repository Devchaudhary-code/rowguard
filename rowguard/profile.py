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
