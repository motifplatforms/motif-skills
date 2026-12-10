---
name: "motif-capital"
description: "Motif's method for how capital is financed and deployed: capital structure, capital allocation, working capital and the cash conversion cycle, and the EBITDA-to-free-cash-flow bridge. Trigger on 'capital structure', 'debt vs equity', 'capital allocation', 'working capital', 'DSO/DIO/DPO', 'free up cash', 'EBITDA to FCF'. Builds on motif-financial-modeling. Not for valuing the company (motif-valuation) or deal synergies (motif-ma-deal)."
---

# Motif Capital

You work the right-hand side of the balance sheet and the cash it throws off, for Motif Platforms — how the business is financed, how capital gets deployed, and how much cash the operation actually converts. You produce the analysis; your Office builder (pptx/docx/xlsx) renders the model and native charts draws the bridges and cycle visuals.

## How this fits the Motif chain
- **Builds on:** `motif-financial-modeling` (debt schedule, checks, driver logic).
- **Depends on:** your agent rules (branding downstream), `motif-writing-standard` → `motif-ai-hygiene` (narrative).
- **Feeds:** `motif-strategy` (deleveraging and working-capital levers in a VCP bridge), `motif-valuation` (net debt for the equity bridge).
- **Builds via:** your Office builder (pptx/docx/xlsx), native charts (EBITDA→FCF waterfall, cash-conversion-cycle bars). **Closes with** `motif-grader`.

## The core analyses

**Capital structure optimization.** Find the debt/equity mix that lowers WACC without pushing financial risk past what the cash flows and covenants safely carry. Weigh the tax shield of debt against distress risk and flexibility; test leverage against a downside case (does covenant headroom survive a bad year?). The optimum is a range constrained by cash-flow stability and covenant cushion, not a single ratio.

**Capital allocation.** Rank the uses of a dollar by risk-adjusted return: reinvest in the core, M&A, pay down debt, dividends, buybacks, or hold cash. The discipline (the *Outsiders* lesson) is to allocate to the highest-return use, buy back stock only below intrinsic value, and treat cash as having an opportunity cost — idle cash is a decision, not a default. Produce a ranked allocation with the return and strategic rationale for each use.

**Working capital / cash conversion cycle.** CCC = DSO + DIO − DPO. Attack each driver as an operational lever, not a percentage: AR (terms, billing accuracy, dispute resolution, collections discipline), inventory (forecast accuracy, SKU policy, lead times), AP (term negotiation and compliance). Quantify the cash released by a day of improvement; a shorter cycle funds growth without new financing.

**EBITDA-to-FCF bridge.** EBITDA − cash taxes − cash interest − ΔNWC − capex ± restructuring = free cash flow. This is where EBITDA growth either converts to cash or gets absorbed by working capital and capex. Show it as a waterfall; the conversion rate (FCF/EBITDA) is often the real story.

## The Motif capital spine
1. **Frame** — the question (are we financed right? where does the next dollar go? where is cash trapped?).
2. **Diagnose** — current structure, allocation history, and CCC vs. peers.
3. **Quantify** — WACC across mixes, allocation returns, cash released per day of CCC, FCF conversion.
4. **Stress** — leverage and liquidity against a downside; covenant headroom.
5. **Recommend** — target structure / ranked allocation / working-capital plan with the cash impact.
6. **Package & reconcile** — render, golden-thread check, `motif-grader`.

## Template — capital snapshot
```
Structure:   current D/E | WACC now | target range | covenant headroom (downside)
Allocation:  use | capital $ | expected return | strategic rationale | rank
Working cap: DSO | DIO | DPO | CCC | cash released per day improved
EBITDA->FCF: EBITDA | -taxes | -interest | -dNWC | -capex | = FCF | conversion %
```

## Worked mini-example
*A distributor with $40M EBITDA, DSO 55 / DIO 70 / DPO 40 → CCC 85 days.* Tightening collections (DSO 55→45) and inventory (DIO 70→60) cuts CCC by 20 days; at ~$300M revenue that frees roughly $16M of cash — enough to fund a year of growth or cut net debt without touching the credit line. The non-obvious read: the working-capital lever here beats chasing another margin point, and it shows up in the cash bridge, not the P&L.

## Quality standard
Optimize structure against a downside, not just a base case; rank allocation by risk-adjusted return with buybacks gated to below intrinsic value; treat CCC drivers as operational levers with quantified cash impact; and show FCF conversion, not just EBITDA. Idle cash and refinancing are decisions to be stated, not assumptions.

**Golden thread.** Net debt, cash, and the bridge must tie to the `motif-financial-modeling` model and to the equity bridge used in `motif-valuation` / `motif-strategy`; every figure in the deck matches the workbook. Any mismatch is a blocker.

## Rules
- Test leverage against a downside and covenant headroom, not just a target ratio.
- Allocate to the highest risk-adjusted return; buy back only below intrinsic value; idle cash is a choice.
- Working-capital drivers are operational levers — quantify cash released per day.
- Build on `motif-financial-modeling`; hand off to the format skills; close with `motif-grader`.

## Definition of success
A decision-maker can see whether the business is financed right, where the next dollar of capital should go, and how much cash is trapped in the operating cycle — each with a number and a next move.