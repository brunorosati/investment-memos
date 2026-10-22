# Investment Memos

Investment research written to a fixed 12-section standard, with every claim tagged and every number reproducible from the premises stated in the memo.

## The Problem

Most public investment write-ups fail one of two tests. Either the numbers cannot be reproduced, because the model lives in a spreadsheet nobody sees and the memo only reports the output, or the claims cannot be traced, because sourced facts and the author's guesses are written in the same voice. Both failures look identical to a reader who cannot check the work, which is the point at which the memo stops being research.

I write these to be checkable. A reader with the memo, a calculator, and thirty minutes should be able to rebuild every multiple and every valuation output, or find where I got it wrong.

## What's Here

| Date | Memo | Type | Verdict |
|---|---|---|---|
| 2026-09-08 | [Sierra vs. Decagon](memos/2026-09-sierra-decagon/README.md) | Comparative, private | Do not invest, both, at current marks |
| 2026-09-01 | [Planet Labs (NYSE: PL)](memos/2026-09-planet-labs/README.md) | Single public, with DCF | Do not invest at roughly $22 |
| 2026-06-13 | [Brex, Inc.](memos/2026-06-brex/README.md) | Private, post-exit retrospective | Do not invest at $12.3B peak; $5.15B Capital One exit validates the skeptical read |

Each folder holds the memo, a source list with confidence tiers and a register of what I could not find, and the charts as committed PNGs.

## Method

Every claim carries one of four tags: `[FACT]` for something I sourced and can point to, `[INFERENCE]` for something I derived with the logic shown, `[ASSUMPTION]` for my own estimate, and `[DATA UNAVAILABLE]` for something I looked for and did not find.

Sources are tiered HIGH, MEDIUM or LOW. A LOW source, meaning vendor-authored content or a modeled estimate with undisclosed methodology, never carries a number in the verdict or the valuation section on its own. Each source file names the one source the argument depends on most, so a reader knows what to attack first.

Private marks get compared to revenue at the date the mark was set, not to today's revenue, and every mark gets tested against an external clearing price: an actual acquisition, a public comp set, or a secondary. A private valuation validated only by other private valuations is circular.

The default stance is that a company is not investable until the data says otherwise. All three memos here reach a negative verdict, which reflects two public names priced for perfection in 2026 and one 2022-vintage private mark that returned 42 percent of peak at exit, rather than a house view that everything is overvalued.

## What I'd Build Next

1. A screening layer: pull filings and transcripts on a watchlist and flag the four or five metrics that would trip a re-entry condition in an existing memo, so the memos update on evidence instead of on my attention
2. Backtesting: track each verdict against subsequent price and revenue, published in the repo, including the calls that were wrong
3. One memo with a positive verdict, since a research file containing only rejections tests nothing about my ability to underwrite conviction
4. Segment-level models for the public names, replacing the sum-of-parts estimate in the Planet memo with something less dependent on an undisclosed revenue mix

## Caveats

- These are analytical exercises and not investment advice. I hold no position in any company covered.
- Each memo is frozen at its publication date. Where material news broke after I finished, I append a dated post-scriptum rather than editing the body, so the original call stays visible. The Planet memo carries one for the Q2 FY2027 print.
- Private-company revenue figures come from third-party estimators, mostly Sacra, and no private company here confirms them. Where an estimate carries the argument, the source file says so.
- I verified the load-bearing claims against live sources on the date in each verification log. Long-tail claims are carried at the tier of their original source and listed as not re-verified.

Bruno Rosati
