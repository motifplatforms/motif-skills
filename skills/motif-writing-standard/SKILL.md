---
name: "motif-writing-standard"
description: "Apply Motif's writing standard to any content — deliverables, client memos, slide decks, LinkedIn posts, internal reviews, emails. Use whenever asked to write, edit, rewrite, review, polish, or improve writing in a Motif context, or to \"clean this up,\" \"make this sharper,\" \"edit for the author's voice,\" \"review this draft,\" or \"tighten this.\" Always invokes motif-ai-hygiene as a mandatory sub-step. Not for brand visuals (your brand guide) or the mechanical AI scan alone (motif-ai-hygiene)."
---

# Motif Writing Standard

The Motif writing standard applies to all written output: client deliverables, memos,
LinkedIn posts, slide decks, reviews, and emails. The goal is clear, direct, action-
oriented writing that sounds like a sharp person wrote it, not a committee, not a
consultant template, and not an LLM.

This skill always invokes `motif-ai-hygiene` as a sub-step (Step 3 below). That skill
handles AI-pattern removal and ships a runnable detector (`motif_ai_scan.py`). This
skill handles everything else. (`motif-ai-hygiene` is the merged replacement for the
retired `ai-hygiene` and `humanize-ai-writing` skills.)

---

## Content type guide

Before editing, identify the content type. Rules apply with judgment:

| Type | Active voice | Jargon | Placeholders | Personality |
|---|---|---|---|---|
| Client deliverable | Required | Industry terms OK; consultant-speak cut | Yes, bracketed | Measured, confident, not casual |
| Executive memo | Required | Precise terms OK | Yes, bracketed | Direct, no filler |
| LinkedIn post | Required | Minimal | Rarely needed | the author's voice, opinionated, specific |
| Internal review | Required | Internal shorthand OK | Yes, bracketed | Candid |
| Legal / compliance | Passive voice allowed | Technical terms required | Only where genuinely unknown | Neutral |
| Technical section | Required | Domain terms required | Yes, bracketed | Precise |

When in doubt: active voice, plain words, clear action.

---

## Workflow

### Step 1: Read and orient

Read the full input. Before editing:
- Identify content type (use the table above)
- Note the audience (client exec, internal team, LinkedIn, etc.)
- Spot the main argument or recommendation. If there isn't one, flag it
- Check whether next steps are present at the end

If the user has given voice, audience, length, or format instructions, those take
precedence over defaults in this skill.

### Step 2: Apply Motif writing rules

Run the input through the rules in this file. Two passes:
- **Pass 1, Structure:** Active voice, action orientation, next steps, jargon audit
- **Pass 2, Language:** Cut consultant-speak, tighten sentences, remove filler
- **Evidence bar for interpretation (added Nov 2026, A4):** numbers need a source, and so does
  every "so what". A line about what a client, buyer, audience or Motif's own business believes,
  wants or does must cite an observed record (email, transcript, deck, back-office record), or be
  labelled a hypothesis ("Hypothesis: ..."), or be cut. Watch for "every time you...",
  "your audience always...", "the objection you get is...". Hand over the fact and let the
  reader draw the line: "Both labs shipped real-time voice yesterday. If typing is a barrier in
  your workshops, worth testing live."

### Step 3: Invoke motif-ai-hygiene (mandatory)

Invoke the `motif-ai-hygiene` skill and apply it as a third pass. This handles AI-pattern
removal: em dashes, rule-of-three, contrast framing, banned word lists, and personality
injection. Always run this pass regardless of whether the input appears AI-generated. The
full banned list lives inside motif-ai-hygiene itself (no separate reference file), and it
ships a runnable detector (`motif_ai_scan.py`) that flags the tells deterministically. When
the content is going into a .pptx / .docx / .xlsx / web file, motif-output-qa re-runs that
detector automatically on the finished file, so a tell that reappears when copy is
shortened to fit is caught at the gate.

### Step 4: Insert placeholders

Where information is missing that the reader needs (a specific number, a named owner,
a deadline, a data point), insert a bracketed placeholder rather than leaving the gap
invisible or filling it with vague language.

Format: `[Placeholder: brief description of what goes here]`

Examples:
- `[Placeholder: insert Q2 revenue figure]`
- `[Placeholder: name accountable owner]`
- `[Placeholder: confirm timeline with client]`

Do not invent specifics. Do not write vague stand-ins like "significant growth" when a
number is missing. Surface the gap.

### Step 5: Self-check

Before delivering, verify:
- [ ] Every sentence has a clear subject acting (unless legal/compliance exception)
- [ ] No consultant-speak (see cut list below)
- [ ] Industry terms kept where they add precision
- [ ] Next steps present, or placeholder inserted if missing
- [ ] motif-ai-hygiene pass complete (no em dashes, no rule-of-three, no AI phrases)
- [ ] No sentence starts with "It is" when a real subject exists
- [ ] No passive constructions where agent is known ("was decided" becomes "the team decided")

### Step 6: Deliver

Return the edited content. No preamble. If placeholders were inserted, add a short
note at the end listing them so the user can action them:

> **Placeholders to fill:** [list]

If the content type triggered specific judgment calls (e.g., passive voice kept in a
compliance section), note those briefly.

---

## Active voice rules

**Default: active voice always.**

Active voice = subject, verb, object. The person or thing doing the action comes first.

| Passive (avoid) | Active (use) |
|---|---|
| The analysis was completed by the team | The team completed the analysis |
| It was decided that the project would be paused | We paused the project |
| Recommendations were provided | We recommend |
| Findings were presented to the client | We presented findings to the client |
| The model was built using historical data | We built the model on historical data |

**When passive voice is acceptable:**
- Legal and compliance language where the agent is genuinely unknown or irrelevant
- Technical documentation where the process matters more than who did it
- When the object is more important than the subject and active construction is awkward

