from .fields import problems
from .headers import check_header, compare
from .keys import Keys
from .results import Result
from .source import records


def scan(stream, spec=None, delimiter="comma", limit=50):
    result = Result(limit)
    source = records(stream, delimiter)
    names = next(source, [])
    check_header(names, result)
    fields = spec["columns"] if spec else {}
    if spec:
        compare(names, spec, result)
    rules = [fields.get(name, {}) for name in names]
    keys = Keys()
    for index, row in enumerate(source, 1):
        result.rows = index
        before = sum(result.counts.values())
        if len(row) != len(names):
            result.add("width", index)
        for pos, value in enumerate(row, 1):
            rule = rules[pos - 1] if pos <= len(rules) else {}
            for code in problems(value, rule):
                result.add(code, index, pos)
            if rule.get("unique") and keys.repeated(pos, [value]):
                result.add("duplicate", index, pos)
        result.bad_rows += sum(result.counts.values()) != before
    policy = spec or {}
    if result.rows < policy.get("min_rows", 1):
        result.add("too_few")
    if result.rows > policy.get("max_rows", 1000000):
        result.add("too_many")
    return result
