---
name: "motif-methods"
description: "The router and index for Motif Platforms' methodology skills: maps a client ask to the right analytical skill, picks the output surface (branded file vs Claude Docs/Sheets/Data), and sets the build path through your Office builder or your web builder and motif-grader. Use when an advisory request doesn't name a specific analysis, spans several (a full engagement, a board deck, an investment memo), or a term is ambiguous (which kind of 'positioning'?). Trigger on 'which skill should I use', 'help me scope this engagement', 'build the full analysis for this deal/company'. Not for doing the analysis itself."
---

# Motif Methods — the router

This is the index for Motif's methodology layer. It answers one question: *given what the client is asking, which Motif skill does the work, and how does its output reach a finished, on-brand, QA'd deliverable?* It routes and disambiguates; the named skill does the analysis.

## The three layers (how any Motif deliverable is built)
1. **Methodology (the "what")** — the analytical skills below produce the content.
2. **Format (the "how it looks")** — your Office builder (pptx/docx/xlsx), your web builder, with native charts and your image skill.
3. **Governance (the "is it good")** — your brand guide (the brand, applied by the format skills; your agent rules holds the footer helper and agent rules), `motif-writing-standard` → `motif-ai-hygiene` (voice), and `motif-grader` (which runs `motif-output-qa` inside) as the closing gate.

**Universal execution path:** methodology skill → structure the content → invoke the right format skill → close with `motif-grader` (run by an independent grader agent) → `motif-verifier` light check on the card. Never skip the gate; never re-implement branding inside a methodology skill.

## Output routing — which surface a deliverable lands on (added 11 Nov 2026, R1)

Pick the surface before the format skill:

| The work is | Surface | Built with |
|---|---|---|
| A client deliverable that must look exactly on-brand (board/IC deck, client report, model handed to a client) | Branded file: .pptx / .docx / .xlsx | your Office builder (for example the pptx, docx and xlsx skills) → `motif-grader` |
| A public or client web page, microsite, HTML artifact | Web | your web builder → `motif-grader` |
| Internal working writing: plan, brief, notes, spec, memo draft, meeting notes | Claude Doc (live, shareable; exports to Word or PDF) | Claude Docs; run `motif-grader` Docs mode before sharing outside Motif |
| An internal table, tracker, budget, pipeline or light model | Claude Sheet (exports to .xlsx) | Claude Sheets; Docs mode check before sharing |
| Numbers to watch over time: KPIs, pipeline, scorecards | Claude Data dashboard | Claude Data |
| A brainstorm, retro, process map or architecture sketch | Claude Whiteboard | Whiteboard |
| A deck for an internal discussion | Claude Slides or your Office builder (pptx/docx/xlsx) if it will go to a client later | either |

When unsure: if a client will receive the file, use the branded file path. The owner naming a
format (PowerPoint, Word, Excel, Google Docs) always wins.

## Model routing — the one place models are set
Build, grade and verify run on different models so no model scores its own work. `motif-grader` and `motif-verifier` read this table; change a model here and nowhere else.

| Role | Model | Runs as | When |
|---|---|---|---|
| Builder (methodology + format skills) | **Session model** — whatever the user selected. Never pin a model in a build skill. | The main session | Every build and update |
| Grader (`motif-grader`) | `sonnet` by default; **`opus` when the builder is Sonnet** (automatic flex) | Fresh `general-purpose` agent, one per grade | End of every build and update |
| Verifier light check (`motif-verifier` Mode 1) | `haiku` | Fresh `general-purpose` agent | Automatically, after every grade |
| Verifier deep review (`motif-verifier` Mode 2) | `sonnet` | Fresh `general-purpose` agent | On demand |

- Values are model **families** as the Agent tool's `model` field takes them (`opus`, `sonnet`, `haiku`, `fable`). Each resolves to whatever version of that family the platform currently serves; an exact version cannot be pinned here.
- **The grader flexes on its own:** it is never the builder's model family. The default grader is used unless it matches the builder, in which case the flex applies: Sonnet build → Opus grader; Opus, Haiku or Fable build → Sonnet grader. `pick_grader_model()` in `motif-grader` implements this; to change the default or a flex, edit this table and `GRADER_DEFAULT` / `GRADER_FLEX` together.
- The builder reads its own model from the session's model identifier. If it can't be identified, the default grader runs and the card says independence wasn't confirmed.
- If the Agent tool is missing or a model is refused, the skill runs inline and stamps its output as not independent. It never presents an inline result as independent.

