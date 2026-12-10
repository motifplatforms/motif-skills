"""
motif_grade.py — the Motif Grader scoring engine.
Combines the MECHANICAL result (from motif-output-qa's run_qa) with the model's
QUALITATIVE sub-scores into one weighted scorecard, an overall 0-100 grade, a
ship / no-ship verdict, and a prioritized fix list. It does NOT re-run the
mechanical checks; it consumes run_qa's result, so there is one implementation
of those checks (in motif-output-qa).
"""

WEIGHTS = {"goal_fit": 30, "structure": 20, "writing_voice": 20,
           "data_integrity": 20, "visual": 10}
DIM_LABELS = {
    "goal_fit": "Goal fit / brief adherence",
    "structure": "Structure & argument",
    "writing_voice": "Writing & voice (Motif standard + AI-hygiene)",
    "data_integrity": "Data integrity (sources, figures, no fabrication)",
    "visual": "Visual / design quality",
}
SEV_RANK = {"critical": 0, "major": 1, "minor": 2, "note": 3}


def _band(score):
    if score >= 90: return "A"
    if score >= 80: return "B"
    if score >= 70: return "C"
    if score >= 60: return "D"
    return "F"


def _family(model):
    m = (model or "").lower()
    for fam in ("opus", "sonnet", "haiku", "fable"):
        if fam in m:
            return fam
    return m


GRADER_DEFAULT = "sonnet"
# If the default grader is the builder's family, grade on this model instead.
GRADER_FLEX = {"sonnet": "opus", "opus": "sonnet", "haiku": "sonnet",
               "fable": "opus"}


def pick_grader_model(builder_model, default=GRADER_DEFAULT, flex=None):
    """Grader model for this build: never the builder's own family."""
    flex = flex or GRADER_FLEX
    fam = _family(builder_model)
    if fam and fam == _family(default):
        return flex.get(fam, "opus" if fam != "opus" else "sonnet")
    return default


def grade(qa_result, qual_scores, goal="", extra_fixes=None,
          grader_model="", builder_model="", independent=True):
    extra_fixes = extra_fixes or []
    mech_pass = (qa_result.get("verdict") == "PASS")

    active = {k: v for k, v in qual_scores.items()
              if k in WEIGHTS and not (isinstance(v, str) and v.lower() == "na")}
    total_w = sum(WEIGHTS[k] for k in active) or 1
    qual_pct = sum((float(active[k]) / 5.0) * WEIGHTS[k] for k in active) / total_w * 100.0

    if mech_pass:
        overall = round(qual_pct)
        shippable = overall >= 70
    else:
        overall = min(round(qual_pct), 55)   # capped in the F band
        shippable = False

    mech_fixes = sorted(qa_result.get("defects", []),
                        key=lambda d: SEV_RANK.get(d.get("severity"), 9))
    fixes = []
    for d in mech_fixes:
        fixes.append(f"[{d['severity']}] {d['rule']} @ {d.get('where','')}: {d['fix']}")
    fixes += list(extra_fixes)

    rows = []
    for k in WEIGHTS:
        v = qual_scores.get(k, "na")
        if isinstance(v, str) and v.lower() == "na":
            rows.append({"dim": DIM_LABELS[k], "score": "n/a", "weight": WEIGHTS[k]})
        else:
            rows.append({"dim": DIM_LABELS[k], "score": f"{v}/5", "weight": WEIGHTS[k]})

    return {
        "goal": goal,
        "file": qa_result.get("path", ""),
        "mechanical": "PASS" if mech_pass else "FAIL",
        "mechanical_defects": qa_result.get("defects", []),
        "dimensions": rows,
        "overall": overall,
        "band": _band(overall),
        "shippable": shippable,
        "fixes": fixes,
        "grader_model": grader_model,
        "builder_model": builder_model,
        "independent": bool(independent),
        "same_family": bool(grader_model and builder_model and
                            _family(grader_model) == _family(builder_model)),
    }


def render(card):
    lines = []
    lines.append(f"MOTIF GRADE: {card['overall']}/100 ({card['band']})  "
                 f"{'SHIP-READY' if card['shippable'] else 'NOT SHIP-READY'}")
    if card["goal"]:
        lines.append(f"Goal: {card['goal']}")
    lines.append(f"Mechanical gate (motif-output-qa): {card['mechanical']}")
    if card.get("independent", True):
        who = (f"Graded by: {card.get('grader_model') or 'grader agent'} "
               f"(independent agent); built by: {card.get('builder_model') or 'session model'}")
        if card.get("same_family"):
            who += "  [SAME MODEL FAMILY: re-grade on the flex model]"
    else:
        who = "SAME-MODEL GRADE - NOT INDEPENDENT (graded inline by the builder)"
    lines.append(who)
    lines.append("")
    lines.append("Dimension scores:")
    for r in card["dimensions"]:
        lines.append(f"  {r['dim']:<48} {str(r['score']):>5}   (weight {r['weight']})")
    if card["fixes"]:
        lines.append("")
        lines.append("Prioritized fixes:")
        for i, f in enumerate(card["fixes"], 1):
            lines.append(f"  {i}. {f}")
    if not card["shippable"] and card["mechanical"] == "FAIL":
        lines.append("")
        lines.append("Blocked: mechanical defects must be fixed before this can ship, "
                     "regardless of the qualitative score.")
    return "\n".join(lines)
