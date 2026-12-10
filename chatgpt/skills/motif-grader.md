# Skill: motif-grader

**Use when:** The always-on assessment for every Motif deliverable. After any create or update of a deck, document, workbook or web page, an independent grader agent runs motif-output-qa and scores goal fit, structure, writing, data integrity and visual design into a 0-100 grade and ship/no-ship verdict. Also checks Claude Docs and Sheets text before sharing. Invoke after every build or with 'grade this'. Not for reviewing the grader itself (motif-verifier).

**Scripts:** motif_grade.py live in https://github.com/motifplatforms/motif-skills/tree/main/skills/motif-grader/scripts. Run them in ChatGPT's code tool after uploading them, or locally.

# motif-grader

The single scored assessment every Motif deliverable passes before it is
considered done. It answers two questions at once:

1. **Did it meet its stated goal?** The thing a mechanical check cannot judge:
   does the deliverable actually accomplish what it set out to do, for the
   audience it is for.
2. **Does it meet Motif's standards?** Both the mechanical standards (native
   objects, palette, Inter, template layouts, AI-hygiene) and the qualitative ones (structure,
   voice, data integrity, visual quality).

It returns one **scored rubric**: weighted dimensions, an overall 0-100 grade, a
ship / no-ship verdict, and a prioritized fix list.

---

## Relationship to motif-output-qa (no duplication)

The Grader is the combined front door, but it does **not** reimplement the
mechanical checks. It **calls** `motif-output-qa`'s `run_qa()` for the mechanical
dimension, so there is exactly one implementation of those checks. `run_qa`
stays independently callable ("QA this deck"); the Grader wraps it and adds the
qualitative layer on top. Mechanical result in, qualitative judgment added, one
grade out.

**The grader is the independent judge, and its verdict binds every builder** (Claude, ChatGPT or any other agent). Rules set 4 Dec 2026:

- No Motif deck, document or workbook is released, to the owner for sending or to anyone outside,
  until an independent grader returns ship-ready on the final file.
- The builder may not waive, downgrade or explain away a critical or major defect. The only
  routes past one are to fix it, or to get the owner's written decision recorded in the learnings file
  (for example a solicitation-mandated font, passed as `font_override`).
- Loop: grade, fix every critical and major item, re-grade with a fresh grader. After three
  failed rounds stop and give the owner the open defects instead of shipping.
- A file built by another agent is graded here the same way before it is used or sent on.

The mechanical result is a **blocker**, not just a weighted slice: if `run_qa`
returns FAIL (any critical or major mechanical defect, e.g. a chart shipped as
an image or an off-palette series), the deliverable is **not ship-ready** and the
overall grade is capped in the F band no matter how strong the content is. Good
writing never buys back a chart-as-image.

---

## Model routing: the builder never grades its own work

The deliverable is built on the session's model (whatever the user selected).
The grade is produced by a **separate grader agent on the grader model**, so the
model that wrote the deck is never the one that scores it. The models are set in
one place, the **Model routing** table in `motif-methods`; read it there. If it
cannot be read, use the defaults: grader `sonnet`, verifier light check `haiku`,
verifier deep review `sonnet`.

**The grader flexes automatically.** The grader is never the same model family
as the builder. Identify the builder model from the session's own model
identifier (the environment states it), then pick the grader with
`pick_grader_model(builder_model)` from `motif_grade.py`:

| Builder (session model) | Grader |
|---|---|
| Opus, Haiku, Fable, or anything not Sonnet | `sonnet` (the default) |
| Sonnet | `opus` (the flex) |

The rule underneath: use the routing table's default grader unless it is the
builder's family, in which case use that family's flex from `GRADER_FLEX`. If
the session model cannot be identified, use the default, record
`builder_model="unknown"`, and say in one line that independence could not be
confirmed. Do not ask the user which grader to use; this runs on its own.

**Recursion guard.** If your prompt begins with `MOTIF GRADER RUN`, you ARE the
grader agent: skip this section, do not dispatch again, and grade directly using
the rest of this skill.

**Dispatch (builder side).** Once the file is saved, launch the grader with the
Agent tool: `subagent_type: "general-purpose"`,
`model: <pick_grader_model(builder_model)>`,
`description: "Grade Motif deliverable"`. This dispatch is required by this
skill, so it counts as an explicit request to use a subagent. The agent starts
cold, so the prompt must carry everything it needs:

```
MOTIF GRADER RUN
You are the independent Motif grader. You did not build this deliverable.
Load the motif-grader and motif-output-qa skills and follow motif-grader exactly.
File(s): <absolute path(s) to the saved deliverable>
Stated goal: <goal, one line>
Audience: <audience>
Deliverable type: <deck | doc | sheet | web>
allow_images: <list, or none>
Sibling artifacts for the golden-thread check: <paths, or none>
Builder model: <the session model>
Grader model: <the model you were launched on>
Rules:
- Do not edit the deliverable. Read and score only.
- Save motif_ai_scan.py, motif_output_qa.py and motif_grade.py, run run_qa,
  assign the five qualitative scores against the anchors, call grade() with
  grader_model, builder_model and independent=True.
- Return: (1) the render() scorecard, (2) the card as JSON, (3) one line of
  evidence per dimension explaining its score.
```