## Routing table — ask → skill
| The client wants… | Route to |
|---|---|
| Corporate/business strategy, portfolio strategy, value creation plan (VCP), where-to-play/how-to-win, 100-day plan | `motif-strategy` |
| A financial model, 3-statement, DCF, LBO, forecast, scenario/sensitivity, budget-vs-actual | `motif-financial-modeling` |
| A company/asset valuation, trading comps, precedent transactions, football field | `motif-valuation` |
| Unit economics, CAC/LTV, contribution margin, cost structure, breakeven, ROI/payback | `motif-unit-economics` |
| Capital structure, capital allocation, working capital / cash conversion cycle, EBITDA→FCF bridge | `motif-capital` |
| Due diligence (commercial), customer concentration, red flags, go/no-go, data room | `motif-due-diligence` |
| Operational / tech-IP / regulatory / vendor diligence | `motif-dd-functional` |
| Synergies, deal-thesis validation, quality of earnings (QoE) | `motif-ma-deal` |
| Market sizing (TAM/SAM/SOM), market entry & feasibility, industry structure, segmentation, voice of customer, whitespace, supply-chain/distribution | `motif-market-research` |
| Competitor teardown, benchmarking, the competitive positioning map | `motif-market-competitors` |
| The recurring daily/weekly trend sweep | `trend-radar` |
| Go-to-market, product positioning & messaging, pricing, channels, account segmentation, territory, customer journey | `motif-gtm` |

## Single owner per capability (no capability lives in two skills)
| Capability | Sole owner | Others may reference it |
|---|---|---|
| Market sizing (TAM/SAM/SOM), segmentation, VoC, whitespace | `motif-market-research` | strategy, due-diligence, gtm |
| Competitor teardown + positioning map | `motif-market-competitors` | strategy, gtm, valuation |
| Integrated model, DCF, LBO, forecasting, scenario mechanics | `motif-financial-modeling` | valuation, capital, unit-economics, ma-deal |
| Market/EBITDA→FCF & returns bridge, capital structure/allocation | `motif-capital` | strategy (VCP), ma-deal, valuation |
| Normalized EBITDA / QoE, synergies, deal thesis | `motif-ma-deal` | due-diligence, valuation, strategy |
| DD process, red-flag thresholds, go/no-go | `motif-due-diligence` | dd-functional, ma-deal |
| Branding/visual system | your agent rules | all format skills |
| Voice / AI-hygiene | `motif-writing-standard` → `motif-ai-hygiene` | all methodology skills |
| Mechanical QA + scoring | `motif-output-qa` → `motif-grader` | all builds close here |
| Model routing (builder / grader / verifier) | `motif-methods` (this table) | `motif-grader`, `motif-verifier` |

## Disambiguation — words that mean different things
- **"Positioning"**: corporate/competitive *where-to-play/how-to-win* → `motif-strategy`; *product positioning & messaging* (Dunford) → `motif-gtm`; the 2×2 *positioning map* of rivals → `motif-market-competitors`.
- **"Trends"**: the standing daily/weekly radar → `trend-radar`; a one-off, decision-specific trend read → `motif-market-research`.
- **"Bridge"**: the VCP value-creation story → `motif-strategy`; the EBITDA→FCF / equity-value mechanics → `motif-capital`; the deal/synergy bridge → `motif-ma-deal`; all reconcile to the one `motif-financial-modeling` model.
- **"Segmentation"**: market/customer segmentation → `motif-market-research`; *account* segmentation & prioritization for selling → `motif-gtm`.

## Multi-skill engagements (chaining)
Real engagements chain several skills; the router names the sequence. Examples:
- **Buy-side deal:** `motif-market-research` (market read) → `motif-due-diligence` (commercial + `motif-dd-functional`) → `motif-ma-deal` (QoE, synergies, thesis) → `motif-valuation` → `motif-strategy` (VCP) → format + grader.
- **Growth engagement:** `motif-market-research` (sizing, segments, whitespace) → `motif-strategy` (where to play) → `motif-gtm` (positioning, pricing, channels) → `motif-unit-economics` (does it pay) → format + grader.
- **Board/IC deck:** the relevant analysis skills → your Office builder (pptx/docx/xlsx) → `motif-grader`.
When chaining, one number is one number across the chain (next section).

## Cross-material consistency — the golden thread (canonical)
This is the authoritative statement of the check each methodology skill also names locally. When an engagement produces more than one artifact — a deck, a model, a memo — the logic and the numbers must reconcile across all of them and back to their single source of truth: one market number (`motif-market-research`), one normalized EBITDA (`motif-ma-deal`/`motif-financial-modeling`), one bridge (`motif-capital`), one ICP/price (`motif-gtm`). A figure quantified once is the same figure everywhere it appears, owned by one named person, with no double-counting. Divergence between materials is a ship blocker, checked before `motif-grader` signs off, not a polish item.

## What this skill does not do
It does not perform analysis, branding, or QA — it points to the skill that owns each. If a request names a single clear analysis, skip the router and go straight to that skill; consult the router when the ask is broad, spans skills, or is ambiguous.
