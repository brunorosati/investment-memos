# Investment Memos

Investment memos with sources, valuation assumptions and the figures behind each verdict.

## The Problem

Most public investment write-ups fail one of two tests. Either the numbers cannot be reproduced, because the model lives in a spreadsheet nobody sees and the memo only reports the output, or the claims cannot be traced, because sourced facts and the author's guesses are written in the same voice. Both failures look identical to a reader who cannot check the work, which is the point at which the memo stops being research.

I write these to be checkable. A reader with the memo, a calculator, and thirty minutes should be able to rebuild every multiple and every valuation output, or find where I got it wrong.

## What's Here

**[Research Funnel · one-page brief](research-funnel/Research_Brief.pdf)**. A nine-company screen built from public filings. [Browse the code](research-funnel/project/engine.py), [tests](research-funnel/project/test_funnel.py) and [reproduction instructions](research-funnel/).

| Date | Memo | Type | Verdict |
|---|---|---|---|
| 2026-09-08 | [Sierra vs. Decagon](memos/2026-09-sierra-decagon/README.md) | Comparative, private | Do not invest, both, at current marks |
| 2026-09-01 | [Planet Labs (NYSE: PL)](memos/2026-09-planet-labs/README.md) | Single public, with DCF | Do not invest at roughly $22 |
| 2026-06-13 | [Brex, Inc.](memos/2026-06-brex/README.md) | Private, post-exit retrospective | Do not invest at $12.3B peak; Capital One recorded $4.521B of consideration at closing |

Each folder holds the memo, a source list with confidence tiers and a register of what I could not find, and the charts as committed PNGs.

## Method

Every claim carries one of four tags: `[FACT]` for something I sourced and can point to, `[INFERENCE]` for something I derived with the logic shown, `[ASSUMPTION]` for my own estimate, and `[DATA UNAVAILABLE]` for something I looked for and did not find.

Sources are tiered HIGH, MEDIUM or LOW. A LOW source, meaning vendor-authored content or a modeled estimate with undisclosed methodology, never carries a number in the verdict or the valuation section on its own. Each source file names the one source the argument depends on most, so a reader knows what to attack first.

Private marks get compared to revenue at the date the mark was set, not to today's revenue, and every mark gets tested against an external clearing price: an actual acquisition, a public comp set, or a secondary. A private valuation validated only by other private valuations is circular.

All three memos reach a negative verdict at the prices examined. Brex is a retrospective. Its closing consideration was 36.8% of the $12.3B peak valuation.

## What I'd Build Next

1. A screening layer: pull filings and transcripts on a watchlist and flag the four or five metrics that would trip a re-entry condition in an existing memo, so the memos update on evidence instead of on my attention
2. Backtesting: track each verdict against subsequent price and revenue, published in the repo, including the calls that were wrong
3. One memo with a positive verdict, since a research file containing only rejections tests nothing about my ability to underwrite conviction
4. Segment-level models for the public names, replacing the sum-of-parts estimate in the Planet memo with something less dependent on an undisclosed revenue mix

## Caveats

- These are analytical exercises and not investment advice. I hold no position in any company covered.
- Each memo shows its original date. Later events appear in dated postscripts, including the Planet Q2 FY2027 print. Dated corrections in Brex and Decagon identify changes to the underlying figures. The [chart script](scripts/valuation_figures.py) rebuilds the four affected figures.
- Private-company revenue figures come from third-party estimators, mostly Sacra, and no private company here confirms them. Where an estimate carries the argument, the source file says so.
- I verified the load-bearing claims against live sources on the date in each verification log. Long-tail claims are carried at the tier of their original source and listed as not re-verified.

Bruno Rosati
