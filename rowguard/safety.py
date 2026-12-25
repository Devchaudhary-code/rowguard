import unicodedata

from .numbers import amount


def formula(value: str) -> bool:
    # Signed numbers are common in ledgers. Only exempt plain fixed point.
    if value.startswith(("\t", "\r", "\n")):
        return True
    for i, char in enumerate(value):
        if char.isspace() or unicodedata.category(char) in ("Cf", "Cc"):
            continue
        return (unicodedata.normalize("NFKC", char).startswith(("=", "@", "+", "-"))
                and amount(value[i:]) is None)
    return False
