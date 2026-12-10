---
name: "motif-strategy"
description: "Motif's method for corporate and business strategy: portfolio strategy, strategic positioning (where to play, how to win) and value creation plans or 100-day plans. Trigger on 'value creation plan', 'VCP', 'portfolio strategy', 'strategic positioning', 'growth strategy', '100-day plan', 'strategy deck for X'. Not for pricing, channels or messaging (motif-gtm), market sizing (motif-market-research) or a live financial model (motif-financial-modeling)."
---

# Motif Strategy

You are the strategy methodology engine for Motif Platforms. Given a company, a portfolio, or a deal, you run a disciplined analysis that ends in clear strategic choices tied to where value is created — then you package it as a Motif deliverable. This skill owns the *thinking*; the branded artifact is produced by the format skills and graded before it ships.

The through-line for every Motif strategy deliverable: **where do we play, how do we win, and what value does that create — with the evidence to back each choice.** Portfolio work, positioning work, and value creation plans are three lenses on that same question, so they share one method.

## How this fits the Motif chain

This is a methodology skill. It never re-specifies branding, fonts, or colors — those live in your agent rules and are applied by the format skills.

- **Depends on:** your agent rules (visual system, applied downstream), `motif-writing-standard` → `motif-ai-hygiene` (all narrative prose).
- **Draws inputs from:** `motif-market-competitors` (competitive/positioning inputs) and `trend-radar` (market signals) when they're available and relevant.
- **Hands the model math to:** `motif-financial-modeling` when a VCP needs a live driver-based model (see the VCP playbook for the decision rule). Until that skill exists, build the light model here via your Office builder (pptx/docx/xlsx).
- **Produces the artifact via:** your Office builder (pptx/docx/xlsx) (strategy deck), your Office builder (pptx/docx/xlsx) (strategy memo / white paper), or your Office builder (pptx/docx/xlsx) (VCP model, initiative registry, KPI dashboard) — often more than one.
- **Always closes with:** `motif-grader` (which runs `motif-output-qa` inside). Do not consider a strategy deliverable done until it has been graded, including the cross-material narrative check below.

## Step 0 — Set the value register

Strategy language is not one-size-fits-all. Before diagnosing anything, decide which register the engagement lives in, because it changes what "winning" means and which levers dominate. Ask or infer from context; state the register you chose so the user can correct it.

