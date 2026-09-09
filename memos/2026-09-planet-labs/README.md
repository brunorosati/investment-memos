# INVESTMENT MEMO: PLANET LABS PBC (NYSE: PL)

**Analyst:** Bruno Rosati
**Date:** 2026-09-01 (post-scriptum added 2026-09-08)
**Mode:** Single public (mid-cap)
**Sector:** Earth Observation / Geospatial Intelligence
**Stage:** Public
**Verdict:** DO NOT INVEST (at the analysis price of roughly $22)
**Confidence:** MEDIUM
**Central question:** Imagery is commoditizing. Is value migrating to the analytics layer, and can Planet capture it, or does Planet become a cheap pixel supplier?
**Position:** Skepticism-first. Default assumption is not investable until the data overrides.

**Tags:** `[FACT]` sourced and verified, source in sources.md. `[INFERENCE]` derived from sourced data, logic stated. `[ASSUMPTION]` analyst estimate, testable. `[DATA UNAVAILABLE]` searched, not found. A "Divergence vs. sell-side" callout marks points where this memo's method departs from published analyst treatment.

Planet's fiscal year ends January 31. FY2027 is the twelve months ending January 31, 2027, roughly calendar 2026. Fiscal labels are used throughout; calendar equivalents are given where the offset matters.

---

## 1. Investment Thesis

