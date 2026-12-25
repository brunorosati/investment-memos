# Research Funnel | India equities

Independent, AI-assisted work sample for a Product & Strategy internship. Public issuer filings and publicly described investment principles only. No proprietary access, investment recommendation or claim of analyst adoption.

**[Read the one-page research brief](Research_Brief.pdf)** · [Screening rules](project/engine.py) · [Tests](project/test_funnel.py) · [Download the complete ZIP](Research_Funnel.zip)

## One filing, two margin trends

TCS FY25 operating margin was 24.35%. The FY24 reported comparison is 24.22% (increase of 0.13 percentage points); excluding a legal settlement, FY24 is 24.61% (decrease of 0.27 percentage points). The prototype moves the issuer from pending evidence to failing the trend rule if the adjusted basis is used. [Primary annual table](https://www.tcs.com/who-we-are/newsroom/press-release/tcs-financial-results-q4-fy-2025).

| Pilot scope | Observed |
|---|---:|
| Selected issuers | 9 |
| Source-linked observations | 148 |
| Rule results | 48 |
| Advance / hold / reject / outside scope | 2 / 3 / 3 / 1 |
| Automated tests passed | 76 |

The sample uses FY25 annual statements with FY24 comparatives. Issuer evidence cutoff: 31 December 2025 IST. Public methodology was reviewed in December 2026 and applied retrospectively. Five of eight screened businesses have all four core numerical checks resolved. No current portfolio inference or measured analyst time savings.

## Reproduce

Browse [the project](project/) on GitHub, or download and extract the ZIP. In the ZIP, open `Research_Funnel/results/7ef3a0071254409c/Research_Funnel.html` in a browser. No server or internet needed. The archive also contains the Excel workbook, SQLite database, source register, tests, and documentation.

With Python 3.12, run these commands from `research-funnel/project` in a clone, or from `Research_Funnel` in the extracted ZIP:

```bash
python run.py
python run.py --inspect TCS
python -m unittest -v
python crosscheck.py
```

In a clone, run `python ../replay.py` from the same folder for a clean rebuild. The [CI workflow](../.github/workflows/research-funnel.yml) uses the reference SQLite version (3.53.1) for the binary database comparison.

Reference run: `7ef3a0071254409c`. Independent arithmetic checks and a clean replay matched the fifteen output files. The prototype uses curated public data and deterministic calculations. No LLM benchmarking, auto-ingestion or production system is implied.

Next validation: give two analysts unseen filings and compare end-to-end verified decision quality and review minutes using Excel versus the prototype.
