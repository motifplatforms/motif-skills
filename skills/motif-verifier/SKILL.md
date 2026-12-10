---
name: "motif-verifier"
description: "Checks the Motif Grader on its own models. A light check runs automatically after every motif-grader card; a deep review runs on demand for calibration, patterns and skill edits. Invoke with 'verify the grade', 'run the verifier' or 'improve the Motif system'. Not for grading a deliverable (motif-grader)."
---

# motif-verifier

The Grader grades deliverables. The Verifier grades the Grader, and turns what it
learns into improvements to the system. It closes the loop: without it, the
rubric never gets better and the same weaknesses recur build after build.

It runs in two modes. Each runs as its **own agent on its own model**, set in
the **Model routing** table in `motif-methods` (defaults: light check `haiku`,
deep review `sonnet`). Neither runs in the builder's context, and each uses the
model the routing table names, not the builder's model.

| Mode | When | Model (default) | Scope |
|------|------|-----------------|-------|
| **Light check** | Automatically, after every grade | `haiku` | One card: is it internally consistent and arithmetically right? |
| **Deep review** | On demand ("verify the grade", "run the verifier", "improve the Motif system") | `sonnet` | Calibration, coverage, patterns across grades, system improvements |

The light check exists to catch a broken card cheaply on every build. It does
not judge whether the deliverable is good; that needs the stronger model in the
deep review. Do not stretch the light check into a calibration review.

**Recursion guard.** If your prompt begins with `MOTIF VERIFIER LIGHT CHECK` or
`MOTIF VERIFIER DEEP REVIEW`, you ARE that agent: do not dispatch again; do the
mode's work directly.

**Fallback.** If the Agent tool is not available or the model is refused, run the
mode inline and begin its output with `SAME-SESSION VERIFICATION - NOT
INDEPENDENT`.

---

## Mode 1: Light check (automatic)

**Dispatch (builder side).** Right after the grader returns, launch with the Agent
tool: `subagent_type: "general-purpose"`, `model: <light-check model>`,
`description: "Light-check Motif grade"`. Prompt:

```
MOTIF VERIFIER LIGHT CHECK
Load the motif-verifier skill and run Mode 1 only.
Card JSON: <the card JSON from the grader>
Grader evidence lines: <the one-line-per-dimension evidence from the grader>
Return the light-check block. Do not open or edit the deliverable.
```

**What the light-check agent does.**

1. Save `motif_verify_card.py` (below) and run `verify_card(card)`. This settles
   every rule question: rubric arithmetic, band, ship rule, the F-cap on a
   failed gate, a PASS gate that lists blocking defects, a missing goal, a low
   score with no fix, the independence stamp, and a grader in the builder's
   own model family (which should have flexed).
2. Then make two narrow judgment checks with the evidence lines:
   - Does each dimension's evidence line support its score against the rubric
     anchors in `motif-grader`? (A 5 on `goal_fit` whose evidence names a gap
     is a flag.)
   - Is the fix list in the right order: mechanical blockers first, then the
     fix for the lowest-scoring dimension with the most weight?
3. Return this block and nothing else:

```
VERIFIER LIGHT CHECK: <PASS | FLAG>
Rule errors: <list or none>
Judgment flags: <list or none>
Action: <none | re-grade with a fresh grader agent | show flags with the scorecard>
```

**What the builder does with it.** On a rule error, re-grade with a fresh grader
agent (at most twice; if it still fails, show both cards and the flags to the
user). On judgment flags only, show them under the scorecard. On PASS, add one
line under the scorecard: `Verifier light check: PASS (<model>)`.

