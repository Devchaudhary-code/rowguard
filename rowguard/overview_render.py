"""Render aggregate data only. Callers must never supply source values."""
import json


def as_json(data):
    return json.dumps(data, sort_keys=True, indent=2, allow_nan=False) + "\n"