Start a **fresh** grader agent for each grade, including re-grades after fixes.
Do not continue an earlier grader with SendMessage: a grader that remembers its
last score anchors on it.

**What the builder does with the result.** Show the scorecard, then apply the
fixes in this skill's Output format section. The builder fixes the file; the
grader only scores it.

**Fallback.** If the Agent tool is not available, or the grader model is
refused, grade inline in the current session and call `grade(...,
independent=False)`. The card is then stamped `SAME-MODEL GRADE - NOT
INDEPENDENT`. Say so to the user in one line. Never present an inline grade as
independent.

**Same family never ships silently.** If a card still comes back with the grader
and builder in the same family (a routing override, or a refused flex model),
`render()` marks it `[SAME MODEL FAMILY]` and the verifier light check treats
it as a rule error, which triggers a re-grade on the flex model.

---

## When this runs

- **Automatic (always).** At the end of every your Office builder (pptx/docx/xlsx), and your web builder build, and after any **update** to an
  existing Motif deliverable, dispatched to the grader agent as described above.
  This replaces the direct `motif-output-qa` call at the end of those chains: the
  Grader runs QA inside itself, so calling the Grader runs the gate too. After
  every grade, the `motif-verifier` **light check** runs automatically on the
  card (see Handing off to the Verifier).
- **On demand.** "Grade this deck", "score this against our standards", "how
  does this rate".

Save `motif_ai_scan.py`, `motif_output_qa.py`, and `motif_grade.py` in the
working directory before grading (the first two power the mechanical gate, the
third scores).

---

## The stated goal

Every grade is against a **stated goal**. Capture it at build start: what is this
deliverable for, and who is the audience. If the user gave a brief, that is the
goal. If they did not, infer it from the request, state the assumption in one
line, and grade against that. A deck that is beautiful and on-brand but answers
the wrong question fails `goal_fit`, and that is the point of grading against the
goal rather than the standards alone.

---

## The rubric

Six inputs. Five are qualitative sub-scores you assign, 0-5, using the anchors
below. The sixth is the mechanical gate from `run_qa` (a blocker, above).

| Dimension | Weight | 5 (excellent) | 3 (adequate) | 1 (poor) |
|-----------|--------|----------------|---------------|-----------|
| **Goal fit / brief adherence** | 30 | Fully accomplishes the stated goal for the intended audience; nothing important missing | Mostly, but a key point is thin or the audience fit is off | Answers the wrong question or misses the goal |
| **Structure & argument** | 20 | One clear recommendation, logical flow, explicit next steps | Flow is OK but the recommendation is buried or next steps are missing | No throughline; reader can't follow the argument |
| **Writing & voice** | 20 | Motif voice, specific, AI-hygiene detector clean (0 findings) | Readable but generic, or a few detector findings | Consultant-speak or AI-sounding; many detector findings |
| **Data integrity** | 20 | Every figure sourced or placeholdered, nothing fabricated, consistent across sibling artifacts, and every interpretation line about a client or audience cites an observed record or is labelled a hypothesis (A4) | Mostly sourced; a couple of unverified numbers | Fabricated or unsourced figures |
| **Visual / design quality** | 10 | Strong hierarchy and dominance; every slide and page is filled with substance; nothing overlaps or spills | Acceptable but cluttered, or thin pages that pass the minimum | Poor layout, empty space where content matters, overlapping or clipped text |
| **Mechanical standards** | gate | `run_qa` PASS | (no middle) | `run_qa` FAIL caps the grade at F |

**Look at the rendered pages.** Render the file (`soffice --headless --convert-to pdf`, then page
images) and view every page before scoring `visual`. Overlapping text, text spilling out of a card,
a line wrapping into the one below, or an empty panel is a blocker on par with a mechanical FAIL:
list it first in the fixes and mark the deliverable not ship-ready. `run_qa` reports
`content_fill` and `page_fill`; a slide or page under the minimum is already a mechanical FAIL, and
the fix you name must be substance (evidence, an example, a table, a figure, or a merge), never
larger type or padding.

Anchor `writing_voice` to the detector: run `motif_ai_scan.ai_writing_scan` on the
copy (motif-output-qa already does this on the finished file). A clean scan means
`writing_voice` is at least 4 unless the voice is flat; a scan with findings pulls
it toward 3 or below.

For a pure-text deliverable with no charts or design surface (a plain memo), score
`visual` as `"na"`; its weight redistributes across the other dimensions rather
than counting as zero.

Overall grade bands: A >= 90, B >= 80, C >= 70, D >= 60, F < 60. Ship-ready means
overall >= 70 **and** the mechanical gate passed.

