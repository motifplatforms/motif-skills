# motif-skills

The skills Motif Platforms runs its consulting work on, for Claude and ChatGPT. Nineteen of them:
a writing standard and an AI-writing detector, a QA gate and an independent grader for every
deliverable, the analysis methods behind due diligence, valuation, modeling, go-to-market and
strategy work, and the routines that close out each project.

These are the working versions, used every day by Motif's own agents. Client names, internal
systems and personal details are stripped out, and a CI check keeps them out.

## Install

**Claude Code** (this repo is its own plugin marketplace):

```
/plugin marketplace add motifplatforms/motif-skills
/plugin install motif-skills@motif-skills
```

Or copy the folders under `skills/` into a project's `.claude/skills/`. In the Claude apps, build
one zip per skill with `python3 -I tools/package_skills.py` (writes `dist/`) and upload the ones
you want.

**ChatGPT:** paste `chatgpt/project-instructions.md` into a custom GPT's or Project's instructions
and attach `chatgpt/motif-skills-all.md` as a file. For one skill, attach
`chatgpt/skills/<skill>.md`. The ChatGPT files are built from `skills/` by
`tools/build_chatgpt.py` and checked in CI, so they always match.

## The skills

**Writing**

| Skill | What it does |
|---|---|
| motif-writing-standard | Tone, structure and content-type judgment for memos, decks, posts and emails |
| motif-ai-hygiene | Strips AI-writing patterns (em dashes, rule-of-three, contrast framing, banned words, softeners). Ships `motif_ai_scan.py`, a runnable detector with report, LinkedIn and email profiles |

**Quality and grading**

| Skill | What it does |
|---|---|
| motif-output-qa | Pre-delivery gate for .pptx, .docx, .xlsx and web files: hard-stops charts and tables shipped as images, checks chart colors and fonts inside the object, footers, filenames and AI writing |
| motif-grader | An independent grader scores goal fit, structure, writing, data integrity and visual design into a 0 to 100 grade and a ship or no-ship verdict. The builder may not waive its findings |
| motif-verifier | Checks the grader itself: calibration, recurring misses, and the skill edits that fix them |

**Analysis methods**

| Skill | What it does |
|---|---|
| motif-methods | Router: maps a client question to the right method and output |
| motif-due-diligence | DD operating model, commercial DD, customer concentration, red flags, go or no-go |
| motif-dd-functional | Operational, technology and IP, regulatory and vendor diligence |
| motif-ma-deal | Synergies, deal-thesis tests and quality of earnings |
| motif-valuation | Trading comps, precedent transactions, DCF and a football field |
| motif-financial-modeling | 3-statement, DCF and LBO models, forecasts, scenarios, budget vs actual |
| motif-unit-economics | CAC, LTV, payback, contribution margin, breakeven, initiative ROI |
| motif-capital | Capital structure and allocation, working capital, EBITDA to free cash flow |
| motif-gtm | GTM strategy, positioning and messaging, pricing, channels, account and territory planning |
| motif-market-research | Market sizing, entry and feasibility, industry structure, segmentation, whitespace |
| motif-market-competitors | Competitor teardown: positioning, pricing, features, messaging and gaps |
| motif-strategy | Portfolio and positioning strategy, value creation and 100-day plans |

**Operations**

| Skill | What it does |
|---|---|
| motif-learnings | Closes every project with 3 to 8 reusable lessons and the skill edits they imply |
| trend-radar | A scheduled weekday sweep of M&A, finance, AI and leadership news, each item sourced, with one post angle per topic, saved to Notion |

## Bring your own brand and voice

- **Brand.** The QA gate (`motif-output-qa`) checks Office files against Motif's own house brand
  as a worked example: the palette constants near the top of `motif_output_qa.py`, the deck
  template's layout names, and the footer standard in `motif_footer.py`. Replace those with your
  own tokens. Web files can be checked with `mode="client"`, which skips the brand checks.
- **Builders.** The analysis skills hand rendering to "your Office builder" and "your web
  builder". Anthropic's pptx, docx and xlsx skills work, as does your own.
- **Voice.** The writing skills read an optional `references/voice.md` for the author's voice.
  Write one from a few of your own posts and emails.

## How the public copy stays clean

- `tools/check_terms.py` fails CI on any client, personal or internal name. The blocked terms are
  stored only as SHA-256 hashes, so the list doesn't publish them. It also blocks 32-character
  page IDs and email addresses.
- `tools/build_chatgpt.py --check` fails CI when the ChatGPT files drift from the skills.

## Related

- [aspera-grader-kit](https://github.com/motifplatforms/aspera-grader-kit): grade the Office files agents produce
- [agents-that-do-real-work](https://github.com/motifplatforms/agents-that-do-real-work): contracts, handoffs and run receipts for agents in production
- [motif-company-360view](https://github.com/motifplatforms/motif-company-360view): 15 skills for 360-degree company research
- [Motif Insights](https://www.motifplatforms.com/insights?utm_source=github&utm_medium=repo&utm_campaign=motif-skills): how we build and grade agents for real knowledge work

## Work with Motif

Motif Platforms is an AI consultancy that works from strategy to implementation, and runs its own
operations on agents built with these skills.
See [the two ways to start](https://www.motifplatforms.com/agents?utm_source=github&utm_medium=repo&utm_campaign=motif-skills),
[book a 30-minute call](https://calendly.com/daljeet-saran?utm_source=github&utm_medium=repo&utm_campaign=motif-skills)
or see [client impact](https://www.motifplatforms.com/clientimpact?utm_source=github&utm_medium=repo&utm_campaign=motif-skills).

## License

MIT. See [LICENSE](LICENSE).
