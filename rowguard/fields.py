from .formats import matches
from .numbers import amount
from .safety import formula
from .types import valid


def problems(value, rule):
    if formula(value):
        yield "formula"
    if "\x00" in value:
        yield "nul"
    if value.strip() != value:
        yield "padding"
    if not value.strip():
        if rule.get("required"):
            yield "required"
        return
    if not valid(rule.get("type", "text"), value):
        yield "type"
    elif "min" in rule and amount(value) < amount(rule["min"]):
        yield "below_min"
    elif "max" in rule and amount(value) > amount(rule["max"]):
        yield "above_max"
    if "format" in rule and not matches(rule["format"], value):
        yield "format"
    if "choices" in rule and value not in rule["choices"]:
        yield "choice"
    if "max_length" in rule and len(value) > rule["max_length"]:
        yield "length"
    if "min_length" in rule and len(value) < rule["min_length"]:
        yield "too_short"
    if "scale" in rule and amount(value) is not None:
        if len(value.partition(".")[2]) > rule["scale"]:
            yield "scale"
    if ("earliest" in rule or "latest" in rule) and valid("date", value):
        if value < rule.get("earliest", value):
            yield "early"
        if value > rule.get("latest", value):
            yield "late"
