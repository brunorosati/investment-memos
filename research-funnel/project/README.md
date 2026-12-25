# Research Funnel

**Which companies warrant another hour of research?** Open [the interactive screen](results/7ef3a0071254409c/Research_Funnel.html) in a browser after extracting this folder. Start with TCS and then open Policy sensitivity. The same FY25 income statement shows an improving or declining margin depending on the treatment of a prior legal settlement. [Issuer release](https://www.tcs.com/who-we-are/newsroom/press-release/tcs-financial-results-q4-fy-2025).

Independent work sample; based solely on public information; not an investment recommendation or reconstruction of proprietary internal systems.

[One-page brief](handoff/Research_Brief.pdf) · [Review workbook](handoff/Research_Review.xlsx) · [Screen capture](handoff/Screen.png) · [TCS file](handoff/TCS.png)

### What the run shows

Nine deliberately selected Indian equities, eight industrial or service screens, one bank routed out. FY25 annual data and FY24 comparatives with a 31 December 2025 IST evidence cutoff. Public principles consulted on 23 December 2026 and applied retrospectively. No claims about the fund’s historical rules, holdings or trading availability. The sample includes four IT businesses. It cannot measure industry prevalence or investment performance.

| Review group | Issuers | Action |
|---|---|---|
| Advance | Wipro, HCLTech | Open diligence questions. Both depend on the trend definition. |
| Hold for evidence | Infosys, TCS, Bajaj Auto | Resolve ownership timing, debt scope and cash-flow interpretation. |
| Reject under this policy | Asian Paints, Tata Steel, Maruti Suzuki | Preserve reasons even when other inputs are incomplete. |
| Separate framework | HDFC Bank | Standard industrial leverage is inapplicable. |

Eight issuers × six checks = 48 rule results. Five resolve all four primary numeric checks. Of 148 observations, 143 are reported, four are derived and one is quarantined. The 15 unresolved rule inputs include the quarantined record. These counts describe data coverage. No management meetings, AI quality study or measured analyst productivity gain.

### Run locally

Use CPython 3.12 with SQLite. No install, key, account, server or internet required for replay. The report is self-contained. Following external citations requires internet. From the extracted directory, run **python run.py**. It verifies an existing complete run or builds a new one. To independently recompute into an empty folder, run the last command below. Use a new folder name for another fresh replay.

```text
python run.py --validate
python run.py --inspect TCS
python -m unittest -v
python crosscheck.py
python -c "import run,pathlib; print(run.build(pathlib.Path('scratch/replay')))"
```

The packaged results directory contains the SQLite database, 12 table exports, a query reconciliation, HTML and a manifest. The separate workbook and one-page brief are curated views of this run. The offline Python build regenerates the underlying CSV, SQL and HTML outputs. It does not require an Excel or PDF library.

- [Product brief](docs/product_brief.md) and [90-second demo](docs/demo.md)
- [Methodology research](docs/company_research.md) and [source register](data/source_register.csv)
- [Policy and sensitivity](docs/policy_explanation.md), [data dictionary](docs/data_dictionary.md) and [runbook](docs/runbook.md)
- [Validation and benchmark protocol](docs/evaluation.md) and [SQL examples](queries.sql)

### Technical review

The analysis uses manually curated public extracts, exact arithmetic, an evidence table and explicit missing-data states. Narrative notes are authored for the locked panel. The system has no automated PDF ingestion, issuer discovery, provider integration, orders, private data or external write operations. Opening a file is a request for human research. No qualitative assessment is marked complete.

Prepared for Bruno Fajardo Rosati with AI-assisted implementation and review. Third-party source material remains with its respective owners. No redistribution rights to underlying filings are granted.
