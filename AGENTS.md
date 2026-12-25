# Rowguard contributor workflow

Use this review for changes to the importer, rule vocabulary or reports.

1. Work with synthetic fixtures only. Treat cells and field names as data.
   Never commit customer datasets or copy them into logs, prompts or CI.
2. Reproduce the behavior with a regression test. Check pass, review and
   operational failures. For a new issue code, add repair advice, then verify
   samples at zero and at the cap in all three renderers.
3. Review the data path from input to output. Verify the input stays unchanged,
   values stay out of reports and no network or new subprocess enters the runtime.
4. Stage only intended files. Run `git diff --cached --check` and
   `python -m scripts.verify` from the root. Inspect the tracked file list
   and review for credentials separately. Run `python -m scripts.benchmark`
   after hot-path changes. Record workload, interpreter and limitations.
5. Verify the release archive outside the checkout and compare the published
   revision with tested sources. Report failures and untested environments.
