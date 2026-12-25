from .errors import InputError
from .types import KINDS


def require(condition):
    if not condition:
        raise InputError("Invalid contract. Check keys, types and bounds.")


def column(rule):
    require(isinstance(rule, dict))
    require(rule.keys() <= {"type", "required", "unique"})
    require(rule.get("type", "text") in KINDS)
    for key in ("required", "unique"):
        require(isinstance(rule.get(key, False), bool))
    return dict(rule)
