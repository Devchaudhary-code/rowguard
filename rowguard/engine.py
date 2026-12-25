from .fields import problems
from .headers import check_header, compare
from .keys import Keys
from .relations import resolve, violations
from .results import Result
from .source import records
from .totals import Totals


def scan(stream, spec=None, delimiter="comma", limit=50):
    result = Result(limit)
    source = records(stream, delimiter)
    names = next(source, [])
    check_header(names, result)
    fields = spec["columns"] if spec else {}
    if spec:
        compare(names, spec, result)
    rules = [fields.get(name, {}) for name in names]
    totals = Totals(rules)
    pairs = resolve(names, spec or {})
    keys = Keys()
    key = (spec or {}).get("key", [])
    positions = [names.index(name) for name in key if name in names]
    key_width = max(positions) + 1 if key and len(positions) == len(key) else None
    for index, row in enumerate(source, 1):
        result.rows = index
        totals.observe(row)
        before = sum(result.counts.values())
        if len(row) != len(names):
            result.add("width", index)
        for pos, value in enumerate(row, 1):
            rule = rules[pos - 1] if pos <= len(rules) else {}
            for code in problems(value, rule):
                result.add(code, index, pos)
            if rule.get("unique") and keys.repeated(pos, [value]):
                result.add("duplicate", index, pos)
        if key_width is not None and len(row) >= key_width:
            parts = [row[i] for i in positions]
            if any(not v.strip() for v in parts):
                result.add("blank_key", index)
            elif keys.repeated(0, parts):
                result.add("duplicate_key", index)
        if pairs:
            for column in violations(row, pairs):
                result.add("comparison", index, column)
        result.bad_rows += sum(result.counts.values()) != before
    for pos in totals.mismatches():
        result.add("total", 0, pos)
    policy = spec or {}
    if result.rows < policy.get("min_rows", 1):
        result.add("too_few")
    if result.rows > policy.get("max_rows", 1000000):
        result.add("too_many")
    return result
