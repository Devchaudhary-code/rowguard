from html import escape

from .advice import ADVICE
from .theme import CSS


def table(title, headings, rows):
    head = "".join(f'<th scope="col">{escape(h)}</th>' for h in headings)
    body = "".join("<tr>" + "".join(f"<td>{escape(str(v))}</td>" for v in row)
                   + "</tr>" for row in rows)
    return (f"<h2>{escape(title)}</h2><div><table><thead><tr>{head}</tr></thead>"
            f"<tbody>{body}</tbody></table></div>")


def report(result):
    data = result.export()
    status = data["status"]
    title = "Review before import" if result.counts else "All configured checks passed"
    metrics = [("Records", result.rows), ("Columns", result.columns),
               ("Affected records", result.bad_rows), ("Findings", sum(result.counts.values()))]
    cards = "".join(f"<article><small>{k}</small><b>{v:,}</b></article>" for k, v in metrics)
    details = ""
    if result.counts:
        details = table("What to fix", ["Check", "Count", "Next step"],
                        ((k, v, ADVICE[k]) for k, v in data["counts"].items()))
    if result.samples:
        details += table("Finding locations", ["Record", "Column", "Check"],
                         ((s["record"], f"contract column {s['contract_column']}"
                           if "contract_column" in s else s["column"], s["code"])
                          for s in result.samples))
        details += "<p>Record 0 means header or table. Column 0 means table or row.</p>"
    if data["omitted"]:
        details += f"<p>{data['omitted']:,} additional findings omitted.</p>"
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Rowguard | {title}</title><style>{CSS}</style></head>
<body><main><header><strong>Rowguard / CSV</strong>
<span class="{status}">{status.upper()}</span></header>
<h1>{title}</h1><section>{cards}</section>{details}
<footer>Offline report · Source values and headers excluded</footer>
</main></body></html>
"""
