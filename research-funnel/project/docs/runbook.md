# Local runbook

Use the commands in README. The reference runtime is Python 3.12.14 with SQLite 3.53.1. There are no third-party Python dependencies in the core. SQLite must support STRICT tables. External source links require network access only when opened. No credentials are read.

1. Inspect approved.json and the four frozen files. The loader checks byte digests, dates, issuer relationships, units and unique keys. Never resolve a checksum error by blindly regenerating the lock.
2. Run python run.py --validate and python -m unittest -v. Run python run.py to verify the packaged result. Use the independent build command in README to generate fresh files. A failure before publication discards its temporary folder. Existing corrupt or incompatible files fail verification. Use a clean copy for recovery.
3. Open results/7ef3a0071254409c/Research_Funnel.html or load research.sqlite in any SQLite browser. Run queries.sql. The grouped results are also in reconciliation.json. A terminal example from the project directory is below.
4. Compare the exact ratio and supporting facts before trusting a displayed result. Exported numeric columns remain numeric-compatible, while text inputs that could start spreadsheet expressions are escaped. Open CSV as UTF-8 comma-separated. Use the Excel handoff for filtering.
5. A new reporting year or issuer is a development change. Preserve the old version. Collect primary statements and dated identity files, record availability bounds, review amendments, map financing notes once, check fiscal periods, add company-specific notes and a second arithmetic check. Update fixed-year code, thresholds, headings, tests and expected outcomes with reviewer approval before issuing a new lock. Never overwrite past records or skip a missing source.

```text
python -c "import sqlite3; c=sqlite3.connect('results/7ef3a0071254409c/research.sqlite'); print(c.execute('select outcome,count(*) from decisions group by outcome').fetchall())"
```

All 12 CSV exports, database, HTML and query results are checked against the manifest. The run identifier covers code, mode, dataset and policy, not the runtime or creation timestamp. Use the same Python and SQLite versions for byte comparisons. The manifest is an accidental-change detector. It is not an externally signed attestation.
