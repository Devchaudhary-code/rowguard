import json

from .contract import compile_contract
from .errors import InputError


def distinct(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise InputError("Duplicate contract key.")
    return result


def decode(raw: bytes):
    if len(raw) > 262144:
        raise InputError("Contract exceeds 256 KiB.")
    try:
        spec = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=distinct)
    except (ValueError, RecursionError):
        raise InputError("Expected UTF-8 JSON contract.") from None
    return compile_contract(spec)