Even in these cases, prefer active if it reads naturally.

---

## Action orientation

Every output should answer: *what happens next, and who does it?*

**Endings:** Outputs must end with a clear next step, recommendation, or call to action.
If the information needed to write one isn't available, insert:
`[Placeholder: specify next step and owner]`

**Sentence-level:** Lead with the action unless context is required for the reader to
understand the action. Context comes first only when the reader would be confused without
it.

| Context-first (OK) | Action-first (better when context is clear) |
|---|---|
| Given the drop in retention, we should revisit pricing | Revisit pricing; retention dropped 12% in Q3 |
| Following the client meeting, we updated the model | We updated the model after the client meeting |

**Recommendations:** State them directly. "We recommend X" not "it may be worth
considering whether X could be an option."

---

## Consultant-speak: cut list

These words signal effort over substance. Cut them regardless of content type. This is
the consultant-speak layer; the full AI-pattern banned list lives in `motif-ai-hygiene`
(some entries overlap, which is fine, that skill is the single source for AI tells).

**Verbs to replace:**
- leverage becomes use
- harness becomes use
- unlock (figurative) becomes enable or open up
- operationalize becomes run, implement, put into practice
- ideate becomes plan, think through
- socialize (an idea) becomes share, discuss
- double-click (figurative) becomes look closer at, dig into
- pressure-test becomes test, challenge
- right-size becomes adjust, cut, resize
- action (as a verb) becomes do, handle, complete
- circle back becomes follow up
- loop in becomes include, tell
- take offline becomes discuss separately
- move the needle becomes make progress, improve
- boil the ocean becomes try to do too much
- peel back the onion becomes look more closely

**Nouns and phrases to cut:**
- value-add becomes value, benefit (or just say what it is)
- low-hanging fruit becomes quick wins, easy steps
- synergies becomes be specific about what combines and why
- north star becomes goal, direction
- guardrails becomes limits, boundaries, constraints
- bandwidth (figurative) becomes time, capacity
- cadence becomes schedule, frequency, rhythm
- deep dive becomes analysis, detailed look
- ecosystem (figurative) becomes market, network, group; be specific
- pain point becomes problem, issue
- paradigm shift becomes major change, or just say what changed
- best-in-class becomes be specific about what's better and why
- world-class becomes same
- robust (when vague) becomes be specific
- seamless becomes be specific about what makes it smooth
- end-to-end becomes be specific about scope
- at the end of the day becomes cut entirely
- going forward becomes cut or say "from now on"
- in terms of becomes cut; restructure the sentence
- it is what it is becomes cut entirely

For the full AI-pattern banned list, see the `motif-ai-hygiene` skill (the list is
inlined there, alongside the `motif_ai_scan.py` detector).

---

## Jargon rules

**Keep industry-specific terms.** They are precise and your audience knows them. Do not
replace them with plain-language approximations that lose meaning.

Examples of terms to keep:
- Finance: EBITDA, IRR, MOIC, carried interest, dry powder, vintage, NAV, LBO, cap table
- Information services: AUM, data licensing, API-first, normalized data, alternative data
- Consulting / M&A: due diligence, carve-out, synergy realization (when specific), CAGR
- Life sciences: endpoint, regulatory pathway, Phase II, HEOR
- Tech: API, SaaS, churn rate, ARR, latency

**Cut jargon that obscures rather than specifies.** If a term could be replaced by a
plainer word with no loss of meaning to the audience, replace it. The test: would a
sharp peer in the industry know exactly what you mean, or would they have to guess?

---

## Sentence-level rules

- **No throat-clearing openers.** Cut "It is important to note that," "It goes without
  saying," "As we all know," "It should be mentioned that."
- **No hedging chains.** One qualifier per claim. "The data may suggest" is fine. "The
  data could potentially possibly suggest" is not.
- **No synonym cycling.** Pick one name for a thing and use it throughout.
- **No false ranges.** "From junior analysts to C-suite executives" is filler unless the
  range actually matters to the point.
- **No significance inflation.** Don't announce that something matters; explain why it
  does with specifics.
- **Short sentences for impact, long sentences for explanation.** Vary. Three short
  sentences in a row signals AI or drama-writing, not clear thinking.

---

## Format rules

- **Sentence case for headings.** "Key findings from the analysis" not "Key Findings From
  The Analysis."
- **Bold sparingly.** Bold one or two things per section at most. Bold everything = bold
  nothing.
- **No emojis** in deliverables, memos, or decks. LinkedIn: occasional and purposeful
  only.
- **Straight quotes.** Use `"like this"` not curly quotes.
- **No em dashes.** Use commas, periods, or parentheses. (Handled in motif-ai-hygiene pass.)

---

## Examples

### Before (consultant draft):
> Leveraging our deep expertise across the value chain, we have developed a holistic,
> end-to-end framework that will enable stakeholders to operationalize synergies and
> unlock transformative value going forward. This underscores our commitment to driving
> best-in-class outcomes for our clients.

### After (Motif standard):
> We built a structured approach covering sourcing through integration. It gives the
> deal team a clear path to realizing the $40M in identified cost savings within 18
> months of close.
> [Placeholder: confirm $40M figure and 18-month timeline with deal lead before sending]

---

## Reference files

- `references/voice.md` (when present) — the author's voice and thought guide, built from
  his own writing (change register V1). Read it before drafting anything sent in his name.
- `motif-ai-hygiene` skill — Always invoke for the AI-hygiene pass (Step 3). This is the
  merged replacement for the retired `ai-hygiene` and `humanize-ai-writing` skills; it
  keeps the banned list in `references/banned-list.md` and ships `scripts/motif_ai_scan.py`
  (profiles: report, linkedin, email).