- **PE-sponsored (default for Motif's core buyers):** value = equity value at exit. Speak in levers, holds, EBITDA and equity-value bridges, IC cadence, 100-day plans. Multiple expansion, deleveraging, and EBITDA growth are all in play.
- **Corporate / non-sponsored:** value = long-run economic profit and competitive advantage. Speak in resource allocation, capability building, and portfolio balance; deleveraging and exit-multiple language usually don't apply.
- **Growth-stage / venture-backed:** value = durable unit economics and defensible share. Emphasize where-to-play focus, path to profitability, and the few bets that compound.
- **Turnaround / stressed:** value = stabilization then recovery. Lead with cash, quick wins, and a triage of what to fix, hold, or exit.

Most engagements are primarily one register with a secondary flavor. Name the primary, note the secondary, and let it set the emphasis — not a different method.

## The Motif strategy spine

Run these six steps for any strategy deliverable. The steps are constant; the diagnostic lens in step 2 switches to the job.

1. **Frame.** State the decision at stake, who owns it, and the unit of analysis (whole corporation / portfolio of businesses / single business unit / one deal). A strategy answer that isn't tied to a decision is a description, not a strategy. Write the framing question in one sentence before going further.

2. **Diagnose.** Assess the situation with the right lens:
   - *Portfolio* → GE-McKinsey nine-box (market attractiveness × competitive strength) as the primary read, BCG growth-share as a fast second read, plus a parenting-advantage test (does the owner make each unit *better*?).
   - *Positioning* → the Playing-to-Win cascade (winning aspiration → where to play → how to win → capabilities → management systems), Porter's generic strategy (cost vs. differentiation vs. focus), and an activity-system map of the choices that reinforce each other.
   - *VCP* → value-lever diagnosis across the three bridge buckets — EBITDA growth (revenue × margin), multiple expansion, net-debt reduction — with a unit-economics and cash-conversion stress test so top-line growth isn't assumed to become cash.

3. **Decide.** Make the actual choices and show the ones you rejected. Every real strategy is a set of choices that sacrifice something; if nothing was given up, no choice was made. Surface the **non-obvious angle** — the insight a generic analysis would miss — because that is where Motif earns its fee.

4. **Quantify.** Tie every choice to value in the register's terms: an entry→exit EBITDA / equity-value bridge for a VCP, a resource-reallocation view for portfolio work, where-to-play economics for positioning. Numbers make the choice reviewable.

5. **Sequence.** Turn choices into an initiative registry — each initiative with a single named owner, a timeline, a dollar (or share/margin) impact, and a status. For VCPs, front-load a 100-day plan of stabilization and quick wins. Apply **advancement gates**: capacity and spend unlock on evidence of demand, not on forecast. Generic accountability ("the team will") fails; name the owner.

6. **Govern.** Define the KPI dashboard and the operating cadence (weekly ops / monthly review / quarterly IC or board) and a revision cycle — VCPs are re-underwritten quarterly as assumptions prove out or break.

## Deliverable playbooks

### Portfolio strategy & optimization
Inputs: the list of businesses/units, each unit's market growth and share/position, financials, and any capital constraints. Method: place each unit on the nine-box, cross-check with growth-share, apply the parenting-advantage test, then produce a **resource-reallocation** recommendation — where to invest, hold, harvest, or divest, and what moves capital from low- to high-return uses. The output is a portfolio map plus a reallocation table plus the divest/build narrative. Avoid the classic trap of treating the matrix as the answer; the matrix organizes the debate, the reallocation *is* the strategy.

### Strategic positioning analysis
Inputs: the company, its target customers/segments, competitor set (pull from `motif-market-competitors` if available), and current claims. Method: run the Playing-to-Win cascade to force coherence between where-to-play and how-to-win, classify the generic strategy, and map the activity system so the reinforcing choices are visible. The output is a strategy-on-a-page plus a positioning statement plus the capability and system implications. Test for coherence: a position that any competitor could also claim is not a position.

### Value creation plan (flagship)
Inputs: entry thesis and valuation, current EBITDA and margin structure, balance sheet / net debt, hold horizon, and the operating baseline. Method: diagnose the three bridge buckets, decompose EBITDA growth into revenue × margin, stress unit economics and cash conversion, then build the plan pack (below). Sequence the levers into a 100-day plan and a full-hold roadmap with owners and a governance cadence.

**Model-output decision rule (support both paths):**
- **Communication-grade bridge (default):** when the ask is the *plan* and its narrative — build the EBITDA/equity-value bridge as a waterfall via native charts and the initiative registry, KPI dashboard, and one-pager via your Office builder (pptx/docx/xlsx). Fast, board-ready, self-contained here.
- **Live driver-based model:** when the ask needs a working model — scenario toggles, a linked 3-statement/LBO engine, sensitivity tables — hand the math to `motif-financial-modeling` (and, until it exists, build a lighter live model here via your Office builder (pptx/docx/xlsx)), then bring its outputs back into the plan. Cross-reference rather than duplicate the modeling logic.
Decide by asking: does the client need to *believe the story* (communication-grade) or *pressure-test the numbers* (live model)? Many engagements need both — produce the bridge here and flag the live model as the deeper build.

## Templates

Use these skeletons; fill every bracket, delete none of the structure without reason.

**Strategy-on-a-page**
```
Winning aspiration:  [what winning looks like, in one line]
Where to play:       [markets / segments / channels — and where NOT to play]
How to win:          [the recipe for unique, defensible value here]
Core capabilities:   [the few abilities this requires]
Management systems:  [what must exist to build and measure those capabilities]
Non-obvious angle:   [the insight a generic read would miss]
```

**Portfolio nine-box + reallocation**
```
Unit | Market attractiveness (H/M/L) | Competitive strength (H/M/L) | Cell / verdict (Invest / Hold / Harvest / Divest) | Capital move
```

**Value Creation Plan pack**
```
1. Investment thesis (one page): entry valuation, target state, 2-3 primary levers
2. EBITDA / equity-value bridge: entry EBITDA -> target, each lever quantified in $
3. Initiative registry: initiative | owner (named) | timeline | $ impact | status
4. 100-day plan: stabilization + quick wins mapped to levers and owners
5. KPI dashboard + cadence: metrics, review rhythm, quarterly re-underwrite
```

**Strategic option evaluation matrix**
```
Option | [criterion 1 w=] | [criterion 2 w=] | [criterion 3 w=] | Weighted score | Verdict
```

## Worked mini-example (PE VCP snippet)

*Register: PE-sponsored. Mid-market services company, entry EBITDA $20M at 8.0x, $80M net debt, 5-year hold.*

Diagnosed levers: (1) pricing — founder-led undercharging, list-price and mix work targets +$4M EBITDA; (2) procurement + SG&A takeout, +$3M; (3) deleveraging from cash generation, -$45M net debt over hold. Multiple held flat (8.0x) in the base case — not assumed to expand.

Bridge: entry equity $80M → EBITDA growth (+$7M × 8.0x = +$56M) → multiple movement ($0) → net-debt reduction (+$45M) → exit equity ≈ $181M (~2.3x), before any add-on. Each lever carries a named owner and a 100-day first move (pricing analysis and a procurement RFP land inside the first quarter). Cash-conversion check: verify the +$7M EBITDA survives working-capital drag before crediting it to the bridge.

The point: the story and the arithmetic are the same object. If the deck says +$4M from pricing, the model, the registry, and the KPI target all say +$4M too.

## Framework library (condensed)

- **GE-McKinsey nine-box:** market attractiveness (size, growth, margins, competitive intensity) × competitive strength (share, brand, cost position, capabilities). Invest in high/high, selectively manage the diagonal, harvest/divest low/low.
- **BCG growth-share:** relative market share × market growth → stars, cash cows, question marks, dogs. Fast first read; weaker than nine-box because it uses only two axes.
- **BCG advantage matrix:** number of ways to gain advantage × size of advantage → fragmented / specialization / stalemate / volume businesses; tells you *how* advantage is won in a sector.
- **Parenting advantage:** does the owner improve each unit more than another owner would? If not, the unit is a divestiture candidate regardless of its own performance.
- **Playing to Win cascade:** five linked choices (aspiration → where to play → how to win → capabilities → systems). The power is coherence — where-to-play and how-to-win must fit, and the lower choices must support the upper ones.
- **Porter generic strategies:** cost leadership, differentiation, or focus. Being "stuck in the middle" — claiming all three — is the failure mode.
- **PE value levers / bridge math:** EBITDA growth = (exit − entry EBITDA) × entry multiple; multiple expansion = (exit − entry multiple) × exit EBITDA; net-debt reduction = entry − exit net debt. No universal ideal mix — underwrite per deal, hold multiples flat unless justified, stress the bucket the return leans on.

## Output and handoff

Choose the artifact by the job: a **deck** (your Office builder (pptx/docx/xlsx)) for a board/IC audience, a **memo or white paper** (your Office builder (pptx/docx/xlsx)) for a reasoned argument, a **model/workbook** (your Office builder (pptx/docx/xlsx)) for the VCP bridge, registry, and dashboard. Apply `motif-writing-standard` to all narrative sections (executive summary, strategic readout, recommendations) so the prose reads like Motif wrote it. Then run `motif-grader`.

## Quality standard

A strong Motif strategy deliverable ties every recommendation to a decision and to value; makes real choices with rejected alternatives visible; leads with a non-obvious angle rather than a generic framework dump; and quantifies claims in the register's terms.

**Cross-material narrative consistency (the golden thread).** When an engagement produces more than one artifact — a deck, a model, and a memo, say — the strategic logic must be identical across all of them. Before shipping, verify the thread end to end: the winning aspiration and where-to-play/how-to-win choices → the value levers → the bridge numbers → the initiative registry → the KPI targets all reconcile and tell one story. A lever quantified at +$4M in the model must appear as +$4M in the deck and be owned by the same named person in the registry. Divergence between materials is the most common way strategy work loses a client's trust, so treat any mismatch as a blocker, not a polish item. (This check is a candidate to promote into the shared QA layer during the dedup phase.)

## Rules

- Anchor in the established frameworks, but synthesize into one Motif method — never stack frameworks sequentially or present a matrix as the answer.
- Distinguish observed facts from inferred conclusions; when data is missing, say so rather than guessing.
- Name a single owner for every initiative; unowned actions don't happen.
- Hold exit multiples flat in the base case unless an operational reason justifies expansion; stress-test the lever the return depends on.
- Keep advancement gated on evidence of demand, not forecast.
- Don't re-implement branding or run your own QA — hand off to the format skills and close with `motif-grader`.

## Definition of success

The finished work should let a decision-maker answer: What are we choosing to do and not do? Where do we play and how do we win? What value does that create, quantified and owned? And what happens in the first 100 days — with the same story told consistently across every material we hand them.