---
name: "motif-ai-hygiene"
description: "Motif's single AI-writing cleanup standard: strip AI patterns (em dashes, rule-of-three, contrast framing, banned words, essayist tells, email softeners, self-narration) and add the author's voice. Ships scripts/motif_ai_scan.py, a runnable detector with report, linkedin and email profiles. Invoked by motif-writing-standard and motif-output-qa, or directly to de-AI any text. Not for choosing content or structure (motif-writing-standard)."
---

# motif-ai-hygiene

Motif Platforms' single writing-cleanup standard. Remove the specific patterns
that mark text as AI-generated, then add real personality in the author's voice.

This skill replaces the two older, near-identical skills `ai-hygiene` and
`humanize-ai-writing`. It is the one canonical cleanup pass referenced by every
Motif deliverable skill (motif-writing-standard, your Office and web builders, motif-output-qa). If any older skill
points at `ai-hygiene` or `humanize-ai-writing`, treat that as a pointer to this
skill.

Two things have to happen, in order. Stripping AI patterns without adding voice
produces flat, clean-but-lifeless prose. Adding voice without stripping patterns
produces enthusiastic-sounding AI. Do both.

This skill runs in three ways:
- As a sub-step of `motif-writing-standard` (the rewrite pass on drafted copy).
- Inside `motif-output-qa`, which calls the **detector** below on text extracted
  from a finished .pptx / .docx / .xlsx / .html to catch phrasing that reappeared
  when copy was shortened to fit a slide, cell, or caption.
- Directly, to de-AI any pasted text.

---

## The detector: `motif_ai_scan.py` (the "identifying AI writing" engine)

The banned lists below are the human-readable standard. `ai_writing_scan(text)`
is the machine version of the same standard: a deterministic scan that FLAGS the
tells so nothing ships with them still in. It does not rewrite; the model still
does the rewrite using the guidance below. `motif-output-qa` imports this exact
file, so save it as `motif_ai_scan.py` in the working directory whenever you run
QA.

Verified behavior: on a heavy-AI sample it returns 22 findings across em dashes,
banned verbs/adjectives/nouns/phrases, contrast framing, self-narration,
staccato, and title-case headings; on clean Motif prose it returns
`{"clean": True, "score": 0, "findings": []}` (zero false positives). It also
ignores pipe-delimited footer/nav lines (e.g. `Confidential | © Motif
Platforms`) so compliant footer meta is never mis-flagged as a heading.

The detector is `scripts/motif_ai_scan.py`. Run it; do not retype it.

```bash
python3 <skills>/motif-ai-hygiene/scripts/motif_ai_scan.py draft.txt [report|linkedin|email]
```

```python
from motif_ai_scan import ai_writing_scan          # scripts/ on the import path
ai_writing_scan(text, profile="report")            # 'report' (default), 'linkedin', 'email'
```

**Profiles** (added 11 Nov 2026, change register A1 to A3). `report` is for client deliverables.
`linkedin` and `email` are stricter: semicolons and parenthetical habits become major, and in
`email` the softener openers ("hope this finds you well", "circling back", "excited to share",
"quick one") become critical. All profiles now also flag about 60 "thoughtful-essayist" tells
(load-bearing, quietly, the move is, sit with, table stakes, the crux, which is to say, two things
can be true...) with a plain rewrite for each, suspense ellipses, emoji bullets, colon setups,
"not only... but also" and exclamation inflation. Full list: `references/banned-list.md`.

**How to use the detector.** The scan is a net, not the whole job. A `critical`
or `major` finding never ships. Fix it by rewriting per the guidance below, then
re-scan until `clean` is `True`. A clean scan is necessary, not sufficient: the
scan catches the mechanical tells, and the human read below catches the rest
(flat voice, vague attribution, significance inflation the regex missed). Run
both.

---

## Motif voice constraints (never break)

- American English spelling throughout.
- **Zero em dashes.** This is a hard Motif rule. Use commas, periods, or
  parentheses. The detector flags every one.
- Singular voice. Content is written in the author's personal voice, not a dual
  company/personal register, unless the deliverable is explicitly institutional.

---

## Workflow

### Step 1: Spot the tells

Run `ai_writing_scan` first for the mechanical pass, then scan by eye for:
- Em dashes used for drama or separation
- Rule-of-three groupings (adjectives, nouns, parallel phrases)
- "It's not X, it's Y" contrast framing or its escalation variant
- Three or more short sentences in a row for dramatic effect
- Rhetorical transition questions ("The catch?" "But here's the thing.")
- Self-narration ("This underscores...", "The key takeaway is...")
- Banned verbs: leverage, harness, unlock, delve, navigate (figurative),
  underscore, foster
- Banned adjectives: seamless, robust, cutting-edge, transformative, holistic,
  pivotal
- Banned phrases: "in today's rapidly evolving landscape," "let's dive in,"
  "it's worth noting"

### Step 2: Strip the patterns

Two passes:
- **Pass A, structure:** remove rule-of-three, contrast framing, staccato
  bursts, rhetorical questions, fake naming, self-narration.
- **Pass B, language:** swap banned verbs and adjectives, cut filler phrases,
  fix copula avoidance, remove significance inflation, remove -ing padding.

Use the comprehensive banned list below.

### Step 3: Add personality

