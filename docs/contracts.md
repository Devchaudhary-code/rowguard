# Version 1 contracts

Use UTF-8 JSON with distinct keys, at most 256 KiB. See [orders](../examples/orders.json)
and [settlement](../examples/settlement.json). Unknown keys are errors.

| Table property | Meaning |
| --- | --- |
| version | Integer 1, required |
| columns | Required mapping of 1–256 exact header names to rule objects |
| ordered | Boolean, default false. Enforce JSON insertion order when true |
| min_rows / max_rows | Inclusive integers, defaults 1 and 1000000 |
| less_equal | Up to 32 ordered pairs such as `[["start","end"]]`. The first value must be at most the second. Use two dates or two numeric fields. Blank, absent or invalid operands skip the comparison. Findings identify the right field. |
| key | 1–16 distinct column names forming a nonblank unique tuple |

Every declared column must exist. Extra columns fail. Names are case-sensitive,
printable, 1–256 characters with no surrounding whitespace. A row is a logical
CSV record, including blank physical records outside quoted fields.

| Column property | Meaning |
| --- | --- |
| type | text (default), integer, decimal, boolean, date or email |
| format | Optional [named format](formats.md) for text values only |
| required | Boolean, default false. Reject empty and whitespace-only values |
| unique | Boolean, default false. Compare nonblank strings exactly |
| min / max | Inclusive numeric bounds as strings |
| total | Exact column sum as a decimal string, for numeric columns only |
| choices | 1–500 distinct nonblank strings without outer whitespace |
| min_length | Minimum code points in a nonblank field, 1 to max_length |
| scale | Decimal fields only. Maximum digits after the point, 0 to 126, including trailing zeros |
| earliest / latest | Inclusive YYYY-MM-DD bounds on date fields |
| max_length | 1–131072 Unicode code points |

Blank cells skip type, range, category, length and unique checks. Whitespace
padding, embedded NUL and formula indicators are checked separately. No trimming
or case folding for identity. For example, 02 and 2 are distinct keys.

Numbers use ASCII digits, optional sign and optional decimal point with digits
on both sides, up to 128 characters. Integers exclude the point. No exponent or
group separators. Totals skip blanks and unparseable amounts. A malformed
amount still fails type validation. Use one unit and currency per control sum.
Booleans are true or false ignoring case. Dates use YYYY-MM-DD. Email is a
syntax hint requiring a dotted domain, with no deliverability check.

Inference examines all records. It prefers integer, decimal, date, boolean,
email, then text. Leading-zero codes stay text. All-blank columns become optional
text. Always review required flags and add business keys, amounts and categories.

Formula-like headers are invalid. Each choice must satisfy the column type,
range, length and cell safety checks. Duplicate keys are checked even on
wrong-width records when every key position exists.
