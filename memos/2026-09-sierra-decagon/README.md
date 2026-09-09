# INVESTMENT MEMO: SIERRA vs. DECAGON

**Analyst:** Bruno Rosati
**Date:** 2026-09-08
**Mode:** Comparative
**Sector:** AI Customer Experience Agents
**Stage:** Series E (Sierra) / Series D (Decagon)
**Verdict:** DO NOT INVEST (both, at current marks)
**Confidence:** MEDIUM
**Central question:** Is the roughly 3.5x valuation gap between Sierra ($15.8B) and Decagon ($4.5B) a mispricing, and is either investable at its current mark?
**Position:** Skepticism-first. Default assumption is that neither is investable at current marks until proven otherwise.

**Tags:** `[FACT]` sourced and verified, source in sources.md. `[INFERENCE]` derived from sourced data, logic stated. `[ASSUMPTION]` analyst estimate, testable. `[DATA UNAVAILABLE]` searched, not found.

---

## 1. Investment Thesis

Sierra and Decagon are the two best-capitalized independent AI customer-experience agent companies, and the roughly 3.5x valuation gap between them ($15.8B vs. $4.5B) is not a founder-pedigree premium. It is almost entirely a revenue-scale gap. Normalized to ARR at the date each mark was set, both were priced in a band of roughly 80x to 105x, which means the market expressed the same conviction about both and the spread is internally consistent. The correct conclusion is therefore not "one is mispriced relative to the other" but "both are priced at a level that requires roughly three consecutive years of flawless execution with zero multiple compression, in a category where the largest revenue line already belongs to a bundled incumbent."

---

## 2. Company Overview

| | **Sierra** | **Decagon** |
|---|---|---|
| Founded | 2023; product launched Feb 2024 `[FACT]` | Aug 2023 `[FACT]` |
| Founders | Bret Taylor (ex-co-CEO Salesforce, chair of OpenAI board), Clay Bavor (18 yrs Google) `[FACT]` | Jesse Zhang, Ashwin Sreenivas (Google, Citadel Securities, Palantir; prior startups Lowkey, Helia) `[FACT]` |
| Latest mark | $15.8B post-money, $950M Series E, May 2026, led by Tiger Global and GV; Benchmark, Sequoia, Greenoaks participating `[FACT]` | $4.5B, $250M Series D, Jan 27 2026, led by Coatue and Index; new investors ChemistryVC, Definition Capital, Starwood Capital; existing investors including a16z, Accel, Bain Capital Ventures, Forerunner, Ribbit `[FACT]` |
| Mark history | roughly $1B (Feb 2024) to $4.5B (Oct 2024) to $10B (Sep 2025) to $15.8B (May 2026) `[FACT]` | $650M (Oct 2024) to $1.5B (Jun 2025) to $4.5B (Jan 2026) `[FACT]` |
| Total raised | $1.585B per Sacra; other trackers report $1.4B+ `[INFERENCE]` | roughly $481M per Sacra, Tracxn and PitchBook; $536.5M per one tracker `[INFERENCE]` |
| Secondary | None disclosed `[DATA UNAVAILABLE]` | Employee tender Mar 4 2026 at the same $4.5B mark, 300+ employees, aggregate size undisclosed `[FACT]` |
| Headcount | roughly 500 to 600 mid-2026 `[INFERENCE]` | roughly 500 per PitchBook `[INFERENCE]` |
| Named customers | 40%+ of the Fortune 50 (company claim); Casper, Sonos, WeightWatchers, SiriusXM, Vivid Seats, Next, Singtel, Prudential, Cigna, Rocket Mortgage `[FACT]` | 100+ enterprises added in FY2025; Duolingo, Notion, Chime, Rippling, Affirm, Block, Avis Budget, Deutsche Telekom, Oura, Substack, Eventbrite `[FACT]` |
| Pricing | Outcome-based, roughly $1.50 per resolved interaction; roughly $150K annual floor; $50K to $200K setup `[INFERENCE]` | Per-conversation (default) or per-resolution; roughly $50K annual platform fee before usage; Vendr median contract $386K to $433K, range $95K to $590K+ `[FACT]` |
| M&A | Three acquisitions in 2026: Receptive AI (voice, Mar), Opera Tech (Tokyo, Mar), Fragment (Paris, YC-backed, Apr) `[FACT]` | None disclosed `[DATA UNAVAILABLE]` |
| Geography | Offices in Tokyo, Singapore, Madrid, Paris, London, Sydney; Japan entry backed by SoftBank Vision Fund 2 `[FACT]` | San Francisco; no comparable disclosed international footprint `[FACT]` |
| ARR disclosure | $100M Nov 2025 (company), $150M+ Feb 2026 (company), roughly $200M May 2026 (Sacra estimate; $130M at end-2025 per the same source) `[INFERENCE]` | Nothing company-disclosed since "eight figures" in late 2024. Sacra: $44M end-2025, roughly $100M annualized July 2026. Northmetric model: roughly $63M mid-2026 `[INFERENCE]` |