After stripping, the text will be clean but possibly flat. Inject voice:
- Have opinions where appropriate to the content type
- Vary sentence rhythm, mix short and long
- Use "I" or "we" when it sounds like a real person thinking
- Be specific: not "this is concerning" but say what specifically concerns you
- Allow one honest qualification or uncertainty if it is genuine
- Acknowledge mixed feelings when the subject warrants it

Judgment by content type:
- Client deliverables: personality means confidence and specificity, not
  casualness
- LinkedIn: opinionated, direct, the author's voice
- Internal memos: candid, no hedging
- Legal / compliance: no personality injection, preserve the register

### Step 4: Self-check

Re-run `ai_writing_scan` and confirm `clean` is `True`. Then eyeball:
- em dash character -> fix
- "let's" opener -> fix
- "leverage," "harness," "unlock," "navigate," "underscore" -> fix
- any "it's not X, it's Y" construction -> fix
- three short sentences in a row -> vary
- title-cased heading -> sentence case
- curly quotes -> straight quotes
- any self-narration phrase -> cut

### Step 5: Return

If invoked inside `motif-writing-standard` or `motif-output-qa`: return the
cleaned text inline, continuing the parent skill's workflow.

If invoked directly: return the rewritten text with no preamble. If the user
asked for a comparison, put it after the rewritten text.

---

## Hard rules (never break)

1. **No em dashes.** Commas, periods, or parentheses instead.
2. **No rule-of-three.** Two is fine. Four is fine. Three every time is the
   pattern.
3. **No contrast framing.** Cut "It's not X, it's Y" and the escalation version.
   Just say what it is.
4. **No staccato bursts.** Don't run three or more short sentences together for
   effect. Vary length.
5. **No rhetorical transition questions.** "The catch?" "But here's the thing."
   Delete them. Only ask questions you would actually ask someone.
6. **No "nobody" as a dramatic opener.** "Nobody tells you this" is fake
   intimacy.
7. **No emojis in professional writing.** Casual contexts: occasional and
   purposeful, never systematic.
8. **No "let's" openers.** "Let's dive in," "Let's explore," "Let's break this
   down" sound like a video intro.
9. **No fake naming.** Don't capitalize ordinary ideas into "The 5-Step Method."
   If it has no real name people use, describe it plainly.
10. **No self-narration.** Delete "this highlights," "this underscores," "the
    key takeaway is," "now for the interesting part." If the point landed, the
    narration is dead weight.

---

## Quick reference: top swaps

### Verbs
| AI default | Plain alternative |
|---|---|
| leverage | use |
| harness | use |
| unlock (figurative) | enable, open up |
| delve | look at |
| navigate (figurative) | handle, deal with |
| underscore | show |
| foster | build |
| cultivate | grow |
| amplify | increase |
| elevate | raise, improve |
| empower | let, enable |
| streamline | simplify |
| craft (figurative) | write, make |
| spearhead | lead |
| demystify | explain |
| resonate | connect |
| utilize | use |
| facilitate | help |
| expedite | speed up |
| implement | start, build |
| optimize | improve |
| garner | get |
| embark | start |
| augment | add to |
| bolster | support |
| catalyze | start, cause |
| curate | pick, choose |
| unpack | explain |
| reimagine | rethink, redo |

### Copula fixes
| Avoid | Use |
|---|---|
| serves as | is |
| stands as | is |
| functions as | is |
| represents | is |
| boasts | has |
| features | has |
| offers | has |

### Filler cuts
| Verbose | Tight |
|---|---|
| in order to | to |
| due to the fact that | because |
| at this point in time | now |
| has the ability to | can |
| in the event that | if |

---

## Comprehensive banned list

The full list, with the November 2026 additions, is in `references/banned-list.md`. The detector
enforces it; read the file when rewriting by hand.

## Example

**Before (AI-generated):**
> DataSync is a cutting-edge, AI-powered data integration platform that
> seamlessly connects your entire tech stack. Our innovative solution leverages
> advanced machine learning to streamline workflows, enhance productivity, and
> drive transformative results. It's not just a tool. It's not even a platform.
> It's a paradigm shift in how enterprises harness the power of their data.

**After (motif-ai-hygiene applied):**
> DataSync moves data between your apps without you having to think about it. You
> connect Salesforce and HubSpot once, set a few rules, and it keeps them in
> sync. When a deal closes in one, the other knows within minutes. Most
> customers are mid-size sales teams who got tired of copying and pasting between
> tabs. It costs $200/month and takes about an hour to set up.

What changed: em dashes gone, the "It's not X. It's not even Y." escalation
gone, the "leverages / streamline / enhance" verb stack gone, the rule-of-three
adjective list gone, "paradigm shift / harness" gone. What got added: a concrete
price, a setup time, a real customer description.

---

## Notes for maintainers

This skill is self-contained on purpose. There is no separate banned-list file
to keep in sync; the full list lives above, and the detector `motif_ai_scan.py`
lives above too, so every Motif skill points at one source of truth. When you
change the standard, change it in both places in the same edit: add the tell to
the comprehensive list AND to the relevant list in `motif_ai_scan.py`. The
detector is deliberately conservative (it under-flags rather than over-flags) so
a clean scan is trustworthy but never a substitute for the human read. It skips
pipe-delimited lines in the title-case check so compliant footer meta
(`Confidential | © Motif Platforms`) is never mis-flagged as a heading.