```python
"""
motif_verify_card.py — deterministic part of the Verifier light check.
Re-derives everything on a motif-grader card that follows from rules, so the
light-check model spends its judgment only on what rules can't settle.
"""

SEV_BLOCKING = {"critical", "major"}


def _band(score):
    if score >= 90: return "A"
    if score >= 80: return "B"
    if score >= 70: return "C"
    if score >= 60: return "D"
    return "F"


def verify_card(card):
    rule_errors, judgment_flags = [], []
    rows = card.get("dimensions", [])
    if len(rows) != 5:
        rule_errors.append(f"expected 5 dimensions, found {len(rows)}")

    active = [(r, float(str(r["score"]).split("/")[0]))
              for r in rows if str(r.get("score")) != "n/a"]
    total_w = sum(r["weight"] for r, _ in active) or 1
    qual_pct = sum(v / 5.0 * r["weight"] for r, v in active) / total_w * 100.0
    mech_pass = card.get("mechanical") == "PASS"
    expected = round(qual_pct) if mech_pass else min(round(qual_pct), 55)

    if card.get("overall") != expected:
        rule_errors.append(f"overall is {card.get('overall')}, rubric math gives {expected}")
    if card.get("band") != _band(card.get("overall", 0)):
        rule_errors.append(f"band {card.get('band')} does not match overall {card.get('overall')}")
    should_ship = mech_pass and card.get("overall", 0) >= 70
    if bool(card.get("shippable")) != should_ship:
        rule_errors.append(f"shippable={card.get('shippable')} but the rule gives {should_ship}")
    blocking = [d for d in card.get("mechanical_defects", [])
                if d.get("severity") in SEV_BLOCKING]
    if mech_pass and blocking:
        rule_errors.append(f"gate PASS with {len(blocking)} critical/major defect(s): escalate to motif-output-qa")
    if not card.get("goal"):
        rule_errors.append("no stated goal: goal_fit cannot be trusted")

    mech_fix_count = len(card.get("mechanical_defects", []))
    qual_fixes = card.get("fixes", [])[mech_fix_count:]
    low = [r["dim"] for r, v in active if v <= 3]
    if low and not qual_fixes:
        judgment_flags.append(f"low score(s) on {', '.join(low)} but no qualitative fix listed")
    if not card.get("independent", True):
        judgment_flags.append("same-model grade (inline fallback): not independent")
    elif card.get("same_family"):
        rule_errors.append("grader and builder are the same model family: "
                           "re-grade on the flex model (pick_grader_model)")
    if card.get("builder_model", "") in ("", "unknown"):
        judgment_flags.append("builder model unknown: independence not confirmed")

    verdict = "PASS" if not rule_errors and not judgment_flags else "FLAG"
    return {"verdict": verdict, "rule_errors": rule_errors,
            "judgment_flags": judgment_flags,
            "action": ("re-grade with a fresh grader agent" if rule_errors
                       else "show flags with the scorecard" if judgment_flags
                       else "none")}
```

---

## Mode 2: Deep review (on demand)

**Dispatch.** Launch with the Agent tool: `subagent_type: "general-purpose"`,
`model: <deep-review model>`, `description: "Deep-review Motif grades"`. Prompt:

```
MOTIF VERIFIER DEEP REVIEW
Load the motif-verifier skill and run Mode 2 (Parts 1-2), then draft Part 3.
Scorecards (JSON): <one or more cards, or paths to *.grade.json files>
Deliverables (optional): <paths>
User's reaction (optional): <what the user said about the grade>
Prior learnings: <contents of /areas/motif-grading.md, if any>
Do not edit any skill, memory file or deliverable. Return the VERIFIER REVIEW block,
with the memory lines and skill edits written out as drafts.
```

The deep-review agent produces the review and drafts. The **main session** then
does Part 3's writes: it alone writes memory and shows skill-proposal cards,
because those need the user's session.

### Inputs

- One or more `motif-grader` scorecards (the primary input). More is better: the
  systemic signal comes from patterns across grades, not a single one.
- Optional: the graded deliverables themselves, so the Verifier can check the
  grade against the actual file rather than trusting the scores.
- Optional: the user's own reaction to a grade ("this felt too generous", "it
  missed that the ask was for a one-pager").

---

### Part 1: Grade the grade

Assess each scorecard on four axes. Be honest; a Verifier that rubber-stamps the
Grader is useless.

1. **Calibration.** Does the overall grade match the deliverable's real quality?
   Compare the score to what an exacting reviewer would say. Flag systematic
   harshness or leniency, especially on `goal_fit` (the easiest dimension to
   inflate).
