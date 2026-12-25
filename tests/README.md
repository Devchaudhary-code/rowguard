# Conformance tests

Run `python -m unittest discover` at the repository root. To work on one area,
run `python -m unittest -v tests.test_scenarios` or `tests.test_rejections`.

Each line of scenarios/*.jsonl is a full synthetic case. Give it a unique
name, a CSV string with escaped newlines and optionally a delimiter and
contract. Version 1 is the default. Use issues for the full expected count map,
affected for the number of bad rows and rows for a record count assertion.
Without expectations a case must pass with no findings. Set invalid to true
only for operational failures.

Each line of rejected.jsonl describes an invalid contract. Provide raw JSON
text, an override of the table properties, or a rule for a single column x.
Always use a new name. Repeated names fail discovery.

Starter examples use one .json contract and one .case file. Keep both synthetic.
Do not add production data, private identifiers or generated reports.
