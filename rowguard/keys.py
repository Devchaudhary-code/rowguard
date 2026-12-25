from .errors import InputError


class Keys:
    def __init__(self, budget=64 * 1024 * 1024):
        self.remaining = budget
        self.seen = set()

    def repeated(self, position, values):
        if any(not value.strip() for value in values):
            return False
        key = (position, tuple(values))
        if key in self.seen:
            return True
        self.remaining -= 256 + sum(96 + 4 * len(value) for value in values)
        if self.remaining < 0:
            raise InputError("Key budget exceeded. Partition by key or reduce input.")
        self.seen.add(key)
        return False
