from .errors import InputError
from .types import KINDS


def require(condition):
    if not condition:
        raise InputError("Invalid contract. Check keys, types and bounds.")


def column(rule):
    require(isinstance(rule, dict))
    require(rule.keys() <= {"type", "required", "unique", "min", "max", "choices", "max_length"})
    require(rule.get("type", "text") in KINDS)
    for key in ("required", "unique"):
        require(isinstance(rule.get(key, False), bool))
    from .numbers import amount

    for key in ("min", "max"):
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
