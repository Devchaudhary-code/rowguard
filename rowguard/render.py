import json

from .advice import ADVICE


def as_json(result):
    return json.dumps(result.export(), indent=2, sort_keys=True) + "\n"


def summary(result):
    data = result.export()
    lines = [f"{data['status'].upper()} | {result.rows} records | "
             f"{result.bad_rows} affected | {result.columns} columns"]
    for code, count in data["counts"].items():
        lines.append(f"{code}: {count}  {ADVICE[code]}")
    return "\n".join(lines) + "\n"
