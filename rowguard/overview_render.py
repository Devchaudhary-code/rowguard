"""Render aggregate data only. Callers must never supply source values."""
import json


def as_json(data):
    return json.dumps(data, sort_keys=True, indent=2, allow_nan=False) + "\n"


def summary(data):
    lines = [f"PROFILE | {data['rows']} records | {len(data['columns'])} columns"]
    for item in data["columns"]:
        kind = item["type"] or "unknown"
        lines.append(f"#{item['column']} {kind} | {item['filled']} filled | "
                     f"{item['blank']} blank")
    return "\n".join(lines) + "\n"
