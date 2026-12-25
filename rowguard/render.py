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
    for issue in result.samples:
        if "contract_column" in issue:
            lines.append("header / contract column {contract_column} / {code}".format(**issue))
        else:
            lines.append("record {record} / column {column} / {code}".format(**issue))
    if data["omitted"]:
        lines.append(f"{data['omitted']} further findings omitted")
    if result.counts:
        lines.append("0 = header/table or no specific column")
    return "\n".join(lines) + "\n"
