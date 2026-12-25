# Design decisions

A supplier export should fail before it changes a database. Rowguard reads one
UTF-8 table at a time. Validation has three outcomes: accept, review, or
operational failure. Only an explicit accept permits downstream import.

- Column positions are one-based. Never echo headers, paths or values in findings.
- Contracts belong in a trusted directory. They can disclose field names and enums.
- Validate a stable snapshot. A pass cannot guarantee a later file at the same
  path still contains those bytes.
- Keep counters exact while retaining only a bounded sample of findings.
- Prefer deterministic decimal comparisons to platform-dependent floating point.
- Avoid automatic rewriting. A leading zero or a repeated order may be meaningful.
- Keep the runtime independent of network services and third-party packages.
