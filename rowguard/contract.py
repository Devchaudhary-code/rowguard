from .errors import InputError
from .numbers import amount
from .types import KINDS


def require(condition):
    if not condition:
        raise InputError("Invalid contract. Check keys, types and bounds.")


def column(rule):
    require(isinstance(rule, dict))
    require(rule.keys() <= {"type", "required", "unique", "min", "max", "choices", "max_length", "total"})
    require(rule.get("type", "text") in KINDS)
    for key in ("required", "unique"):
        require(isinstance(rule.get(key, False), bool))

    for key in ("min", "max", "total"):
        if key in rule:
            require(rule.get("type") in ("integer", "decimal"))
            require(isinstance(rule[key], str) and amount(rule[key]) is not None)
    if "min" in rule and "max" in rule:
        require(amount(rule["min"]) <= amount(rule["max"]))
    if "choices" in rule:
        choices = rule["choices"]
        require(isinstance(choices, list) and 0 < len(choices) <= 500)
        require(all(isinstance(x, str) and x.strip() == x and x for x in choices))
        require(len(set(choices)) == len(choices))
    size = rule.get("max_length", 1)
    require(type(size) is int and 1 <= size <= 131072)
    return dict(rule)


def compile_contract(spec):
    require(isinstance(spec, dict))
    require(spec.keys() <= {"version", "columns", "min_rows", "max_rows", "ordered", "key"})
    require(type(spec.get("version")) is int and spec["version"] == 1)
    fields = spec.get("columns")
    require(isinstance(fields, dict) and 1 <= len(fields) <= 256)
    require(all(isinstance(k, str) and k.strip() == k and 0 < len(k) <= 256
                and k.isprintable() for k in fields))
    require(isinstance(spec.get("ordered", False), bool))
    if "key" in spec:
        key = spec["key"]
        require(isinstance(key, list) and 1 <= len(key) <= 16)
        require(all(isinstance(name, str) and name in fields for name in key))
        require(len(set(key)) == len(key))
    low, high = spec.get("min_rows", 1), spec.get("max_rows", 1000000)
    require(type(low) is int and type(high) is int and 0 <= low <= high <= 1000000)
    return {**spec, "columns": {k: column(v) for k, v in fields.items()}}