Planet at roughly $22/share is a bet that a satellite operator with 52 to 54% guided gross margins and roughly breakeven EBITDA deserves a roughly $7.7B enterprise value because governments are rearming and AI will monetize its archive. The growth is real, but it comes from building and leasing satellites to sovereigns, a lower-margin aerospace business the market is pricing like data SaaS. The answer to the central question is uncomfortable for the bull case: value did not migrate to analytics (that layer's pure plays died), it migrated to sovereignty, and sovereignty revenue deserves a contractor multiple, not a software one `[INFERENCE]`.

---

## 2. Company Overview

**Founded:** 2010, San Francisco, by three ex-NASA scientists (Will Marshall, Robbie Schingler, Chris Boshuizen) `[FACT]`
**CEO:** Will Marshall (co-founder). President & CFO: Ashley Johnson `[FACT]`
**Listed:** Dec 2021 via SPAC (dMY IV) `[FACT]`
**What they do:** Operates the largest commercial Earth-imaging fleet. Three product families: PlanetScope (roughly 3m resolution daily scan of Earth's landmass via SuperDove cubesats), SkySat/Pelican (high-resolution tasking, 50cm class on Pelican Gen 1 with Nvidia Jetson onboard compute), Tanager (hyperspectral, methane detection). Sells data subscriptions, a cloud platform (Planet Insights Platform), derived analytics, and, since 2025, "satellite services": building and operating dedicated constellations and capacity for sovereign customers `[FACT]`
**Scale (FY2026, ended Jan 31, 2026):** Revenue $307.7M (+26% YoY). Backlog $900.4M (+79%). Cash and short-term investments $640.1M after a $460M convertible raise. 98% of ACV recurring `[FACT]`
**Latest quarter at writing (Q1 FY2027, ended Apr 30, 2026):** Revenue $94.2M (+42%). Backlog $906.1M. Cash $730.8M `[FACT]`
**Market cap:** roughly $7.94B at $22.29 (Aug 31, 2026 close), 356.4M shares. 52-week range $6.26 to $51.76: the stock rose roughly 8x from Sept 2025 to May 2026, then fell roughly 55% `[FACT]`

---

## 3. Product Teardown

**The core product decision.** In 2010 to 2013 Planet chose scan-everything-daily-at-medium-resolution over the incumbent model (few exquisite satellites, high resolution, tasked on demand, the DigitalGlobe/Maxar approach). They rejected resolution-first in favor of cadence-first `[FACT]`. The consequence is the real asset: a continuous, internally consistent, roughly 15-year daily archive of Earth's landmass that nobody else has and that cannot be recreated by launching satellites today. Time-series depth is the moat, not any single image `[INFERENCE]`.

**The Pelican program is a partial reversal of that decision.** Planet is now spending heavily to re-enter the high-resolution tasking market (50cm Gen 1, 30cm-class ambitions, up to 30x daily revisit at full 32-satellite build-out) `[FACT]` because the defense money sits in tasking and dedicated capacity, not in 3m monitoring `[INFERENCE]`.

**Planet Insights Platform.** Built on Sentinel Hub technology from the 2023 Sinergise acquisition. One API for PlanetScope, SkySat, plus public data (Sentinel, Landsat, MODIS), metered by processing units that reset monthly. Analytic Feeds add ML layers (road and building change detection, vessel detection). Planetary Variables sell derived measurements: soil water content, land surface temperature, crop biomass, forest carbon, field boundaries `[FACT]`. Two AI additions in 2026: SuperRes (AI enhancement of 3m PlanetScope to 2m class) and a private-beta app that makes the archive queryable in natural language `[FACT]`.

**Where it breaks in production.** Users hit four things the marketing does not mention. Cloud cover makes "daily" statistical, not guaranteed. Radiometric consistency across Dove generations complicates long time-series models, the exact use case the archive is sold for. The processing-unit metering makes cost forecasting hard for heavy ML users. And SuperRes is synthetic upsampling: fine for visualization, not trusted for measurement or targeting, because the extra detail is hallucinated by a model, which matters in exactly the defense contexts driving revenue `[INFERENCE: derived from product architecture and standard practitioner objections; I have not run production workloads on it]`.

**Real user vs. buyer.** The user is a GIS analyst or data scientist. The buyer, increasingly, is a defense ministry. The sovereign deals reveal what the buyer actually values: the German contract sells "dedicated capacity and direct downlink," meaning imagery lands on the customer's own ground stations `[FACT]`. That is assured access, the opposite of a software layer. Procurement is buying control of pixels, not insight per se `[INFERENCE]`.

**Versus analytics-on-third-party-imagery.** The companies that tried to build the pure analytics layer on top of other people's pixels are gone as independents: Orbital Insight raised $130M+, neared bankruptcy, and was absorbed by Privateer in May 2024; Descartes Labs sold to EarthDaily in Oct 2024; Preligens sold to Safran; UP42 sold `[FACT]`. Planet's analytics (Variables, Feeds, SuperRes) function as defense of the data subscription and as bundle sweeteners in government deals, not as a separately disclosed revenue line `[INFERENCE]`; no analytics revenue split is reported `[DATA UNAVAILABLE]`. Vantor (ex-Maxar Intelligence, $487.5M 2025 revenue, private under Advent) is attempting the same pivot from imagery vendor to platform with Tensorglobe `[FACT]`.

---

## 4. Market Analysis

**TAM.** Planet's own SPAC-era deck claimed a $129B market `[FACT]`. Independent estimates are far smaller for the actual data-and-services market today: Fortune Business Insights sizes global EO at $7.68B in 2026 growing to $14.55B by 2034 (8.3% CAGR) `[FACT]`. Novaspace forecasts roughly 60% of commercial EO revenue over the next decade, about $139B cumulative, will come from defense `[FACT]`. The 10x-plus gap between the company narrative and third-party market sizing is typical of SPAC-vintage claims and should be discounted accordingly `[INFERENCE]`.

**SAM.** Defense and intelligence plus civil government geospatial data and services, the segments Planet actually wins in. Using Novaspace's defense share against the independent TAM: roughly $4 to 6B per year today, growing high single digits organically plus a step function from European rearmament `[INFERENCE]`.

**SOM.** Planet's FY2027 guidance of $425 to 441M implies roughly 7 to 9% of that SAM `[INFERENCE]`.

**Dynamics.** Three forces define the decade. First, supply of raw pixels keeps expanding (free Sentinel-2 at 10m, cheap tasking from Satellogic and Chinese constellations), which commoditizes generic imagery `[FACT]`. Second, European sovereignty spending post-Ukraine created a new buyer type that pays for control, not pictures: Germany (€240M), Sweden, NATO, and Japan via JSAT all signed with Planet in 12 months, over half a billion dollars of satellite-services contracts `[FACT]`. Third, foundation models (Google's Earth AI work, Anthropic's Claude partnership with Planet itself) are collapsing the cost of interpreting any image, which erodes the value of proprietary interpretation and pushes differentiation back to proprietary coverage and archive `[INFERENCE]`.

---

## 5. Fundamentals

**Revenue:** FY2026 $307.7M (+26%); Q1 FY2027 $94.2M (+42%); FY2027 guide $425 to 441M (roughly 41% at midpoint) `[FACT]`. Quarterly growth through FY2026: +10%, +20%, +33%, +41%: a clean acceleration arc, driven primarily by defense & intelligence (D&I revenue +50%+ YoY in FY2026) and by revenue recognition starting on the German contract in Jan 2026 `[FACT]`.

**Gross margin:** Non-GAAP GM was 59% in FY2026, 56% in Q1 FY2027, guided at writing to 52 to 54% for FY2027. Declining, explicitly because of satellite-services mix and depreciation from new launches `[FACT]`.

**Profitability:** FY2026 was the first full year of positive adjusted EBITDA ($15.5M) and free cash flow. Q1 FY2027 adjusted EBITDA was -$1.0M; FY2027 guide at writing was $0 to 10M on $80 to 95M capex `[FACT]`. GAAP net loss remains large ($246.9M FY2026; $138.9M Q1 FY2027) but is dominated by non-cash warrant revaluations ($161.4M and $106.5M respectively) that grow when the stock rises `[FACT]`.

**Cash conversion nuance:** Operating cash flow ($114M in the first three quarters of FY2026, $15.4M in Q1 FY2027) runs far above adjusted EBITDA because sovereign contracts pay on milestones, front-loading cash as deferred revenue `[FACT]`. Strong for the balance sheet, but it means reported cash generation partly reflects prepayments on work not yet delivered `[INFERENCE]`.

**Revenue model:** Data subscriptions and platform usage (98 to 99% of ACV recurring) plus percentage-of-completion revenue on satellite builds (JSAT: $230M recognized over roughly 7 years for 10 Pelicans launching from 2027) `[FACT]`.

**Unit economics:** CAC/LTV `[DATA UNAVAILABLE]` and not the right frame; the binding economics are fleet capex against contracted capacity utilization, which is not publicly decomposable `[DATA UNAVAILABLE]`.

---

## 5b. Valuation Model

**Method:** 10-year explicit FCF (FY2027 to FY2036), Gordon terminal value, enterprise DCF, equity = EV + net cash. Net cash $271M ($730.8M cash minus $460M convertible principal; components `[FACT]`). Fully diluted shares 380M `[ASSUMPTION: 356.4M basic plus converts, warrants, SBC]`. All figures $M. Anchor: FY2027 guidance range. Everything below the anchor row is `[ASSUMPTION]`.

**Premises:**

| Premise | Conservative | Base | Optimistic |
|---|---|---|---|
| FY27 revenue (guide) | 425 | 433 | 441 |
| Rev growth FY28 to FY31 | 15% / 10% / 8% / 6% | 25% / 20% / 16% / 13% | 30% / 27% / 24% / 20% |
| Rev growth FY32 to FY36 | 5% / 4% / 3% / 3% / 3% | 11% / 9% / 8% / 7% / 6% | 17% / 14% / 12% / 10% / 9% |
| FCF margin FY27 | -2% | 0% | 2% |
| FCF margin path (yr2 to yr10) | 0, 2, 3, 4, 5, 6, 7, 8, 8% | 3, 6, 9, 11, 13, 15, 16, 17, 18% | 6, 10, 14, 17, 20, 22, 24, 25, 25% |
| WACC | 11.0% | 10.0% | 9.5% |
| Terminal growth | 2.5% | 3.0% | 3.5% |
| Net cash | 271 | 271 | 271 |
| Diluted shares (M) | 380 | 380 | 380 |

**Outputs:**

| Output | Conservative | Base | Optimistic |
|---|---|---|---|
| FY31 revenue | 615 | 851 | 1,083 |
| FY36 revenue | 734 | 1,262 | 1,941 |
| PV explicit FCF | 127 | 552 | 1,193 |
| PV terminal value | 250 | 1,288 | 3,377 |
| Enterprise value | 377 | 1,841 | 4,570 |
| Equity value | 648 | 2,112 | 4,841 |
| Implied $/share | 1.70 | 5.56 | 12.74 |
| vs. price $22.29 | -92% | -75% | -43% |

All outputs `[INFERENCE]` from the stated premises. Terminal value is 66 to 74% of EV in every scenario, so the model is sensitive to WACC and margin endpoints; at 8.5% WACC and 30% terminal FCF margin the optimistic case reaches roughly $19, still below spot `[INFERENCE]`.

**Reconciliation: which valuation anchors this memo.** This memo produces two values: the DCF above ($1.70 to $12.74 per share) and the Section 6 sum-of-parts (data at roughly 10x, services at roughly 3x, supporting an EV nearer $3 to 4B, which with $271M net cash over 380M diluted shares implies **$8.60 to $11.24 per share** `[INFERENCE]`). They are answering different questions and must not be blended silently. The sum-of-parts is the **anchor**, because Planet is two businesses with different economics and the market's error is pricing the blend at the better business's multiple; a comps-based method captures that directly. The DCF is the **falsification test**: it shows that even a decade of 20%+ average growth ending at 25% FCF margins, which no satellite operator has ever sustained, lands 43% below the analysis price, so no cash-flow story reaches $22 either. The two methods disagree on the fair value ($8.60 to 11.24 anchor vs. $5.56 base DCF) because the sum-of-parts embeds the market's willingness to pay comps multiples for growth optionality that a conservative FCF path does not credit; the verdict only requires that both sit far below spot, which they do. Re-entry pricing in Section 11 is set off the anchor.

Read honestly: the market is not pricing cash flows. It is pricing a strategic scarcity premium (sovereignty franchise), Suncatcher optionality, and residual space-sector momentum from the SpaceX IPO cycle `[INFERENCE]`. **Divergence vs. sell-side:** consensus targets ($24 to 35 average, Needham at $53) are multiple-anchored, not DCF-anchored; no published bull case I found closes the gap with cash flow assumptions.

---

## 6. Traction vs. Valuation

**Current valuation:** roughly $7.94B market cap, roughly $7.7B EV `[FACT]`.
**Multiples:** roughly 23x TTM revenue ($335.6M); roughly 17.7x FY2027E revenue at midpoint `[INFERENCE from FACT inputs]`.

**Comps:**

| Comp | Figure |
|---|---|
| BlackSky | roughly 11 to 12x TTM revenue ($107M TTM, roughly $1.2 to 1.3B cap), similar defense mix `[FACT]` |
| Satellogic | $106.6M 2025 revenue, collapsing to $20.8M then $15.9M in the first two quarters of 2026: sovereign-driven EO revenue is lumpy `[FACT]` |
| ICEYE | >€250M 2025 revenue (company-reported, unaudited), roughly $12B valuation per Tracxn: Planet is not even the most aggressively priced name in the category `[INFERENCE]` |

**Is the price justified?** Planet earns a premium to BlackSky: bigger, growing faster, better balance sheet, unique archive. A 50%+ premium is defensible. The current roughly 60% premium on forward revenue with declining gross margins is not, unless satellite services is valued as recurring software, which it is not: it is contracted aerospace delivery `[INFERENCE]`. **Divergence vs. sell-side:** sell-side treats the $906M backlog as SaaS-quality ARR evidence. Roughly 40% of backlog converts in 12 months and a large share is build-and-capacity contracts that should carry a 1 to 3x contractor multiple, not 10x+. Blending the two businesses honestly (data at roughly 10x, services at roughly 3x) supports an EV nearer $3 to 4B than $7.7B `[INFERENCE]`. That blend is the anchor valuation reconciled in Section 5b.

**Back-calculated expectations:** To hold today's EV in 18 to 24 months at a still-generous 10x NTM revenue, Planet needs roughly $767M NTM revenue by mid to late calendar 2028; at 8x, roughly $959M `[INFERENCE]`. The base case in Section 5b reaches roughly $753M in FY2030 (ending Jan 2030) and roughly $851M in FY2031, so the $767M threshold arrives roughly two years late, and only the optimistic path reaches it on time. The price already spends the next two years of good news `[INFERENCE]`.

---

## 7. Moat Analysis

| Moat Type | Score | Evidence |
|---|---|---|
| Network effects | None | Data business; more customers do not improve the product `[INFERENCE]` |
| Switching costs | Moderate | API integrations, PU workflows, archive-dependent models; but multi-sourcing is standard in government procurement `[INFERENCE]` |
| Proprietary tech / IP | Moderate | Agile aerospace, 600+ satellites built, onboard edge compute; hardware lead is replicable in 3 to 5 years `[INFERENCE]` |
| Brand / trust | Moderate-Strong | Allied-government trust is the real brand: Germany, Sweden, NATO, NRO, JSAT signed within 12 months `[FACT]` |
| Regulatory advantage | Moderate | US licensing, cleared federal subsidiary (Planet Federal); cuts both ways, excludes some foreign markets `[INFERENCE]` |
| Data advantage | Strong | roughly 15-year daily global archive; physically impossible to recreate; the only durable asset in the stack `[INFERENCE]` |
| Economies of scale | Moderate | Fleet cost amortized over more customers; but capex recurs forever, satellites age out `[INFERENCE]` |

**Strongest moat:** the archive. It is the one asset that gets more valuable as AI improves, because temporal depth is what foundation models for Earth lack. **Weakest flank:** the interpretation layer. Planet rents its intelligence (Anthropic's Claude, Google partnerships) rather than owning it, so any rival with pixels can rent the same intelligence `[INFERENCE]`.

---

## 8. Risk Matrix

| # | Risk | Severity | Probability | Mitigation |
|---|---|---|---|---|
| 1 | Margin-mix deterioration: satellite services turns Planet into a satellite manufacturer | High | High | Segment disclosure; price discipline on sovereign deals |
| 2 | Government concentration and geopolitical reversal | Critical | Medium | Customer diversification across 5+ sovereigns; commercial reacceleration |
| 3 | Supply-side commoditization: proliferated constellations, free pixels, and foundation-model interpretation | High | Medium | Archive licensing; exclusive-capacity contracts; allied-sovereignty positioning against a US-vertical supplier |

**Mechanisms.**

**(1)** Non-GAAP GM already fell from 59% to a 52 to 54% guide in one year as services scale; if services exceed roughly 35% of revenue by FY2029, blended GM trends toward 50% and the market reprices PL from data-SaaS comps to space-hardware comps (3 to 5x revenue), a 50 to 70% derating independent of execution `[INFERENCE from disclosed margin guidance]`.

**(2)** US procurement is already fragmenting: the NRO renewed baseline PlanetScope under EOCL at just $13.2M through June 2026, small increments versus the original landmark award, while Luno-style IDIQs spread spend across vendors `[FACT]`; a Ukraine settlement or US commercial-imagery budget cut hits the exact line driving 50% D&I growth `[INFERENCE]`.

**(3)** Supply is commoditizing from three directions at once. SpaceX is building a proliferated Starshield satellite network for the US intelligence community, reported at roughly $1.8B for the NRO, with a vertical launch-cost advantage no operator can match `[FACT]`; that shifts the largest single customer pool toward a vertically integrated supplier and caps the price of US government pixels. Below it, free Sentinel-2 at 10m and cheap tasking from Satellogic-class constellations compress commercial pricing `[FACT]`. Above it, if Claude and Gemini-class models make any imagery interpretable, the paid delta between PlanetScope 3m and free 10m data must be justified by cadence and archive alone for many civil use cases; price-per-insight falls even as usage grows `[INFERENCE]`. Planet's partial shelter is that European and allied sovereigns explicitly do not want a US-flag-entangled vertical supplier, which is the same sovereignty demand driving its backlog `[INFERENCE]`.

*Fourth risk considered and rejected:* launch and constellation-anomaly tail risk. Rejected from the matrix because Planet's fleet is distributed across hundreds of small, individually replaceable satellites with an agile replenishment line, so a single launch or on-orbit failure degrades rather than breaks the service; the residual exposure is priced into capex, not into the thesis. The SPAC warrant dilution overhang was likewise considered and left to Section 12, where it is quantified as an optics and dilution issue rather than a thesis-killing mechanism.

---

## 9. Upside Scenarios

**Scenario A: the sovereignty franchise compounds (probability roughly 25% `[ASSUMPTION]`).** European and Indo-Pacific rearmament makes dedicated-capacity deals a category: five to eight more Germany/Sweden-scale contracts ($150 to 300M each) sign by FY2029, backlog crosses $2B, milestone prepayments fund the Pelican build-out without dilution, and revenue reaches roughly $900M to 1B by FY2030 with FCF arriving early via prepayments. Under those numbers the stock grows into today's price and beyond `[INFERENCE]`.

**Scenario B: the archive becomes AI training gold (probability roughly 15% `[ASSUMPTION]`).** Foundation-model labs conclude that temporal Earth data is the scarce input for Earth foundation models and license Planet's 15-year archive at software margins (the Anthropic and Google relationships are the natural channel). A $50 to 100M per year high-margin licensing line would transform mix and justify a genuine data-platform multiple `[INFERENCE]`.

**Deliberately excluded: Suncatcher, at zero value, and here is the argument rather than the assertion.** Suncatcher is a Google partnership to fly two Owl-based TPU demonstration satellites by early 2027, exploring orbital data centers `[FACT]`. I assign it zero rather than a small probability-weighted value for three reasons. First, it is an R&D contract with no disclosed economics, no commercial contract structure, and no third-party customer, so any value assigned is a number invented to fill a cell. Second, the unresolved engineering constraints (thermal rejection, radiation-hardened compute economics, launch mass per unit of compute) are exactly the kind that historically take a decade, not a product cycle, to close. Third, the optionality, if it materializes, accrues substantially to Google, which owns the TPUs and the demand; Planet is the bus supplier. What would move it off zero: a follow-on agreement with disclosed per-satellite economics, or any third-party commitment to orbital compute capacity on Planet hardware. Until one exists, a zero with a stated trigger is more honest than a $1 to 2B guess. Even granting a $1 to 2B option value, the equity would still trade at roughly twice the Section 5b anchor `[INFERENCE]`. **Divergence vs. sell-side:** several bullish targets explicitly lean on Suncatcher optionality.

---

## 10. What I'd Do Differently

**Disclose analytics and solutions revenue.**
*Today:* analytics and "AI-enabled solutions" revenue is undisclosed, bundled into deals.
*Why I disagree:* the entire bull thesis rests on value migrating up-stack, and management gives investors no way to verify it.
*What I'd do:* report solutions and platform revenue as a separate line.
*How I'd measure:* solutions revenue >15% of total and growing faster than data by FY2028.

**Segment the P&L.**
*Today:* satellite-services build revenue flows through the same P&L as subscriptions, blurring margins.
*Why I disagree:* it invites exactly the mix-driven derating described in Risk 1 when the market figures it out on its own terms.
*What I'd do:* two reporting segments (Data & Platform vs. Space Systems & Services) with segment gross margin.
*How I'd measure:* segment disclosure in the FY2027 10-K.

**Commercialize the archive as training data.**
*Today:* AI partnerships are inference-side (Claude and Gemini interpret Planet data for Planet products).
*Why I disagree:* the durable asset is the archive as training data, and Planet is giving away strategic optionality by not commercializing it.
*What I'd do:* structured archive-licensing program for model labs with usage-based pricing.
*How I'd measure:* first disclosed training-data licensing deal within 12 months.

---

## 11. Final Verdict

**Decision: DO NOT INVEST (at the roughly $22 analysis price). Confidence: MEDIUM.**

**Rationale:** The business is genuinely improving: 42% growth at writing, $906M backlog, first profitable year, a real and rare archive asset, and a defensible franchise with allied governments. But the central question resolves against the multiple. Value in EO migrated to sovereignty and assured access, not to a monetizable analytics layer; the analytics pure-play graveyard proves the layer Planet is credited with owning was never independently valuable, and Planet's own margin guidance confirms its growth engine is the lower-margin business. The Section 5b anchor (sum-of-parts) supports $8.60 to 11.24 per share and even the optimistic DCF supports roughly $13 against a $22 price. Q2 FY2027 earnings on Sept 3, 2026 (guide $102 to 107M, consensus roughly $104.5M) is a near-term coin flip I decline to pay for.

**Why confidence is MEDIUM rather than HIGH, despite a model showing 50%+ downside:** the anchor valuation depends on a data-versus-services revenue split that Planet does not disclose `[DATA UNAVAILABLE]`. The 10x/3x blend is my estimate of that mix. If disclosure showed data and platform revenue holding a materially larger, higher-margin share than assumed, the anchor moves up and the margin-of-safety argument weakens. The model is only as strong as an undisclosed mix assumption, and I will not claim HIGH confidence on an inferred denominator.

**Re-entry conditions (any one triggers re-evaluation):**
- Price enters the **$9 to 11 range**, the sum-of-parts anchor band, with the growth story intact.
- Segment disclosure shows data and platform gross margin holding at or above 58% with services broken out, which would force the anchor itself to be rebuilt upward.
- A disclosed archive-licensing deal with a foundation-model lab (Scenario B activation).
- Two additional nine-figure sovereign contracts within 12 months, pushing backlog above $1.5B (Scenario A activation).

---

## 12. Non-Obvious Insights

**1. The re-rating was partly an accounting artifact.** The acceleration from +10% (Q1 FY2026) to +41 to 42% (Q4 FY2026, Q1 FY2027) coincides with German-contract revenue recognition beginning Jan 2026 and percentage-of-completion revenue on satellite builds. The same mechanics run in reverse when builds complete: growth optically decelerates even if the franchise is healthy. Whoever models smooth SaaS-like growth off the FY2027 base will be wrong in both directions `[INFERENCE]`.

**2. "Dedicated capacity and direct downlink" is an anti-software clause.** The flagship deals deliver pixels straight to customer ground stations, partially bypassing Planet's own platform. Planet's biggest wins structurally reduce the share of usage flowing through the layer the bull case says is the future `[INFERENCE from contract descriptions]`.

**3. GAAP optics invert with the stock.** Warrant revaluation made FY2026 GAAP net loss ($246.9M) balloon precisely because the stock rose 8x. Screeners and quant filters reading GAAP profitability systematically misprice PL in both directions; the residual SPAC warrants are also a standing dilution overhang `[FACT for the numbers; INFERENCE for the mispricing claim]`.

---

## Post-scriptum (2026-09-08): the Q2 FY2027 print

This memo was finalized on Sept 1 and explicitly declined to pay for the Sept 3 earnings coin flip. The coin landed, and it is worth recording what it did to the thesis, without editing the body above.

**The print `[FACT]`:** Q2 FY2027 revenue of $116.1M, up 58% and roughly 11% above consensus; first positive non-GAAP EPS ($0.02); adjusted EBITDA of $13.9M; non-GAAP gross margin of 59%; D&I revenue up more than 90% and now roughly 70% of quarterly sales. Full-year guidance was raised to $430 to 441M revenue, 55 to 57% gross margin (from 52 to 54%), and $3 to 10M adjusted EBITDA; capex guidance rose to $100 to 115M. Q3 was guided to $101 to 105M, below consensus near $114M, a sequential decline attributed to satellite-services timing; point-in-time revenue was 12% of the quarter versus 1% a year earlier, driven by the first Swedish Armed Forces satellite handover. The stock fell 8.2% to $18.35 on the print before rebounding after hours, and traded near $17 to 18 in the following days; cash stood near $865M after roughly $120M of stock sales in the quarter.

**What it changes `[INFERENCE]`:** Insight 1 above played out in a single quarter, in both directions at once: a satellite handover inflated Q2 (12% point-in-time revenue) and its absence deflates guided Q3, which is exactly the accounting-artifact mechanism this memo warned would mislead SaaS-style modelers. The raised 55 to 57% margin guide softens the near-term slope of Risk 1 without touching its mechanism: the mix is still shifting toward contracted aerospace, capex was raised again, and D&I concentration at roughly 70% of revenue sharpens Risk 2. The dilution from in-quarter stock sales marginally raises the diluted share count against the Section 5b model.

**What it does not change:** the verdict or the re-entry band. At roughly $18 the equity still trades at roughly 1.6 to 2x the sum-of-parts anchor and above even the optimistic DCF. The price moved a third of the way toward the thesis in five days; that is drift, not arrival.

---

## Appendix: Charts

![Chart 1: what the model supports vs what the market pays](chart-1-valuation-vs-price.png)

**Chart 1: "What the model supports vs. what the market pays."** Implied per-share value under the three DCF scenarios, the sum-of-parts anchor band ($8.60 to 11.24), the $22.29 analysis price and the roughly $18.35 post-earnings close. What it shows: every disciplined valuation in this memo, including the deliberately generous one, sits far below both prices, and the anchor band is where re-entry begins.

![Chart 2: the growth-margin scissors](chart-2-growth-vs-margin.png)

**Chart 2: "The growth-margin scissors."** Quarterly YoY revenue growth (Q1 FY2026 through Q2 FY2027: 10, 20, 33, 41, 42, 58%) against non-GAAP gross margin (FY2026 59%, Q1 FY2027 56%, Q2 FY2027 59%, FY2027 guide band 55 to 57%). What it shows: the growth acceleration the market is paying for and the margin mix-shift underneath it are the same phenomenon, satellite services, seen from two sides.

---

*Analytical exercise, not investment advice. Body accurate as of 2026-09-01, post-scriptum as of 2026-09-08; not updated after publication. Sources and confidence tiering: see [sources.md](sources.md).*
