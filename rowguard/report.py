from html import escape

from .advice import ADVICE
from .theme import CSS


def table(title, headings, rows):
    head = "".join(f'<th scope="col">{escape(h)}</th>' for h in headings)
    body = "".join("<tr>" + "".join(f"<td>{escape(str(v))}</td>" for v in row)
                   + "</tr>" for row in rows)
    return (f"<h2>{escape(title)}</h2><div><table><thead><tr>{head}</tr></thead>"
            f"<tbody>{body}</tbody></table></div>")
