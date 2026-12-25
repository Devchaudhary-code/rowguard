"""Anchored, application-defined patterns. Contracts cannot supply regexes."""
import re

PATTERNS = {
    "digits": r"[0-9]+",
    "postal_de": r"[0-9]{5}",
    "zip_us": r"[0-9]{5}(?:-[0-9]{4})?",
}


def matches(name, value):
    return re.fullmatch(PATTERNS[name], value, flags=re.ASCII) is not None
