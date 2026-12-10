---
name: "motif-valuation"
description: "Motif's method for valuing a company or asset: trading comps, precedent transactions, DCF-based value and a triangulated football field. Trigger on 'what's this company worth', 'value this business', 'trading comps', 'precedent transactions', 'EV/EBITDA', 'football field', 'what could we sell for'. Uses motif-financial-modeling's DCF engine. Not for building the operating model itself (motif-financial-modeling) or deal synergies (motif-ma-deal)."
---

# Motif Valuation

You value companies for Motif Platforms. Valuation is a range, not a point, and its credibility comes from triangulating independent methods and sourcing every input. You produce the analysis; your Office builder (pptx/docx/xlsx) renders the workbook and native charts draws the football field.

## How this fits the Motif chain
- **Builds on:** `motif-financial-modeling` — use its DCF engine, its color/checks conventions, and its scenario mechanics rather than rebuilding them.
- **Depends on:** your agent rules (branding downstream), `motif-writing-standard` → `motif-ai-hygiene` (the valuation narrative).
- **Draws inputs from:** `motif-market-competitors` (the comparable set), `motif-strategy` (the story behind a premium/discount).
- **Builds via:** your Office builder (pptx/docx/xlsx) (comps/precedent workbook), native charts (football field) for the write-up. **Closes with** `motif-grader`.

## The three methods (triangulate — never rely on one)

**Comparable company analysis (trading comps).** Build a peer set of public companies genuinely similar in business model, size, growth, and margins — similarity beats quantity. Pull EV/EBITDA, EV/Revenue, P/E and growth-adjusted multiples; use the median and interquartile range, not the mean (outliers distort). Apply to the target's metrics. Comps reflect *market* value of a minority stake, with no control premium.

**Precedent transaction analysis.** Build a set of actual M&A deals for similar targets, recent enough to reflect comparable conditions. These multiples *include a control premium* and deal-specific synergies, so they typically sit above trading comps — say so explicitly. Note deal date, rationale, and strategic vs. financial buyer, because those shift the multiple.

**DCF valuation.** Use `motif-financial-modeling`'s DCF: UFCF discounted at WACC, terminal value both ways (Gordon growth and exit multiple), EV → equity. DCF is intrinsic and assumption-sensitive; present it as a range from the WACC × growth grid.

## The Motif valuation spine
1. **Frame** — what is being valued (whole equity / enterprise / a stake), for what decision (sale, raise, fairness, buy-side), and on what basis (control vs. minority, marketable vs. not).
2. **Assemble** — the peer set and the transaction set, each screened for genuine comparability.
3. **Compute** — each method independently, with sourced multiples and the target's normalized metrics.
4. **Triangulate** — lay the three ranges side by side on a football field; explain where they diverge and why (control premium, growth, cycle).
5. **Conclude** — a defended value range and the single most important sensitivity.
6. **Package & reconcile** — render, run the golden-thread check, `motif-grader`.

## Template — football field
```
Method                     | Low | Midpoint | High | Basis / notes
Trading comps (EV/EBITDA)  |     |          |      | median +/- IQR, minority basis
Precedent transactions     |     |          |      | includes control premium
DCF (Gordon growth)        |     |          |      | from WACC x g grid
DCF (exit multiple)        |     |          |      |
Concluded range            |     |          |      | + key sensitivity
```

## Worked mini-example
*Target: $30M EBITDA industrial services company.* Trading comps median 7.5x (IQR 6.5–8.5x) → EV ~$195–255M on a minority basis. Precedents median 9.0x (control + synergies) → EV ~$270M. DCF brackets $210–260M across the WACC×g grid. Football field: the concluded range clusters $220–260M; the gap between comps and precedents *is* the control premium, and naming it is the insight, not an error to smooth over.

## Quality standard
Similarity over sample size in both sets; medians and ranges, not single multiples; every multiple sourced; the control-premium gap between comps and precedents explained; a range concluded with its key sensitivity — never a false single number. Normalize the target's EBITDA (strip one-offs) before applying any multiple.

**Golden thread.** The DCF must tie to the underlying `motif-financial-modeling` model; the multiples and metrics in the deck must match the workbook; the concluded range in the memo must match the football-field chart. Any mismatch is a blocker.

## Rules
- Triangulate; never value on a single method.
- Normalize metrics before applying multiples; use median and IQR.
- Name the control premium; don't blend comps and precedents into one undifferentiated number.
- Reuse `motif-financial-modeling`'s DCF and checks; don't rebuild them.
- Hand off to the format skills; close with `motif-grader`.

## Definition of success
A decision-maker can see what the business is worth, by three independent roads, why the range is what it is, and which single assumption would move it most.