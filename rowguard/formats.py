"""Anchored, application-defined patterns. Contracts cannot supply regexes."""
import re

PATTERNS = {
    "digits": r"[0-9]+",
    "postal_de": r"[0-9]{5}",
}


def matches(name, value):
    return re.fullmatch(PATTERNS[name], value, flags=re.ASCII) is not None