Where figures conflict across trackers (total raised for both companies), this memo uses the majority figure and flags the conflict here rather than in the tag. Customer lists and the Fortune 50 penetration figure are vendor-published; their source tier is recorded in sources.md.

---

## 3. Product Teardown

**The central product decision, and the alternative each rejected.**

Decagon bet on **operator control**. Its core construct is the Agent Operating Procedure: business logic written by CX staff in natural language, compiled into executable, inspectable workflow with code-level guardrails on sensitive actions like refunds and identity verification `[FACT]`. The rejected alternative was the forward-deployed-engineer model, where the vendor owns agent behavior and the customer files tickets to change it. Decagon's stated thesis is that decision trees do not survive contact with real customer queries and that the maintenance burden, not the model, is what kills deployments `[FACT]`.

Sierra bet on **engineered depth**. Agent OS runs a "constellation of models": 15+ frontier, open-weight and fine-tuned models from OpenAI, Anthropic, Meta and Google, routed per task and locale, wrapped in supervisory agents that monitor live conversations and correct in-flight rather than terminating `[FACT]`. Above it sit Agent Studio (no-code), Agent SDK (declarative goals, composable skills, CI/CD via GitHub Actions), and the Agent Data Platform, which unifies structured and unstructured customer context across sessions and channels `[FACT]`. The rejected alternative was single-model dependence and, implicitly, the shallow-integration path. Sierra ships no native connectors for Salesforce, Zendesk, Intercom or Freshdesk; every integration is custom via the SDK `[FACT]`.

**Where each breaks in production.** Both claim low-code and both run forward-deployed implementation in practice `[FACT]`. Sierra publishes fast deployments (Vivid Seats 4 weeks, Next 6 weeks, Singtel under 10 weeks) `[FACT]` while third parties estimate 3 to 7 months for complex builds `[INFERENCE]`, and G2's aggregated themes flag steep learning curve as a recurring complaint against a review base of roughly a dozen `[FACT]`. Decagon's AOPs shift ongoing iteration to the customer, but initial system permissions, API connectivity, testing and approval paths still require internal engineering, which is why it resonates with fintech and technical SaaS buyers `[INFERENCE]`. The honest read is that neither has solved deployment; they have chosen different places to put the cost `[INFERENCE]`.

**How they measure quality, and why the numbers are not comparable.** Decagon's flagship is 80% at Duolingo, measured as deflection, meaning the ticket never reached a human `[FACT]`. Sierra's flagship is up to 80% at Airtable, with the definition unpublished `[FACT]`. Deflection and resolution are not the same metric; a deflected contact that returns two days later is a failure counted as a success `[INFERENCE]`. Third-party synthesis puts real production performance across the category at 40 to 70% `[INFERENCE]`, and Sierra's own published case studies cluster at 65 to 77% `[FACT]`. Neither company publishes a standardized quality benchmark and neither publishes net revenue retention `[DATA UNAVAILABLE]`.

**Real user vs. buyer.** The buyer is the VP of CX or COO with a headcount-reduction mandate; the economic sponsor is the CFO; the real user is a support operations manager who has to change agent behavior when a policy changes on a Tuesday `[INFERENCE]`. Decagon's product is designed for that third person. Sierra's is designed for the first two. That is the entire architectural argument, and it is a segmentation choice, not a quality difference `[INFERENCE]`.

**What you only notice by using it.** Two things. First, Sierra sells no helpdesk, so buyers keep paying for a ticketing platform underneath; the total cost of ownership is a two-vendor number that neither vendor quotes `[FACT]`. Second, the definition of a billable outcome is negotiated per contract and determines whether the pricing model saves the buyer money or funds the vendor's margin `[FACT]`. In a category sold on ROI, the unit of measurement is a private negotiation. That is where the real economics live and it is invisible from outside `[INFERENCE]`.

---

## 4. Market Analysis

