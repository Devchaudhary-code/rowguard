"""Anchored, application-defined patterns. Contracts cannot supply regexes."""
import re

PATTERNS = {
    "digits": r"[0-9]+",
    "postal_de": r"[0-9]{5}",
    "zip_us": r"[0-9]{5}(?:-[0-9]{4})?",
    "postal_ca": r"[ABCEGHJ-NPRSTVXY][0-9][ABCEGHJ-NPRSTV-Z] [0-9][ABCEGHJ-NPRSTV-Z][0-9]",
    "country2": r"[A-Z]{2}",
    "country3": r"[A-Z]{3}",
    "currency": r"[A-Z]{3}",
    "airport": r"[A-Z]{3}",
    "sku": r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}",
    "slug": r"[a-z0-9]+(?:-[a-z0-9]+)*",
    "uuid": r"[0-9a-fA-F]{8}(?:-[0-9a-fA-F]{4}){3}-[0-9a-fA-F]{12}",
    "hex_color": r"#[0-9a-fA-F]{6}",
    "month": r"[0-9]{4}-(?:0[1-9]|1[0-2])",
    "quarter": r"[0-9]{4}-Q[1-4]",
    "time_hm": r"(?:[01][0-9]|2[0-3]):[0-5][0-9]",
    "time_hms": r"(?:[01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9]",
    "ean13": r"[0-9]{13}",
    "upc_a": r"[0-9]{12}",
    "gtin14": r"[0-9]{14}",
    "container": r"[A-Z]{3}[UJZ][0-9]{7}",
    "vin": r"[A-HJ-NPR-Z0-9]{17}",
    "language": r"[a-z]{2}(?:-[A-Z]{2})?",
    "mac": r"(?:[0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}",
    "revision": r"[0-9]+(?:[.][0-9]+){2}",
    "extension": r"[a-z0-9]{1,16}",
    "ticket": r"[A-Z][A-Z0-9]{0,15}-[1-9][0-9]*",
}


def matches(name, value):
    return re.fullmatch(PATTERNS[name], value, flags=re.ASCII) is not None
