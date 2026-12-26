# Rowguard

**Check CSV exports before they reach your database.** Run locally with Python
3.11+ and no runtime dependencies. Get a clear exit code for a pipeline or a
standalone HTML report for the person who owns the export.

Suppose a supplier sends a daily order file. One order may span several lines,
but a repeated order and line number could double a shipment. Rowguard can flag
that pair, validate prices and dates, and locate suspicious cells without
printing customer values.

## Try it in a minute

From a clone or extracted repository, run these commands in the project root.
On Windows you can substitute `py -3` for `python`.

```sh
python -m rowguard check examples/orders.csv -c examples/orders.json
python -m rowguard check examples/review.csv -c examples/orders.json -f html -o review.html
```

The first command passes. The second intentionally exits **1**. Open
`review.html` in your browser. Two of three records have six issues, including
an invalid date, a repeated key and a formula indicator. Choose a new output
name on subsequent runs. Rowguard refuses to replace files.

## Inspect a new export

```sh
python -m rowguard profile examples/profile.csv
python -m rowguard profile examples/profile.csv -f html -o profile.html
python -m rowguard profile examples/profile.csv -f json
```

The example has four records. Column 1 preserves the leading zeros in item
codes as text. Columns 2–4 are each 75% filled. Column 4 contains one
multiline note. Reports show column positions and aggregate statistics
without listing source values. Run `check` separately to decide whether to
import. See the [profile reference](docs/profile.md).

## Adapt a starter

Browse [40 starter contracts](examples/starters/README.md) for stock,
shipping, invoices, operations and other exports. For example, prepare
`billing.csv` with these columns and a deliberately early due date.

```csv
invoice,issued,due,gross
I1,2026-03-01,2026-02-01,8.35
```

```sh
python -m rowguard lint examples/starters/invoices.json
python -m rowguard check billing.csv -c examples/starters/invoices.json
```

Expect a comparison finding at record 1, column 3. Correct the due date to
`2026-04-01` and rerun the check. The corrected file should pass. Lint checks
rule structure only. It cannot verify the contents of an export.

## Check your own export

```sh
python -m rowguard check export.csv
python -m rowguard infer export.csv -o private-rules.json
python -m rowguard lint private-rules.json
python -m rowguard check next.csv -c private-rules.json -f json --limit 0
```

**Require a header before inference.** Rowguard copies the first record into
the draft as column names. A headerless export can expose private values.
Provide at least one data record after the header, review inferred rules and
keep sensitive rules outside version control. Without a contract the checks
cover structure, padding, NUL characters and possible formulas. Supply rules
for required values, types, categories, uniqueness, keys and control totals.

For a semicolon-delimited EUR settlement, the sample includes a refund and
checks the net amount against 27.45 using exact decimal arithmetic.

```sh
python -m rowguard check examples/settlement.csv -d semicolon -c examples/settlement.json
```

Use `-` as the input for stdin. Delimiters are comma (default), semicolon, tab
and pipe. **Match the delimiter to the source** for both commands. There is no
auto-detection. The wrong delimiter can turn an entire row into one valid
field, hiding issues in later columns. For automation, always supply a reviewed
contract specifying the expected columns. Specify each option once and spell
out long options fully.

Files must be UTF-8. Output formats are text, json and html.
The first 50 findings are shown by default. Change the limit to 0–1000.
All findings still count.

| Exit | Decision |
| --- | --- |
| 0 | All configured checks passed, or inference or contract lint completed |
| 1 | Review findings before import |
| 2 | Usage, parsing, resource or file error. Discard output |

Only import after a successful **check** on the exact bytes being imported.
Record numbers start at 1 after the header. Quoted newlines stay inside one
record. Zero means header/table or no specific column. Aggregate findings
can fail a batch even when the affected record count is zero.

Missing header samples include a one-based `contract_column` in the order
fields appear in the contract. Their source column remains zero in JSON.

## Development

```sh
python -m scripts.verify
python -m scripts.benchmark 100000
python -m scripts.build
python dist/rowguard.pyz --help
```

The build produces a portable Python archive and expects a fresh target.
For a console command, install the checkout with `python -m pip install .`
in a virtual environment. Packaging may download build tools.

[Rule reference](docs/contracts.md) · [Design](docs/design.md) ·
[Privacy, security and resource limits](SECURITY.md) · [Release workflow](AGENTS.md)