## Claude Docs and Sheets mode (added Nov 2026, change register R2)

Internal working docs and trackers now live in Claude Docs and Sheets (see `motif-methods`
routing). Before one is shared beyond the owner, read its text through the Claude Docs connector,
run `ai_writing_scan(text)` on it, and report findings in the same card format with the
mechanical gate marked "n/a (live doc)". Grade goal fit, structure, writing and data integrity
as usual; skip visual design.

## Cross-material consistency (the golden thread)

When the deliverable is one of several in an engagement — a deck plus the model it draws from, plus a memo — grade it for consistency with its siblings, not only on its own. Before signing off, verify the numbers and the logic reconcile across every material and back to their single source of truth (see `motif-methods` for the canonical standard and the per-capability owners): one market number, one normalized EBITDA, one bridge, one ICP/price, each owned by one named person, with no double-counting. A material figure that disagrees between the deck and the model — a lever at +$4M in one and +$4.5M in the other — is a **blocker on par with a mechanical FAIL**: fold it into `data_integrity`, lead the fix list with it, and treat the deliverable as not ship-ready until it reconciles. This sharpens `data_integrity` to mean sourced *and* consistent across the engagement's materials; it does not change the rubric weights. For a standalone, single-artifact deliverable there is nothing to reconcile and this check is a no-op.

---

## How to run it

```python
from motif_output_qa import run_qa
from motif_grade import grade, render

# 1. mechanical gate (one implementation, in motif-output-qa)
qa = run_qa("Motif Platforms_Q2 board update_2026-09-06.pptx",
            allow_images=["cover_logo"])

# 2. qualitative sub-scores (your judgment, 0-5, anchors above)
qual = {"goal_fit": 4, "structure": 4, "writing_voice": 4,
        "data_integrity": 5, "visual": 4}   # "na" for a pure-text memo's visual

# 3. combine into one scored card (record who built and who graded)
#    builder side picked the grader with pick_grader_model("opus") -> "sonnet"
#    (a Sonnet build would have picked "opus")
card = grade(qa, qual,
             goal="Give the board a clear read on FY26 revenue trajectory",
             extra_fixes=["Sharpen the FY26 headline to a single claim"],
             grader_model="sonnet", builder_model="opus",
             independent=True)   # False only on the inline fallback
print(render(card))
```

Verified output on a passing deck: `84/100 (B) SHIP-READY`, with a
`Graded by: sonnet (independent agent); built by: opus` line. A Sonnet build
grades on Opus: `pick_grader_model("sonnet")` returns `"opus"`. On the same deck with
a gold (off-palette) chart series and otherwise perfect content: `55/100 (F)
NOT SHIP-READY`, with the mechanical fix listed first and a "Blocked" note, which
is the gate-as-blocker rule working.

---

## The scoring engine (tested, runnable)

The engine is `scripts/motif_grade.py` (`grade`, `render`, `pick_grader_model`). Run it with
`motif-output-qa/scripts` and `motif-ai-hygiene/scripts` on the
import path. Do not retype it.

---

## Output format

Deliver the rendered scorecard, then act on it. If the grade is **not ship-ready**,
fix the prioritized items (mechanical first, they are blockers), rebuild, and
re-grade until it is ship-ready. If it is ship-ready but below an A, note the
top one or two fixes that would raise it, so the user can decide whether to
invest.

Grade the goal honestly. A high grade on a deliverable that missed its brief is
worse than useless, because it tells the user the wrong thing. If `goal_fit` is
low, say so plainly and lead the fixes with it.

---

## Handing off to the Verifier

The Grader grades deliverables. `motif-verifier` grades the Grader, in two modes,
each on its own model from the `motif-methods` routing table:

- **Light check (automatic, verifier light-check model, default `haiku`).** After
  every grade, the builder dispatches the light check on the card JSON. It
  checks the card's internal consistency and arithmetic, not the deliverable's
  quality. If it returns `FLAG` on a rule or arithmetic error, re-run the grader
  (fresh agent). If it flags a judgment issue, show the flag to the user with the
  scorecard.
- **Deep review (on demand, verifier deep-review model, default `sonnet`).** Reviews
  calibration and coverage across grades and turns patterns into system
  improvements. Run it when a grade felt off, when several grades have built up,
  or when you want to improve the rubric or the skills.

Keep each grade's card JSON (save it in the working directory as
`<file stem>.grade.json`, not in the user's delivery folder) so the Verifier has
something to review.

---

## Notes

- One implementation of the mechanical checks: the Grader calls `run_qa`, it does
  not copy the checks. If motif-output-qa changes, the Grader inherits it.
- The rubric weights live in `motif_grade.py` (`WEIGHTS`). Changing them changes
  every future grade, so change them deliberately, and let `motif-verifier`
  recommend weight changes rather than tweaking them ad hoc.
- Grade updates too, not just new builds. When you revise an existing deliverable,
  re-grade the revised file so the score reflects what actually ships.
