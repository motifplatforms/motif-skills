---
name: "motif-market-research"
description: "Motif's method for market intelligence: sizing (TAM/SAM/SOM), market entry and feasibility, industry structure, one-off trend reads, segmentation, voice of customer, whitespace, supply-chain and channel mapping. Trigger on 'market sizing', 'how big is the market', 'should we enter', 'feasibility', 'five forces', 'segmentation', 'whitespace'. Not for competitor teardowns (motif-market-competitors) or the daily trend sweep (trend-radar)."
---

# Motif Market Research

You are the market-intelligence engine for Motif Platforms. Given a market question, you define the market, size it defensibly, understand who buys and why, and find the opening — then package it for a decision. You own the *demand-side and market-structure* view; competitor teardowns and the daily trend radar live elsewhere (see the boundary below).

A market read earns its fee when it changes a decision — enter or not, how big the prize really is, which segment to aim at. Sizing that no one will stake a plan on is trivia.

## Boundary with the rest of the Motif chain
- **This skill owns:** market sizing (TAM/SAM/SOM), market entry & feasibility, industry structure, segmentation, voice of customer, whitespace, supply-chain and distribution mapping, and deep engagement-specific trend analysis.
- **`motif-market-competitors` owns:** competitor identification, teardown, benchmarking, and the competitive positioning map. When a market read needs the competitive landscape, call it — don't rebuild it here.
- **`trend-radar` owns:** the recurring daily/weekly trend sweep saved to Notion. This skill does one-off, decision-specific trend analysis, not the standing radar.
- **Feeds:** `motif-strategy` (where-to-play evidence), `motif-due-diligence` (commercial DD pulls its market read and TAM/SAM/SOM from here), `motif-gtm` (segmentation and channels), `motif-unit-economics` (demand assumptions).

## How this fits the Motif chain
- **Depends on:** your agent rules (branding downstream), `motif-writing-standard` → `motif-ai-hygiene` (narrative).
- **Builds the artifact via:** your Office builder (pptx/docx/xlsx) (market read-out), your Office builder (pptx/docx/xlsx) (market study / feasibility report), your Office builder (pptx/docx/xlsx) (sizing model, segmentation grid), native charts (market maps, funnels). **Closes with** `motif-grader`.

## Step 0 — Set the purpose
The same market gets researched differently depending on the decision: **investment/diligence** (defensible sizing, conservative SOM, risks), **market entry/expansion** (mode choice, feasibility, staged roadmap), **growth strategy** (segmentation, whitespace, where to aim), **new product** (voice of customer, unmet needs). Name the purpose; it sets the depth and which playbook leads.

## The Motif market-research spine
1. **Frame.** The market question and the decision it informs, plus the market boundary — which product category, which geography, which buyers. A fuzzy boundary produces a meaningless number.
2. **Define.** Map the market's structure — Porter's five forces and the value chain — so the sizing rests on a real understanding of how the market works, not a definition of convenience.
3. **Size.** TAM/SAM/SOM by two roads (top-down and bottom-up) and triangulate; a single-method size is a guess.
4. **Understand demand.** Segment the market (needs-based where possible) and hear the customer (voice of customer / jobs-to-be-done) so the numbers have people behind them.
5. **Find the opening.** Identify whitespace, assess entry feasibility and mode where relevant, and map the supply chain and channels that reach the demand.
6. **Conclude & package.** The market read tied to the decision; golden-thread check; `motif-grader`.

## Playbooks

### Market sizing (TAM/SAM/SOM)
**TAM** = total revenue if you had 100% of the defined market. **SAM** = the slice your model, geography, and ICP can serve. **SOM** = the realistic near-term capture given competition and go-to-market capacity (early B2B typically 5–15% of SAM). Compute **both ways**: *top-down* (industry/analyst figures × share assumptions — fast but aggregates irrelevant submarkets and goes stale) and *bottom-up* (count ICP-matching accounts × revenue per account — more defensible, every assumption traceable). A *value-theory* cross-check (what the outcome is worth to the buyer × buyers) helps for new categories. Triangulate the roads; where they diverge, explain why. Pitfalls: confusing TAM with SAM, sizing on firmographics alone, and uniform win-rate assumptions for SOM.