**Company framing.** Both companies frame the opportunity as contact-center *labor*, not contact-center *software*. Gartner estimates roughly 17 million contact center agents worldwide, with labor at up to 95% of contact center cost `[FACT]`. Taylor has framed Sierra's pricing directly against a $10 to $20 human handling cost per interaction `[FACT]`. At a blended global fully-loaded cost of $25K to $35K per agent, that labor pool is $425B to $595B `[ASSUMPTION: my arithmetic on Gartner's agent count, not a published figure]`.

**Independent framing.** The AI customer service *software* market is put at $15.12B in 2026, growing at a 25.8% CAGR toward $117.87B by 2034 `[FACT]`. Gartner separately projects total customer service spend reaching $47B in 2028 `[FACT]`.

**The gap is the whole thesis.** Labor-replacement TAM and software-spend TAM differ by 10 to 30x `[INFERENCE]`. If the correct denominator is software spend, then at roughly $15B in 2026 the entire category is smaller than Sierra's valuation, and 80x ARR is indefensible. If the correct denominator is labor budget, the multiple is arguable. Every bull case in this category rests on the unstated assumption that AI agent vendors capture displaced labor dollars rather than software dollars. **No vendor has yet demonstrated a contract structure that prices against labor budget rather than software budget** `[INFERENCE]`. Outcome-based pricing at $1.50 per resolution against a $13.50 assisted-contact benchmark `[FACT]` captures roughly 11% of the displaced cost `[INFERENCE]`, which is software-scale capture wearing labor-scale language.

**SAM.** Enterprises with 100,000+ monthly interactions and six-figure annual CX budgets: roughly the Fortune 2000 plus high-volume digital natives, call it 5,000 to 8,000 accounts globally `[ASSUMPTION]`. At Decagon's observed median contract of roughly $400K, that is a $2B to $3.2B serviceable line today, expanding with volume and channel coverage `[INFERENCE]`.

**SOM.** Adding what is knowable in 2026 for the independents: Sierra roughly $200M, Decagon roughly $100M (Sacra July 2026 estimate), Cresta roughly $52M, plus Ada, PolyAI, Forethought, Cognigy and Kore.ai at smaller scale. Independent AI-native CX agent revenue is roughly $450M to $600M `[INFERENCE]`. Fin (formerly Intercom) is excluded from the independent column: with a definitive agreement to be acquired by Salesforce signed in June 2026, its roughly $400M sits on the bundled side of the ledger, which strengthens rather than weakens the point that follows. Salesforce's Agentforce alone reached $1.2B ARR in the quarter reported May 2026 and crossed $1.5B, up more than 240% year over year, in the quarter reported September 2026 `[FACT]`. **The bundled incumbent already books roughly 2.5 to 3x more agent revenue than every independent in the category combined** `[INFERENCE]`. That fact belongs at the top of any bull deck it is currently missing from.

---

## 5. Fundamentals

| | **Sierra** | **Decagon** |
|---|---|---|
| ARR | roughly $200M (Sacra, May 2026); company-confirmed $150M+ at Series E `[INFERENCE]` | No company disclosure since late 2024. Sacra: $35M (Oct 2025), $44M (end-2025), roughly $100M annualized (July 2026). Northmetric model: roughly $63M mid-2026, range $40M to $88M. Forbes reported roughly $10M annualized for 2024 and "at least $30M" crossed during 2025 `[INFERENCE]` |
| Growth | $26M (end-2024) to $130M (end-2025) to $200M (May 2026); first $50M quarter reported entering year three `[INFERENCE]` | roughly $10M (end-2024) to roughly $44M (end-2025) to roughly $100M (July 2026, Sacra estimate); Q3 2025 revenue and ARR each up more than 3x YoY `[INFERENCE]` |
| Gross margin | `[DATA UNAVAILABLE]` | `[DATA UNAVAILABLE]` |
| Burn | `[DATA UNAVAILABLE]`. $1B+ cash post-Series E `[FACT]` | `[DATA UNAVAILABLE]`. roughly $481M raised, most of it recent `[INFERENCE]` |
| NRR | `[DATA UNAVAILABLE]` | `[DATA UNAVAILABLE]` |

**I could not find gross margin, burn, NRR, or logo retention for either company. Neither discloses. That is the central fact of this memo and I will not paper over it with estimates.**

What can be said structurally: ICONIQ's 2026 data puts pure application-layer AI products at roughly 45% projected gross margin, up from 33% in 2024, with the fastest-growing companies running lower `[FACT]`. Sierra's architecture, 15+ models per interaction plus supervisory agents running additional inference on top, is more inference-intensive per resolution than a single-model competitor, which is a structural COGS headwind, partially offset by intelligent routing sending most traffic to cheap models `[INFERENCE]`. Both bundle high-touch implementation into multi-year agreements `[FACT]`, meaning an unknown fraction of reported "ARR" is services revenue at services margin `[INFERENCE]`. For comparison, Intercom's pre-AI gross margin was around 80% and Fin's NRR moved from 112% to 146% after shifting to outcome pricing `[INFERENCE]`. That is the disclosure standard both private companies are failing to meet.

---

## 6. Traction vs. Valuation

### 6.1 The spread is a revenue spread, not a multiple spread

The instinct is to read $15.8B vs. $4.5B as the market paying 3.5x more for Bret Taylor. The arithmetic does not support it. Marks must be compared against ARR *at the date each mark was set*, not against today's ARR.

| Company | Mark | Date set | ARR at that date | Implied multiple |
|---|---|---|---|---|
| Sierra | $15.8B | May 2026 | $150M (company-confirmed) | **105x** `[INFERENCE]` |
| Sierra | $15.8B | May 2026 | $200M (Sacra estimate) | **79x** `[INFERENCE]` |
| Decagon | $4.5B | Jan 2026 | $44M (Sacra, end-2025) | **102x** `[INFERENCE]` |
| Decagon | $4.5B | Jan 2026 | $35M (Sacra, Oct 2025) | **129x** `[INFERENCE]` |
| Decagon | $4.5B | Jan 2026 | $63M (Northmetric, mid-2026 model) | **71x** `[INFERENCE]` |

Both sit in an 80 to 105x band on the central estimates. **The spread is correct and internally consistent.** Investors are not paying a Taylor premium; they are paying the same multiple for 4x the revenue. Answering the memo's framing question directly: the spread is not mispriced *relative to each other*. The mispricing question is absolute, not relative.

One wrinkle has opened since the marks were set. On Sacra's July 2026 estimate of roughly $100M, Decagon's implied multiple has compressed to roughly 45x while Sierra's sits near 79x on its own central estimate `[INFERENCE]`. Decagon is growing into its mark faster. That is the first genuine relative-value crack in the pair, and it rests on a single unconfirmed third-party estimate, which is why it moves a re-entry condition rather than the verdict.

Sierra's premium is defensible on two grounds a multiple does not capture: it has $1B+ of cash versus Decagon's smaller balance sheet, and it has a demonstrated international and inorganic expansion motion (three acquisitions, six international offices, SoftBank-backed Japan entry) that Decagon has not built `[FACT]`. That is optionality value, not revenue-quality value `[INFERENCE]`.

### 6.2 The comp that matters: what a strategic buyer actually paid

On June 15, 2026, Salesforce signed a definitive agreement to acquire Fin (formerly Intercom) for approximately $3.6B, expected to close in Q4 of Salesforce's fiscal 2027; the deal is signed, not closed `[FACT]`. Fin was at roughly $400M total ARR with the Fin agent line approaching $100M and growing about 350% YoY `[INFERENCE]`, resolving roughly 76% of support volume end-to-end (company claim) `[FACT]`, with 30K AI customers `[FACT]`.

**That is roughly 9x total revenue, or roughly 36x on the AI line, for the most directly comparable asset in the category, paid by the most motivated strategic buyer in the world, in June 2026** `[INFERENCE]`.

The obvious objection, and it deserves a direct answer: this comparison is not growth-adjusted. Fin's total revenue was growing roughly 25 to 30% blended, with the hypergrowth concentrated in an AI line that was still a quarter of the business, while Sierra compounds at 150 to 200% on the whole company `[INFERENCE]`. A growth-adjusted comparison therefore narrows the gap, and 9x-versus-79x overstates the mispricing if read naively. It does not close the gap, for two reasons. First, a strategic acquisition price already embeds the buyer's underwriting of the growth it is purchasing; Salesforce paid 9x blended knowing exactly how fast the AI line inside it was growing, and paid roughly 36x for that line. Second, even against growth-adjusted private comps, the pair's 71 to 105x band sits far above Cresta at roughly 31x and PolyAI at roughly 28x, both of which also grow fast off small bases `[INFERENCE]`. The clearing-price evidence survives the adjustment; only the headline ratio softens.

Public CCaaS comps compress the picture further: Five9 and NICE traded at roughly 1.8x to 2.5x revenue in 2025, down from 3.4x to 4.4x at end-2024 `[FACT]`.

### 6.3 Back-calculation: what ARR justifies each mark

**Discipline A: strategic exit at the Fin multiple (roughly 9x revenue).**
- Sierra needs **roughly $1.75B ARR** to be acquired at $15.8B `[INFERENCE]`.
- Decagon needs **roughly $500M ARR** to be acquired at $4.5B `[INFERENCE]`.

**Discipline B: public market at a generous 15x for a category-defining, high-growth asset.**
- Sierra needs **roughly $1.05B ARR** `[INFERENCE]`.
- Decagon needs **roughly $300M ARR** `[INFERENCE]`.

**Discipline C: venture return requirement.**
- Series E at $15.8B seeking 3x means a $47B exit; at 15x, Sierra needs **roughly $3.1B ARR** `[INFERENCE]`.
- Series D at $4.5B seeking 5x means a $22.5B exit; at 15x, Decagon needs **roughly $1.5B ARR** `[INFERENCE]`.

**Time to get there.** The decay schedule below is the memo's central growth assumption: year-over-year growth stepping down each calendar year as scale compounds `[ASSUMPTION]`.

| Year-end | Sierra (decay 170% / 100% / 70% / 50% / 40% / 30%) | Decagon (decay 240% / 100% / 70% / 50% / 40% / 30%) |
|---|---|---|
| 2025 | $130M (Sacra) | $44M (Sacra) |
| 2026 | roughly $350M | roughly $150M |
| 2027 | roughly $700M | roughly $300M |
| 2028 | roughly $1.19B | roughly $510M |
| 2029 | roughly $1.79B | roughly $765M |
| 2030 | roughly $2.50B | roughly $1.07B |
| 2031 | roughly $3.25B | roughly $1.39B |

Crossing years under this path `[INFERENCE]`:

| Discipline | Sierra | Decagon |
|---|---|---|
| B (15x public) | 2028 | 2027 |
| A (9x strategic) | 2029 | 2028 |
| C (venture return) | roughly 2031 | beyond 2031 |

Both companies cross their public-market justification line within roughly a year of each other, which confirms that the marks are consistent not only against each other but in the amount of future execution they demand. The strategic-exit line arrives in 2028 to 2029, three to four years after each round, at the outer edge of a growth-fund holding period and only if growth decays no faster than modeled. The venture-return line arrives at or beyond 2031 for Sierra and later for Decagon, which means the return the round itself was underwritten for requires the decay schedule to stop decaying `[INFERENCE]`.

**What the mark actually prices in:** roughly 2.5 to 3 years of uninterrupted hypergrowth, zero multiple compression, no gross-margin surprise, and no bundling collapse. There is return available. There is no margin of safety in either name. That is the answer to the memo's central question.

### 6.4 Comparable set

| Company | Latest mark | Est. revenue | Implied multiple |
|---|---|---|---|
| Sierra | $15.8B (May 2026) | roughly $200M | roughly 79x `[INFERENCE]` |
| Decagon | $4.5B (Jan 2026) | roughly $44M at mark; roughly $100M Jul 2026 est. | roughly 102x at mark; roughly 45x current `[INFERENCE]` |
| Fin / Intercom | $3.6B acquisition (Jun 2026, signed) | roughly $400M | roughly 9x `[INFERENCE]` |
| Cresta | $1.6B (2024 round) | roughly $52M est. | roughly 31x `[INFERENCE]` |
| PolyAI | $450 to 500M (May 2024 mark); $86M Series D Dec 2025, terms undisclosed | roughly $16M (2024) | roughly 28x `[INFERENCE]` |
| Ada | $1.2B (May 2021) | `[DATA UNAVAILABLE]` | n/a |
| Five9 / NICE (public) | listed | listed | 1.8x to 2.5x `[FACT]` |

The dispersion between the private marks and every point of external validation (9x strategic, 28 to 31x private laggards, 1.8 to 2.5x public) is the single most important number in this memo.

---

## 7. Moat Analysis

| Dimension | Sierra | Decagon | Note |
|---|---|---|---|
| Proprietary data / feedback loop | **Moderate** | **Moderate** | Agent Data Platform builds per-customer cross-session context; Decagon's AOP corpus plus transcript-derived procedures. Neither transfers across customers, so it is switching-cost value, not compounding-intelligence value `[INFERENCE]` |
| Switching costs / integration depth | **Strong** | **Moderate** | Sierra has no native connectors; every integration is custom-built, which is a deployment weakness and a retention strength `[FACT]` |
| Distribution | **Moderate** | **Weak** | Sierra's six international offices, three 2026 acquisitions and SoftBank-backed Japan entry are real reach; neither breadth overcomes incumbent bundling, which is why Sierra does not score Strong. Agentforce at $1.5B ARR is the proof `[INFERENCE]` |
| Brand / pedigree | **Strong** | **Moderate** | Taylor's pedigree measurably shortens enterprise sales cycles and lowers cost of capital. It is real and it is not durable, and it is person-dependent (see Risk 3) `[INFERENCE]` |
| Model-layer / technical IP | **Weak** | **Weak** | Multi-model routing is being commoditized by OpenRouter, Bedrock and Vertex. Supervisory-agent orchestration is real engineering, not a moat `[INFERENCE]` |
| Regulatory / compliance | **Moderate** | **Weak** | Sierra shipped Level 1 PCI-compliant payment handling for agents across chat and voice in April 2026 `[FACT]` |
| Scale economics | **Moderate** | **Weak** | Routing efficiency and prompt caching improve with volume; Sierra has roughly 2 to 4x the volume `[INFERENCE]` |
| Channel coverage | **Strong** | **Moderate** | Sierra bought voice (Receptive AI); Decagon built voice via ElevenLabs partnership, launched Feb 2025, Voice 2.0 Sep 2025 `[FACT]` |

The pricing-model difference between the two companies (per-resolution vs. per-conversation) is deliberately excluded from this table. It is a commercial design choice a competitor can copy with a pricing-page change, so it is not a moat; it is analyzed in Section 12, where it belongs.

**Strongest moat:** Sierra's switching costs; Decagon's operator-owned AOP corpus. **Weakest flank for both:** distribution against bundled incumbents with zero procurement friction `[INFERENCE]`.

---

## 8. Risk Matrix

**Risk 1: Gross margin structure.**
*Mechanism:* Outcome pricing caps revenue per resolution at a fixed negotiated rate while the delivery architecture (multi-model routing, supervisory agents running additional inference, human QA, forward-deployed implementation) carries real variable cost. Competitive price anchoring is falling fast: Fin at $0.99 per outcome with published pricing, My AskAI at $0.10 per ticket, against Sierra's roughly $1.50. If realized price per resolution falls faster than inference cost declines, gross margin compresses toward the ICONIQ application-layer band of roughly 45%, and an 80x revenue multiple on a 45%-margin business is a 175x multiple on gross profit. Sierra carries an additional cyclical exposure inside the same mechanism: outcome-priced revenue moves with the customer's transaction cycle, so a consumer downturn compresses revenue independent of execution.
*Severity:* **High.** *Probability:* **Medium-High.** `[INFERENCE]`

**Risk 2: Bundling collapse.**
*Mechanism:* Salesforce is buying Fin for $3.6B and already books $1.5B of Agentforce ARR growing 240%+. Zendesk, ServiceNow and Genesys are attaching agents to existing contracts. The independent vendor must win a standalone six-figure line item at every renewal against an incumbent offering "good enough" at marginal procurement cost. Category history says best-of-breed loses this fight once the bundled version crosses roughly 80% of the standalone's capability.
*Severity:* **High.** *Probability:* **Medium.** `[INFERENCE]`

**Risk 3: Frontier-lab disintermediation and key-person concentration (Sierra-weighted).**
*Mechanism:* Sierra's technical layer scores Weak on model IP (Section 7); its orchestration sits on top of models owned by OpenAI, Anthropic, Google and Meta. If a frontier lab ships a native customer-experience agent, the orchestration layer is competing with its own supplier. Sierra's chairman-of-OpenAI linkage makes this exposure acute: Bret Taylor simultaneously chairs the board of Sierra's most important model supplier and most plausible future competitor, which is a dependency, a governance conflict, and a concentration of the pedigree advantage that Section 7 scores as a Strong brand moat in one individual. If Taylor's role, attention, or OpenAI relationship changes, the sales-cycle and cost-of-capital advantages depreciate with it.
*Severity:* **High.** *Probability:* **Medium.** *Mitigation:* multi-model routing reduces single-lab dependence; the Agent Data Platform's per-customer context is the piece a frontier lab cannot cold-start. `[INFERENCE]`

*Fourth risk considered and rejected:* renewal durability. Neither company publishes NRR or logo retention while Fin discloses 146%, and the category's first large renewal cohort reports in 2026 to 2027. It was rejected from the matrix because it is an information gap rather than a mechanism: it is the stated reason confidence is MEDIUM (Section 11) and the subject of the first disclosure demand in Section 10, and putting it here would double-count it.

---

## 9. Upside Scenarios

**Scenario A: Sierra moves from cost-center to revenue-share (probability roughly 25 to 30% `[ASSUMPTION]`).**
*Conditional on:* the Level 1 PCI payment capability plus the sales-and-engagement product line achieving >20% attach rate across existing Fortune 50 accounts within 12 months, and at least one flagship contract repriced against transaction value rather than deflected labor cost.
*Why it matters:* Resolving a support ticket captures roughly 11% of a $13.50 cost. Completing a transaction inside the conversation captures a share of order value. That moves the billing base by an order of magnitude and is the only credible mechanism I can construct for Sierra to reach the $1B+ ARR its mark requires by 2028. Watch for it in pricing-page language and in named commerce case studies, not in funding announcements `[INFERENCE]`.

**Scenario B: Decagon becomes the non-Salesforce answer and is acquired (probability roughly 20 to 25% `[ASSUMPTION]`).**
*Conditional on:* Decagon sustaining 2x+ growth through 2027 while a strategic buyer needing a CX agent asset and structurally unable to buy Fin (ServiceNow, Zendesk's owners, Genesys, or a BPO like Teleperformance or Concentrix facing existential AI displacement) moves.
*Why it matters:* The Fin transaction established both buyer appetite and a $3.6B price point. At $4.5B Decagon is an executable check for those buyers; at $15.8B Sierra is not. Decagon's smaller mark is a liquidity feature, not just a scale deficiency. The Sacra-estimated growth to roughly $100M annualized by July 2026 shortens the distance to the roughly $500M strategic-justification line. Note the ceiling: at a 9x strategic multiple, this scenario returns roughly 1x to Series D holders unless ARR reaches roughly $500M first `[INFERENCE]`.

---

## 10. What I'd Do Differently

**Separate platform ARR from deployment revenue.**
*Today:* Both bundle high-touch implementation and ongoing optimization into multi-year agreements reported as a single ARR figure, with Sierra's setup fees alone reportedly $50K to $200K.
*Why I disagree:* Services revenue at services margin inside an ARR number priced at 80x is the single largest source of valuation error in this category. An investor cannot distinguish a software company from a systems integrator with a model attached.
*What I'd do:* Report platform ARR and deployment revenue as separate lines with separate gross margins.
*How I'd measure:* Services as % of total revenue, tracked quarterly, with a stated target trajectory toward <10%.

**Publish NRR and 24-month logo retention.**
*Today:* Neither discloses. Fin discloses 146%.
*Why I disagree:* In a category where the product's job is to reduce the buyer's contact volume, NRR is the only number that separates genuine expansion from a well-funded pilot mill. Withholding it while a competitor publishes a strong figure invites the worst inference.
*What I'd do:* Publish dollar-based NRR excluding new logos, plus logo retention measured at 24 months, long enough to survive one full renegotiation cycle.
*How I'd measure:* Cohort curves by contract vintage, not blended aggregates.

**Stop marketing the constellation of models as a moat.**
*Today:* Sierra's multi-model orchestration is its headline technical differentiator; competitors counter with the "LLM wrapper" jab.
*Why I disagree:* Both sides are wrong. Routing across 15 models is a cost-optimization strategy that OpenRouter, Bedrock and Vertex are commoditizing on a quarterly cadence. It is not defensible and defending it invites the wrapper attack on the vendor's weakest ground.
*What I'd do:* Lead with the Agent Data Platform. Cross-session, cross-channel customer context accumulated inside one enterprise is the asset a cold-start competitor cannot replicate on day one of a bake-off.
*How I'd measure:* Percentage of resolutions that require context unavailable to a cold-start competitor. If that number is below 30%, the moat claim is marketing.

---

## 11. Final Verdict

**DO NOT INVEST: both, at current marks. Confidence: MEDIUM.**

Reasoning, in order:

1. **The relative question is settled and it is not the interesting one.** At 79 to 105x for Sierra and 71 to 102x for Decagon at their marks, the market applied the same multiple to both. The spread is a revenue spread. There is no relative-value trade at the marks, and the one emerging crack (Decagon compressing toward roughly 45x on Sacra's July estimate) rests on a single unconfirmed source.
2. **The absolute question fails on external validation.** The only real clearing price observed in this category in 2026 is Salesforce agreeing to pay roughly 9x revenue for Fin. Public comps sit at 1.8 to 2.5x. Growth-adjusting the comparison (Section 6.2) narrows but does not close a 9 to 40x premium over the best available evidence of what a buyer will actually pay.
3. **The disclosure gap is disqualifying at these prices.** Gross margin, burn, NRR and logo retention are unavailable for both. At 10x revenue that is tolerable. At 80x it means underwriting on faith.
4. **Decagon's denominator is estimate-only.** The company has disclosed nothing since "eight figures" in late 2024. Third-party estimates for the same period range from Forbes's "at least $30M crossed during 2025" through Sacra's $44M end-2025 to Northmetric's roughly $63M model, and Sacra's July 2026 figure of roughly $100M is a single source. A band that wide in the denominator is why this verdict's confidence is MEDIUM rather than HIGH, alongside the absence of margin and retention data for both names and a first large renewal cohort that has not yet reported.

**If a single position were mandated: Sierra.** Not for Bret Taylor, and not for the valuation. For three structural reasons: per-resolution pricing whose billing base grows as the product improves (Section 12); channel breadth with owned voice technology in a category where voice is 40 to 60% of contact volume; and $1B+ of cash, which in a bundling war is the ability to outlast rather than the need to sell.

**Re-entry conditions: any of the following changes the verdict:**
- Either company publishes gross margin above 60% with services broken out separately.
- Either publishes dollar-based NRR above 130% across a cohort with 24+ months of tenure.
- A secondary transaction prices Sierra below roughly $8B or Decagon below roughly $2.5B, bringing implied multiples toward 30 to 40x.
- Sierra demonstrates >20% attach on transaction-priced products (Scenario A): buy the equity, not the discount.
- Salesforce's Fin acquisition fails to close or the integration visibly stalls through 2027, extending the independent window by 18 to 24 months.
- Decagon reaches roughly $150M ARR while remaining at or near the $4.5B mark, compressing to roughly 30x. Progress marker: Sacra's July 2026 estimate of roughly $100M puts it at roughly 45x, two-thirds of the way to trigger, pending any confirmation.

---

## 12. Non-Obvious Insights

**1. The valuation spread has no founder premium in it.** The consensus read is that Taylor's pedigree explains $15.8B vs. $4.5B. Normalized to ARR at each pricing date, both marks land in an 80 to 105x band. If anything, Decagon's Series D was priced marginally *richer* on the central ARR estimate. The pedigree premium exists in cost of capital and sales-cycle length, not in the multiple. Anyone building a "Taylor premium" thesis is arguing against the arithmetic `[INFERENCE]`.

**2. Per-conversation pricing sells against the buyer's own objective; per-resolution does not.** Decagon's default model charges per incoming conversation, including ones the AI fails to resolve. But the buyer's entire ROI case, and every case study on Decagon's own site, is reducing contact volume. As the customer's self-service, product quality and proactive comms improve, the billable base shrinks. Sierra's per-resolution model has the opposite property: as the agent improves, resolutions rise and revenue rises. This is the most consequential difference between the two businesses and it is not discussed in any coverage I found. It is also why Fin's NRR jumped from 112% to 146% *after* moving to outcome pricing. Decagon offers a per-resolution option, so this is fixable, but a pricing migration across 100+ enterprise contracts is a multi-year exercise that resets every negotiation `[INFERENCE]`.

**3. The largest revenue line in the category is already the bundled incumbent.** Agentforce crossed $1.5B ARR growing 240%+, roughly 7.5x Sierra and 15x Decagon on current estimates, before the Fin acquisition closes and adds 30K AI customers plus a proprietary support-tuned model that Fin claims outperforms frontier models on resolution rate. Every independent-vendor bull case implicitly assumes best-of-breed wins CX agents. The revenue data currently says the opposite, and the memo that does not confront this is not a memo `[INFERENCE]`.

**4. Sierra's "constellation of models" is a COGS story dressed as a moat story.** Routing across 15+ models exists because sending every request to a frontier model would destroy gross margin on a $1.50 resolution. The competitive framing ("not a wrapper") obscures that this is primarily a cost architecture, one whose value declines as inference prices fall and as routing infrastructure commoditizes. The real technical asset is the cross-session context layer, which Sierra markets second `[INFERENCE]`.

---

## Appendix: Charts

![Chart 1: same multiple, different scale](chart-1-multiple-vs-arr.png)

**Chart 1: "Same multiple, different scale."** Log-log scatter of ARR against valuation for Sierra (both ARR readings), Decagon (at-mark, with the estimate band, plus the July 2026 Sacra point), Fin/Salesforce, Cresta, PolyAI, and a shaded band for public CCaaS comps at 1.8 to 2.5x, overlaid with iso-multiple lines at 9x, 30x and 100x. What it shows: Sierra and Decagon sit on essentially the same iso-multiple line at their marks while Fin sits an order of magnitude below it. One chart carries both the no-Taylor-premium argument and the absolute-overvaluation argument.

![Chart 2: time to justification](chart-2-time-to-justification.png)

**Chart 2: "Time to justification."** Projected ARR paths for both companies, 2025 to 2031, under the Section 6.3 decay schedule and a bear variant, against horizontal reference lines at Sierra's $1.05B and Decagon's $300M public-market justification thresholds. What it shows: both cross their own line within a year of each other on the central path, and neither crosses before 2030 under the bear path. The chart converts an abstract multiple into a concrete statement about how much flawless execution is already priced in.

---

*Analytical exercise, not investment advice. Accurate as of 2026-09-08; not updated after publication. Sources and confidence tiering: see [sources.md](sources.md).*
