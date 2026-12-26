"""Render aggregate data only. Callers must never supply source values."""
import json

from .report import table
from .theme import CSS


def as_json(data):
    return json.dumps(data, sort_keys=True, indent=2, allow_nan=False) + "\n"


def highlight(data):
    if not data["rows"]:
        return "Header only. No data records to summarize."
    worst = max(data["columns"], key=lambda item: item["blank"])
    if not worst["blank"]:
        return "No blank cells."
    return f"Most blanks: column {worst['column']} ({worst['blank']} of {data['rows']})."


def summary(data):
    lines = [f"PROFILE | {data['rows']} records | {len(data['columns'])} columns"]
    lines.append(highlight(data))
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


def report(data):
    columns = data["columns"]
    content = table("Coverage", ["Column", "Type hint", "Filled", "Blank", "Filled %"],
                    ((c["column"], c["type"] or "unknown", c["filled"], c["blank"],
                      c["filled_percent"] if data["rows"] else "n/a") for c in columns))
    content += table("Lengths and indicators",
                     ["Column", "Shortest", "Longest", "Padding", "Formula", "NUL", "Multiline"],
                     ((c["column"], c["shortest"] or "n/a", c["longest"] or "n/a",
                       c["padding"], c["formula"], c["nul"], c["multiline"]) for c in columns))
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Rowguard | Column profile</title><style>{CSS}</style></head>
<body><main><header><strong>Rowguard / CSV</strong>Profile</header>
<h1>Column profile</h1>
<p>{data['rows']:,} records · {len(columns)} columns · Run check for a validation decision.</p>
<p>{highlight(data)}</p>
{content}
<footer>Offline report · Column names and source values excluded</footer>
</main></body></html>
"""
