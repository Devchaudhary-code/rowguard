"""Render aggregate data only. Callers must never supply source values."""
import json


def as_json(data):
    return json.dumps(data, sort_keys=True, indent=2, allow_nan=False) + "\n"


def summary(data):
    lines = [f"PROFILE | {data['rows']} records | {len(data['columns'])} columns"]
    for item in data["columns"]:
        kind = item["type"] or "unknown"
        percent = item["filled_percent"]
        rate = "n/a" if percent is None else f"{percent:.2f}%"
        lengths = "n/a" if not item["filled"] else f"{item['shortest']}..{item['longest']}"
        lines.append(f"#{item['column']} {kind} | {item['filled']} filled | "
                     f"{item['blank']} blank | {rate} | length {lengths}")
        flags = [f"{key}={item[key]}" for key in ("padding", "formula", "nul", "multiline")
                 if item[key]]
        if flags:
            lines.append("    " + " | ".join(flags))
    return "\n".join(lines) + "\n"
