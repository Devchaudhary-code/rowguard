# Security and privacy

Treat exports as untrusted. Run in a private directory with an up-to-date Python
and low privileges. Trust the checkout, contract, local paths and operating
system. A user who can replace files during validation can change the outcome.
Use an immutable snapshot for validation and subsequent import.

- The runtime uses the standard library, no telemetry, subprocesses or server.
  An AST test guards the import list. It is not a sandbox.
- Reports contain issue categories, counts and positions. These can reveal
  business activity. Inference treats the first record as a header and writes it
  into the contract. Check for a header before inference to avoid disclosing a
  data row. Shell history and process listings can include paths.
- Use the exact source delimiter and verify the expected column names. A
  delimiter mismatch can hide fields from individual checks.
- HTML has no scripts or remote dependencies. Formula detection is heuristic.
  Never assume a passing file is safe to open in a spreadsheet. See
  [OWASP CSV Injection](https://owasp.org/www-community/attacks/CSV_Injection).
- Output uses exclusive creation, mode 0600 on POSIX. Windows inherits directory
  permissions. Redirecting with the shell bypasses these protections. A disk
  failure may leave partial output. Discard output on operational failure.
- Data can remain in RAM, swap and backups. No secure deletion or encryption.

## Resource envelope

UTF-8, optional BOM. 128 Mi decoded characters, 262144 characters per physical
line, 1 Mi characters per logical record, two million physical lines, one
million data records and 256 columns. Python's CSV parser also enforces its
field limit and strict quote handling within its dialect. It accepts some
noncanonical syntax, including quotes inside unquoted fields.

Unique keys use a 64 MiB accounting estimate shared across columns and tuples.
This is not a hard process-memory ceiling. Enforce time and memory limits in a
worker for hostile workloads. Contract authors control computational cost.

Report concerns privately to the repository owner with a minimal synthetic
reproduction. Keep production exports, reports, secrets and paths out of issues.

## Sharing profiles

The profile command excludes raw headers and cell values. Counts, inferred
types, field lengths and indicator frequencies can still identify rare records
or expose operational details in small groups. Treat reports as private and
review them before sharing. Profiles do not apply a contract or certify an
export for spreadsheet use.