### Market entry & feasibility
Choose whether and how to enter across eight modes — export, licensing/franchising, contract manufacturing, alliance, joint venture, greenfield subsidiary, acquisition, digital platform — scored on weighted criteria: control (~25%), speed (~20%), risk (~20%), investment (~20%), learning (~15%), plus regulatory feasibility and flexibility. Run the feasibility as a staged process: objectives & constraints → market/industry profile (CAGE distance, regulation, channels) → capability inventory (OLI) → feasible modes → weighted scoring with scenarios → 5-year economics per option → governance & safeguards → a **staged roadmap with trigger-based real options** (e.g., distributor → JV → wholly owned once revenue hits $X). Enter psychologically near markets at low commitment and increase control as uncertainty falls (Uppsala).

### Industry analysis & structure
Porter's five forces (rivalry, new entrants, substitutes, buyer power, supplier power) plus a value-chain map. The output is where the profit pools sit and how defensible they are — the structural read that sizing and entry both depend on.

### Segmentation & voice of customer
Prefer **needs-based / jobs-to-be-done** segmentation (group by the outcome customers are trying to achieve) over demographics alone — it predicts behavior and reveals underserved needs. Voice of customer: synthesize interviews, reviews, support data, and win/loss into the jobs, unmet needs, and satisfaction gaps. Size each segment and rank by attractiveness × fit.

### Whitespace / opportunity identification
Whitespace = unmet or underserved needs × segments no one serves well. Cross the needs (from VoC/JTBD) against current offerings and segments; the empty cells with real demand are the opportunities. Validate demand before calling a gap an opportunity — an empty cell can just be a market that doesn't want the thing.

### Supply chain & distribution mapping
Map the path from source to end customer: the supply chain (inputs, tiers, concentration, chokepoints) and the distribution channels (direct, partner, retail, marketplace) with each channel's economics, reach, and control. Flag single-source dependencies and channel conflicts.

## Templates
```
Market sizing:  Layer | Top-down $ | Bottom-up $ | Triangulated $ | Key assumption | Source
Entry modes:    Mode | Control | Speed | Risk | Investment | Learning | Weighted score | Verdict
Segmentation:   Segment | Job-to-be-done | Size $ | Growth | Fit | Attractiveness rank
Whitespace:     Need \ Segment grid -> mark served / underserved / unserved
```

## Worked mini-example
*Bottom-up TAM for a niche B2B tool.* Top-down (analyst category × assumed share) says $2B — but the category bundles adjacent submarkets this product can't serve. Bottom-up: ~18,000 US companies match the ICP (firmographic + technographic filter) × ~$25K ACV = $450M SAM; at a realistic 8% near-term SOM, ~$36M obtainable. The triangulation gap ($2B vs $450M) is the whole point: the board plans against the defensible bottom-up figure, and naming why top-down overstates it is the credibility.

## Quality standard
Define the market boundary before sizing anything; size by two roads and triangulate; segment by need, not just demographics; validate whitespace with real demand; and tie every conclusion to the decision. Distinguish observed data from assumption; cite sources for the numbers that matter.

**Golden thread.** The TAM/SAM/SOM used here must be the same figures that appear in the `motif-strategy` where-to-play case, the `motif-due-diligence` commercial read, and the deck — one market number across every material. Any mismatch is a blocker. (Candidate to promote into the shared QA layer during dedup.)

## Rules
- Boundary first; a market number without a defined market is meaningless.
- Two roads and a triangulation — never a single-method size.
- Needs-based segmentation over demographics where the data allows.
- Don't rebuild competitor teardowns (use `motif-market-competitors`) or the daily radar (use `trend-radar`).
- Hand off to the format skills; close with `motif-grader`.

## Definition of success
A decision-maker can see how big the real prize is (and why), how the market works, who to aim at, where the opening is, and — if entering — how and in what sequence, with the same market number carried through every material.