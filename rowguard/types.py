import re

from .dates import iso_date
from .numbers import amount


def valid(kind: str, value: str) -> bool:
    match kind:
        case "text":
            return True
        case "integer":
            return amount(value) is not None and "." not in value
        case "decimal":
            return amount(value) is not None
        case "date":
            return iso_date(value)
        case "boolean":
            return value.casefold() in {"true", "false"}
        case "email":
            return len(value) <= 254 and bool(re.fullmatch(
                r"[^@\s]+@[^@.\s]+(?:\.[^@.\s]+)+", value))
        case _:
            raise ValueError("Unknown field type")


KINDS = ("integer", "decimal", "date", "boolean", "email", "text")
