"""Compare nonblank typed values by header name, regardless of CSV order."""
from .errors import InputError
from .numbers import amount
from .types import valid


def validate_pairs(pairs, fields):
    if not isinstance(pairs, list) or len(pairs) > 32:
        raise InputError("Expected at most 32 comparisons.")
    seen = set()
    for pair in pairs:
        if not (isinstance(pair, list) and len(pair) == 2
                and all(isinstance(k, str) and k in fields for k in pair)):
            raise InputError("Comparison needs two known columns.")
        left, right = pair
        if left == right or tuple(pair) in seen:
            raise InputError("Use distinct columns and unique comparisons.")
        seen.add(tuple(pair))
        kinds = {fields[k].get("type", "text") for k in pair}
        if kinds != {"date"} and not kinds <= {"integer", "decimal"}:
            raise InputError("Compare two dates or two numeric fields.")


def resolve(names, spec):
    fields = spec.get("columns", {})
    positions = {name: i for i, name in enumerate(names)}
    if len(positions) != len(names):
        return []
    return [(positions[a], positions[b], fields[a]["type"], fields[b]["type"])
            for a, b in spec.get("less_equal", []) if a in positions and b in positions]


def violations(row, pairs):
    for left, right, first, second in pairs:
        if max(left, right) >= len(row):
            continue
        a, b = row[left], row[right]
        if not valid(first, a) or not valid(second, b):
            continue
        reversed_order = a > b if first == "date" else amount(a) > amount(b)
        if reversed_order:
            yield right + 1