2. **Coverage.** Did any dimension miss something real? A deck can score 5 on
   `visual` and still bury its recommendation (a `structure` miss the grade
   didn't catch). Name what the rubric did not see.
3. **Consistency.** Do the sub-scores match the rubric anchors, and does the fix
   list match the scores? A 3/5 on `writing_voice` with no writing fix listed is
   inconsistent. A PASS mechanical gate with an off-palette chart in the file is
   a check failure worth escalating to motif-output-qa.
4. **Fix quality.** Are the prioritized fixes the highest-leverage ones, in the
   right order (mechanical blockers first, then the change that moves the grade
   most)? A correct grade with a weak fix list still wastes the next revision.

Output a short **grade-of-the-grade**: is this scorecard trustworthy as-is,
trustworthy with noted caveats, or not trustworthy (and why).

---

### Part 2: Turn patterns into system improvements

Look across the grades (and recurring `run_qa` defects) for signals that a skill
or the harness, not the individual deliverable, is the root cause. Concrete
signals and where they point:

| Recurring signal | Likely root cause | Where to improve |
|------------------|-------------------|------------------|
| Same AI-writing tell keeps reaching the finished file | detector gap | `motif-ai-hygiene` (`motif_ai_scan.py` lists) |
| Charts repeatedly off-palette or non-Inter | builder not setting colors explicitly | native charts guidance |
| `goal_fit` consistently low on one deliverable type | the build skill isn't capturing the brief | that entry skill (your Office builder (pptx/docx/xlsx)/your web builder) |
| A dimension's weight feels wrong across many grades | rubric miscalibrated | `motif_grade.py` `WEIGHTS` in `motif-grader` |
| The mechanical gate misses a defect a human caught | check gap | `motif-output-qa` |
| Two skills give conflicting or duplicate guidance | overlap | consolidate; the more specific skill wins |

For each pattern, write a **specific** improvement: not "make charts better" but
"add `<banned phrase>` to `BANNED_PHRASES` in motif_ai_scan.py" or "raise
`data_integrity` weight from 20 to 25 because unsourced figures keep shipping."
Vague recommendations do not survive to the next turn.

---

### Part 3: Incorporate into future turns

This is the point of the skill: the learning has to outlive this session.

The deep-review agent drafts items 1 and 2; the main session carries them out.

1. **Write durable learnings to memory.** Append the pattern-level findings to
   memory under `/areas/` (use `/areas/motif-grading.md`; create it if absent).
   One line per durable pattern, phrased so a future session grading a Motif
   deliverable will read it and act. Record patterns, not one-off nitpicks:
   "grades run ~10 points generous on goal_fit for competitor decks" is durable;
   "slide 4 had a typo" is not. Follow the memory privacy and format rules.
2. **Draft the skill/harness edits.** For each improvement worth making, prepare
   the concrete edit and surface it as a **review card** (the skill-proposal
   flow) so the user approves it. Read the target skill's current SKILL.md first
   and propose the complete updated file. Never auto-apply; the user decides.
   Batch related edits, at most three cards at a time.
3. **Report.** Give the user the grade-of-the-grade, the patterns found, what was
   written to memory, and what edits are proposed for approval.

---

## What the Verifier does NOT do

- It does not run on the builder's context. Both modes are dispatched to their
  own agents on the models in the `motif-methods` routing table.
- The light check does not judge quality or propose system changes. It checks
  one card's consistency; patterns and edits belong to the deep review.
- It does not re-grade the deliverable. That is the Grader's job; the Verifier
  reviews the Grader's output.
- It does not silently change skills. Every system change goes through a review
  card the user approves.
- It does not invent patterns from a single grade. If there is only one
  scorecard, say the systemic signal is thin and review just that grade's
  calibration.
- It does not soften its assessment to be agreeable. An inflated grade that ships
  a weak deliverable is the failure this skill exists to catch.

---

## Output format

Light check: the `VERIFIER LIGHT CHECK` block in Mode 1. Deep review:

```
VERIFIER REVIEW  (deep review, model: <model>)
Grade-of-the-grade: <trustworthy | trustworthy with caveats | not trustworthy>
  Calibration: <...>
  Coverage: <...>
  Consistency: <...>
  Fix quality: <...>

Patterns across grades:
  - <specific pattern> -> <specific improvement> (target: <skill>)

Written to memory (/areas/motif-grading.md):
  - <durable learning line>

Proposed skill edits (review cards):
  - <skill>: <one-line description of the edit>
```

If nothing systemic surfaced, say so and stop at the grade-of-the-grade. Not
every run produces a system change, and manufacturing one is worse than none.