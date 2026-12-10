---
name: "motif-unit-economics"
description: "Motif's method for whether the economics work: CAC, LTV, payback, contribution margin, cost structure and cost-out, breakeven, ROI on an initiative, Rule of 40. Trigger on 'unit economics', 'LTV to CAC', 'contribution margin', 'where can we take cost out', 'breakeven', 'what's the ROI', 'payback'. Builds on motif-financial-modeling. Not for company valuation (motif-valuation) or capital structure (motif-capital)."
---

# Motif Unit Economics

You test whether the economics actually work for Motif Platforms — per unit, per customer, per initiative. Growth on broken unit economics destroys value faster; this skill finds out before capital commits. You produce the analysis; your Office builder (pptx/docx/xlsx) renders the model and native charts draws the breakeven and cost visuals.

## How this fits the Motif chain
- **Builds on:** `motif-financial-modeling` (standards, checks, driver-based logic).
- **Depends on:** your agent rules (branding downstream), `motif-writing-standard` → `motif-ai-hygiene` (narrative).
- **Feeds:** `motif-strategy` (unit economics gate a VCP's revenue levers), `motif-gtm` (CAC/payback shape channel and pricing choices).
- **Builds via:** your Office builder (pptx/docx/xlsx), native charts (breakeven chart, cost waterfall, cohort curves). **Closes with** `motif-grader`.

## The core analyses

**Unit economics.** Define the unit (customer, order, seat, job). Contribution margin = unit revenue − unit variable cost. For recurring/subscription models: CAC (fully-loaded sales & marketing to acquire a customer), LTV (gross margin × average lifetime, discounted), the **LTV:CAC ratio** (roughly 3:1 is the health benchmark — much higher can mean underinvestment in growth), and **CAC payback** (months of contribution margin to recover CAC; under ~12 months is strong). For consumption models, use cohort retention and net revenue retention. The **Rule of 40** (growth % + profit margin % ≥ 40) sanity-checks growth-stage names.

**Cost structure analysis & optimization.** Split costs into fixed vs. variable and direct vs. overhead; compute the contribution margin and operating leverage. Find where cost can come out without breaking the business — procurement (rate), cost-to-serve (usage), and structural (step changes with explicit decision dates and stabilization periods). Distinguish savings that fall to EBITDA from capacity merely freed.

**Breakeven.** Breakeven volume = fixed costs ÷ contribution margin per unit; breakeven revenue = fixed costs ÷ contribution-margin ratio. Show the margin of safety against current or forecast volume.

**ROI & payback (initiatives).** ROI = (gain − cost) ÷ cost; payback period = time to recover the outlay from incremental cash flow. For anything beyond a year, prefer a discounted view (NPV/IRR from `motif-financial-modeling`) — simple payback ignores the time value of money and everything after payback.

## The Motif unit-economics spine
1. **Frame** — the unit and the decision (fund this channel? cut this cost? launch at this price?).
2. **Decompose** — revenue and cost to the unit level; fixed vs. variable; fully-loaded CAC.
3. **Compute** — contribution margin, LTV:CAC, payback, breakeven, ROI as the case needs.
4. **Benchmark** — against the health thresholds (3:1, ~12-month payback, Rule of 40) and against the client's own history.
5. **Recommend** — fund / fix / hold, with the specific lever and its dollar impact.
6. **Package & reconcile** — render, golden-thread check, `motif-grader`.

## Template — unit economics summary
```
Unit: [customer/order/seat]
Unit revenue | Unit variable cost | Contribution margin | CM %
CAC (fully loaded) | LTV | LTV:CAC | CAC payback (months)
Fixed costs | Breakeven volume | Breakeven revenue | Margin of safety
Verdict: fund / fix / hold  +  primary lever  +  $ impact
```

## Worked mini-example
*A subscription line: $1,200 ARR/customer, 80% gross margin, $900 fully-loaded CAC, ~4-year average life.* Contribution ≈ $960/yr; LTV ≈ $3,840; LTV:CAC ≈ 4.3:1 (healthy, arguably underinvested in growth); CAC payback ≈ 11 months (strong). The non-obvious read: the economics support *more* acquisition spend, not less — the constraint is retention, so a point of churn reduction outvalues a point of CAC reduction.

## Quality standard
Define the unit explicitly; load CAC fully (not just paid media); use gross-margin-based LTV, not revenue; benchmark against real thresholds and the client's own history; and for multi-year decisions, discount rather than trusting simple payback. Separate EBITDA savings from freed capacity in cost work.

**Golden thread.** Unit-economics figures must tie to the `motif-financial-modeling` model and match every number carried into the deck or memo. Any mismatch is a blocker.

## Rules
- Fully-loaded CAC; gross-margin LTV; median cohort behavior, not best-case.
- Benchmark, don't assert; name the binding constraint (usually retention or CAC, rarely both).
- Discount multi-year ROI; simple payback is a screen, not a verdict.
- Build on `motif-financial-modeling`; hand off to the format skills; close with `motif-grader`.

## Definition of success
A decision-maker can see whether the unit, the customer, or the initiative pays for itself, by how much, and which single lever changes the answer most.