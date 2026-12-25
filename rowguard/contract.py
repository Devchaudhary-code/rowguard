from .errors import InputError
from .fields import problems
from .formats import PATTERNS
from .numbers import amount
from .relations import validate_pairs
from .safety import formula
from .types import KINDS, valid


COLUMN_KEYS = frozenset({
    "type", "required", "unique", "min", "max", "choices", "max_length",
    "total", "format", "min_length", "scale", "earliest", "latest",
})


def require(condition):
    if not condition:
        raise InputError("Invalid contract. Check keys, types and bounds.")


def column(rule):
    require(isinstance(rule, dict))
    require(rule.keys() <= COLUMN_KEYS)
    require(rule.get("type", "text") in KINDS)
    if "format" in rule:
        require(rule.get("type", "text") == "text")
        require(isinstance(rule["format"], str) and rule["format"] in PATTERNS)
    for key in ("required", "unique"):
        require(isinstance(rule.get(key, False), bool))

    for key in ("min", "max", "total"):
        if key in rule:
            require(rule.get("type") in ("integer", "decimal"))
            require(isinstance(rule[key], str) and amount(rule[key]) is not None)
    if "min" in rule and "max" in rule:
        require(amount(rule["min"]) <= amount(rule["max"]))
    size = rule.get("max_length", 131072)
    require(type(size) is int and 1 <= size <= 131072)
    minimum = rule.get("min_length", 1)
    require(type(minimum) is int and 1 <= minimum <= size)
    if "scale" in rule:
        require(rule.get("type") == "decimal")
        require(type(rule["scale"]) is int and 0 <= rule["scale"] <= 126)
    for edge in ("earliest", "latest"):
        if edge in rule:
            require(rule.get("type") == "date")
            require(isinstance(rule[edge], str) and valid("date", rule[edge]))
    if "earliest" in rule and "latest" in rule:
        require(rule["earliest"] <= rule["latest"])
    if "choices" in rule:
        choices = rule["choices"]
        require(isinstance(choices, list) and 0 < len(choices) <= 500)
        require(all(isinstance(x, str) and x.strip() == x and 0 < len(x) <= size for x in choices))
        require(len(set(choices)) == len(choices))
        constraints = {k: v for k, v in rule.items() if k != "choices"}
        require(all(not any(problems(value, constraints)) for value in choices))
    return dict(rule)


def compile_contract(spec):
    require(isinstance(spec, dict))
    require(spec.keys() <= {"version", "columns", "min_rows", "max_rows", "ordered", "key", "less_equal"})
    require(type(spec.get("version")) is int and spec["version"] == 1)
    fields = spec.get("columns")
    require(isinstance(fields, dict) and 1 <= len(fields) <= 256)
    require(all(isinstance(k, str) and k.strip() == k and 0 < len(k) <= 256
                and k.isprintable() and not formula(k) for k in fields))
    require(isinstance(spec.get("ordered", False), bool))
    if "key" in spec:
        key = spec["key"]
        require(isinstance(key, list) and 1 <= len(key) <= 16)
        require(all(isinstance(name, str) and name in fields for name in key))
        require(len(set(key)) == len(key))
    low, high = spec.get("min_rows", 1), spec.get("max_rows", 1000000)
    require(type(low) is int and type(high) is int and 0 <= low <= high <= 1000000)
    compiled = {k: column(v) for k, v in fields.items()}
    validate_pairs(spec.get("less_equal", []), compiled)
    return {**spec, "columns": compiled}
