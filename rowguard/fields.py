from .numbers import amount
from .safety import formula
from .types import valid


def problems(value, rule):
    if formula(value):
        yield "formula"
    if not value.strip():
        if rule.get("required"):
            yield "required"
        return
    if not valid(rule.get("type", "text"), value):
        yield "type"
