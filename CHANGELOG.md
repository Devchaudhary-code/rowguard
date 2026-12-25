# Changes

## 1.1.0

- Lint JSON contracts independently with `python -m rowguard lint PATH`.
- Check text against 26 named formats, preserve leading zeroes, enforce minimum
  lengths, limit fractional digits and restrict calendar windows.
- Compare pairs of numeric fields or dates with `less_equal`.
- Adapt 40 synthetic examples and run the paired acceptance tests.

Contracts remain at version 1. All additional properties are opt-in. Upgrade
validators before deploying a contract containing new properties. Older
versions reject unknown keys. Consumers of reports should handle the new
codes format, too_short, scale, early, late and comparison.

## 1.0.0

Initial offline validator, contract inference, positional reports, duplicate
detection and control totals.
