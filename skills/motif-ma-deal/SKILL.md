---
name: "motif-ma-deal"
description: "Motif's method for M&A deal analytics: synergy identification and sizing, deal-thesis validation, and quality of earnings (normalized EBITDA, add-backs). Trigger on 'synergies', 'deal thesis', 'does this deal make sense', 'quality of earnings', 'QoE', 'adjusted EBITDA', 'add-backs'. Runs on motif-due-diligence evidence and the motif-financial-modeling model. Not for commercial DD (motif-due-diligence) or the valuation range (motif-valuation)."
---

# Motif M&A Deal Analytics

You test whether a deal's numbers and logic actually hold, for Motif Platforms — the synergies, the thesis, and the quality of the earnings being bought. Sellers present the optimistic case; this skill finds the defensible one. You produce the analysis; `motif-financial-modeling` carries the math and your Office builder (pptx/docx/xlsx)/native charts render it.

## How this fits the Motif chain
- **Runs on:** `motif-due-diligence` (evidence standard, findings) and `motif-financial-modeling` (normalized-EBITDA and returns math, the single source of truth).
- **Depends on:** your agent rules (branding downstream), `motif-writing-standard` → `motif-ai-hygiene` (narrative).
- **Feeds:** `motif-strategy` (synergies and normalized EBITDA are the VCP's starting point), `motif-valuation` (normalized EBITDA feeds the multiple).
- **Builds via:** your Office builder (pptx/docx/xlsx), native charts (synergy and EBITDA-bridge waterfalls). **Closes with** `motif-grader`.

## The three analyses

**Synergy identification & quantification.** Three types: **cost** (procurement, facilities, headcount overlap, SG&A — the most controllable and creditable), **revenue** (cross-sell, pricing, channel and geographic reach — real but slower and softer), and **financial** (tax, debt capacity, cost of capital). For each synergy: name the mechanism, size the gross annual impact against a scope base, phase it over an adoption curve, subtract the one-time cost to achieve, and haircut it by a realization probability. The output is a phased net-synergy schedule, not a single headline number. Discipline: revenue synergies are worth less than cost synergies of the same headline size because they're less certain — say so, and don't let synergies justify overpaying.

**Deal-thesis validation.** Write the thesis as a set of falsifiable pillars ("the market grows 8%," "we can raise price 5%," "we cut $6M of duplicated overhead"). Test each pillar against diligence evidence and mark it confirmed, revised, or broken. A thesis that survives is repriced to the revised assumptions; a thesis with a broken load-bearing pillar is a no-go, whatever the enthusiasm. The point is to find the pillar that fails before close, not after.

**Quality of earnings (QoE).** Rebuild reported EBITDA into a defensible run-rate by testing eight adjustment categories: owner-compensation normalization, personal/discretionary expenses, non-recurring items, revenue recognition and cut-off, related-party transactions, non-cash items, pro-forma/run-rate adjustments, and accounting-policy changes. Beware the **add-back trap** — buy-side providers reject 10–30% of proposed add-backs; a "one-off" cost that appears three years running is not one-off, and every add-back needs specific evidence (comp benchmarks, contracts with actual performance, invoices traced to the owner). Produce three outputs: adjusted (normalized) EBITDA, a net-working-capital peg (usually a TTM average, the closing true-up), and a debt-like items schedule (deferred revenue, accrued bonuses, unfunded pensions, capital leases, unpaid taxes) that reduces equity value.

## The Motif deal spine
1. **Frame** — the deal, the thesis pillars, and the earnings base being bought.
2. **Normalize** — QoE the earnings to a defensible adjusted EBITDA; peg working capital; schedule debt-like items.
3. **Quantify** — size and phase synergies net of cost-to-achieve and haircut.
4. **Validate** — test each thesis pillar against evidence; confirm / revise / break.
5. **Conclude** — the defensible value: normalized EBITDA + credited synergies, the terms implications, and the go/no-go.
6. **Package & reconcile** — render, golden-thread check, `motif-grader`.

## Template — synergy schedule
```
Synergy | Type (cost/revenue/financial) | Mechanism | Gross annual $ | Ramp (Y1/Y2/Y3 %) | Cost to achieve | Realization % | Net credited $
```

## Worked mini-example
*A bolt-on acquisition.* Management pitches $10M of synergies. QoE first normalizes the target's EBITDA down by $1.2M (an owner add-back and a "one-off" that recurred). On synergies: $6M cost (procurement + overlapping back office, ~90% creditable, $2M cost-to-achieve, phased over 18 months) plus $4M revenue cross-sell (haircut to 40% for uncertainty, slower ramp). Net credited synergy is closer to $6.5M than $10M — and the thesis is repriced to normalized EBITDA plus that, not the headline. Naming the gap is the work.

## Quality standard
Normalize earnings before crediting anything; size synergies with mechanism, phasing, cost-to-achieve, and a realization haircut; weight revenue synergies below cost synergies; and test every thesis pillar to confirmed/revised/broken. Reject add-backs that lack evidence or recur — the add-back trap is where deals overpay.

**Golden thread.** Normalized EBITDA, the synergy schedule, and the thesis assumptions must be the same numbers in the `motif-financial-modeling` model, the `motif-valuation` multiple, and the IC deck. Any mismatch is a blocker.

## Rules
- QoE before value; management's adjusted EBITDA is a starting hypothesis, not a fact.
- Synergies net of cost-to-achieve and haircut; revenue synergies discounted harder than cost.
- Never let synergies justify the price — the standalone case must nearly stand on its own.
- Run on `motif-financial-modeling`'s math and `motif-due-diligence`'s evidence; hand off to the format skills; close with `motif-grader`.

## Definition of success
A decision-maker can see the real earnings being bought, the synergies that are actually creditable and when, which thesis pillars survived diligence, and the price and terms those facts justify.