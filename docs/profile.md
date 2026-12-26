# Column profile reference

Use `python -m rowguard profile INPUT -f json` for aggregate statistics.
Use `-` for stdin, `-d` for a delimiter and `-o` for a new file.
Delimiters are explicit. A wrong delimiter can turn a table into one column.

A successful command returns 0 even if indicators are present. A malformed
input, invalid header, mismatched width or output failure returns 2.
Use **check** for a pass or review decision. The profiler requires a header
but can describe a header-only table.

## Version 1 JSON

The root contains version, rows (logical records after the header) and
columns (in input order). Each column has these keys.

| Key | Meaning |
| --- | --- |
| column | One-based position in the input |
| type | Inferred type of nonblank values, or null if none |
| filled / blank | Counts. Empty or whitespace-only cells are blank |
| filled_percent | 100 × filled / rows, rounded to two decimal places. Null without data rows |
| shortest / longest | Minimum and maximum Unicode code point lengths of untrimmed nonblank cells, or null |
| padding | Cells with outer whitespace, including whitespace-only cells |
| formula | Cells flagged by Rowguard's spreadsheet heuristic |
| nul | Cells containing a NUL character |
| multiline | Cells containing CR or LF, counted once each |

Indicators can overlap. Their sum is not the number of bad rows.
For ties the text and HTML highlight uses the first column with the most blanks.
Type hints use the inference engine, including its leading-zero protection.
There is no sampling. The scanner reads each record once and retains counters
per column. Parser limits and privacy considerations are in [SECURITY.md](../SECURITY.md).
