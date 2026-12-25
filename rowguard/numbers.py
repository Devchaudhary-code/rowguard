import re
from decimal import Decimal

FIXED = re.compile(r"[+-]?[0-9]+(?:\.[0-9]+)?")


def amount(value: str) -> Decimal | None:
    if len(value) <= 128 and FIXED.fullmatch(value):
        return Decimal(value)
    return None
