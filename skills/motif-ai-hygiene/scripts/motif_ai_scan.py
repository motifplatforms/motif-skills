"""
motif_ai_scan.py — deterministic AI-writing detector for Motif deliverables.
The single programmatic source of truth for "does this text read as AI-generated?"
It FLAGS, it does not rewrite. motif-output-qa imports ai_writing_scan().
"""
import re

EM_DASH = "—"                       # em dash
EN_DASH_SPACED = re.compile(r"\s–\s")   # spaced en dash used like an em dash
CURLY = ["‘", "’", "“", "”"]

BANNED_VERBS = [
    "leverage", "leverages", "leveraging", "harness", "harnesses", "harnessing",
    "unlock", "unlocks", "unlocking", "delve", "delves", "delving", "navigate",
    "navigating", "underscore", "underscores", "underscoring", "foster", "fosters",
    "fostering", "cultivate", "cultivates", "cultivating", "amplify", "amplifies",
    "elevate", "elevates", "elevating", "empower", "empowers", "empowering",
    "streamline", "streamlines", "streamlining", "spearhead", "spearheads",
    "demystify", "resonate", "resonates", "utilize", "utilizes", "utilizing",
    "facilitate", "facilitates", "expedite", "garner", "garners", "embark",
    "embarks", "augment", "augments", "bolster", "bolsters", "catalyze", "curate",
    "curates", "unpack", "unpacks", "reimagine", "reimagines", "showcase",
    "showcases", "maximize", "maximizes", "revolutionize", "revolutionizes",
    "operationalize", "ideate", "supercharge", "turbocharge",
]
BANNED_ADJECTIVES = [
    "seamless", "seamlessly", "robust", "cutting-edge", "transformative", "holistic",
    "pivotal", "groundbreaking", "game-changing", "innovative", "unprecedented",
    "state-of-the-art", "best-in-class", "world-class", "scalable", "synergistic",
    "multifaceted", "nuanced", "compelling", "comprehensive", "meticulous",
    "invaluable", "paramount", "vibrant", "thought-provoking", "ever-evolving",
]
BANNED_NOUNS = [
    "synergy", "synergies", "paradigm", "linchpin", "cornerstone", "bedrock",
    "tapestry", "landscape", "ecosystem", "north star", "guardrails", "cadence",
    "bandwidth", "pain point", "pain points", "deep dive", "takeaway", "takeaways",
    "game-changer", "value-add", "low-hanging fruit",
]
BANNED_PHRASES = [
    "in today's rapidly evolving", "in today's fast-paced", "in today's competitive",
    "let's dive in", "let's explore", "let's break this down", "it's worth noting",
    "it's worth mentioning", "it is important to note", "it goes without saying",
    "needless to say", "at the end of the day", "moving forward", "that being said",
    "when it comes to", "in terms of", "at its core", "in a nutshell",
    "to put it simply", "simply put", "make no mistake", "rest assured",
    "first and foremost", "last but not least", "a testament to", "in conclusion",
    "in summary", "paves the way", "sheds light on", "bridges the gap",
    "strikes a balance", "moves the needle", "circle back", "level up",
]
SELF_NARRATION = [
    "this highlights", "this underscores", "this speaks to", "this illustrates",
    "this demonstrates", "this signals", "this points to", "this reflects",
    "this suggests that", "this is a clear sign", "this is a reminder",
    "here's why this matters", "here's why that matters", "here's the thing",
    "the key takeaway is", "the big picture here is", "the real lesson here",
    "what does this tell us", "what does this mean", "why does this matter",
    "now for the interesting part", "and that's where it gets interesting",
]

def _word_list_re(words):
    esc = sorted((re.escape(w) for w in words), key=len, reverse=True)
    return re.compile(r"(?<![\w-])(" + "|".join(esc) + r")(?![\w-])", re.IGNORECASE)

def _phrase_re(phrases):
    esc = sorted((re.escape(p).replace(r"\ ", r"\s+") for p in phrases), key=len, reverse=True)
    return re.compile(r"(?<![\w])(" + "|".join(esc) + r")", re.IGNORECASE)

RE_VERBS = _word_list_re(BANNED_VERBS)
RE_ADJ = _word_list_re(BANNED_ADJECTIVES)
RE_NOUNS = _word_list_re(BANNED_NOUNS)
RE_PHRASES = _phrase_re(BANNED_PHRASES)
RE_SELFNARR = _phrase_re(SELF_NARRATION)
RE_CONTRAST = re.compile(
    r"\b(it'?s|this is|that'?s|we'?re|they'?re)\s+not\s+(just\s+)?[^.,;]{1,60}?[.,]\s*(it'?s|it is|but)\b",
    re.IGNORECASE)
RE_NOT_JUST = re.compile(r"\bnot\s+(just|only)\b[^.]{1,60}?\bbut\b", re.IGNORECASE)
RE_RHET_Q = re.compile(
    r"(?:^|[.\n])\s*(the catch\?|but here'?s the thing|the result\?|the takeaway\?|the bottom line\?)",
    re.IGNORECASE)


# ---- Added Nov 2026 (change register A1-A3; source: Grace Clarke 'think & sound like me' list) ----
# "Thoughtful-essayist" tells: phrase -> plain rewrite hint
ESSAYIST = {
    "load-bearing": "say which word matters and why",
    "here's where i land": "state the view", "that's where it lands": "state the result",
    "where this nets out": "state the result", "make it land": "make it clear",
    "land in the room": "make it clear", "does it land": "is it clear",
    "the thing is": "cut", "the real thing is": "cut",
    "name the thing": "say it", "let's name it": "say it", "worth naming": "say it",
    "sit with it": "cut", "sit with that": "cut", "sit with the discomfort": "cut",
    "does a lot of work": "say what the word does", "does a lot of heavy lifting": "say what it does",
    "quietly": "cut the adverb", "the tell is": "the sign is", "the tell here": "the sign is",
    "the move is": "do X", "the move here is": "do X",
    "the real question is": "ask the question", "the question underneath": "ask the question",
    "zoom out": "cut", "zoom in": "cut", "the through-line": "the common thread",
    "the crux": "the main issue", "fundamentally": "cut",
    "the uncomfortable truth": "state the fact", "the quiet part out loud": "state the fact",
    "let's be honest": "cut", "honestly?": "cut", "i'll be direct": "cut",
    "two things can be true": "state both facts",
    "feature, not a bug": "say why it helps", "that's not nothing": "give the number",
    "the gap between": "say the difference", "which is to say": "cut",
    "put differently": "cut", "call it": "name it once",
    "table stakes": "required", "raise the bar": "set a higher standard",
    "clear the bar": "meet the standard", "punch above its weight": "say the result",
    "the good news is": "cut", "the bad news is": "cut",
    "full stop": "cut", "let that sink in": "cut", "let me be clear": "cut",
    "reads as": "looks like", "lands as": "comes across as",
    "the shape of": "cut", "the texture of": "cut",
    "the point isn't": "state the point", "game-changer": "say the result",
    "treasure trove": "cut", "plethora": "many", "myriad": "many",
    "wealth of": "many", "array of": "set of",
    "picture this": "cut", "imagine a world where": "cut", "gone are the days": "cut",
    "that's where": "cut", "great question": "cut", "i'd be happy to": "cut",
    "the possibilities are endless": "cut", "so why wait": "cut",
    "one thing's for certain": "cut", "and that makes all the difference": "cut",
}
# Email softeners (profile='email' raises these to critical)
EMAIL_SOFTENERS = [
    "wanted to reach out", "just wanted to", "just circling back", "circling back",
    "hope this finds you well", "hope you're doing well", "per my last email",
    "excited to share", "thrilled to announce", "delighted to", "just checking in",
    "touching base", "quick one",
]
RE_ESSAYIST = _phrase_re(list(ESSAYIST))
RE_SOFTENERS = _phrase_re(EMAIL_SOFTENERS)
RE_ELLIPSIS = re.compile(r"\w(\.\.\.|…)(\s|$)")
RE_PAREN = re.compile(r"\([^()]{3,}\)")
RE_EMOJI_BULLET = re.compile(r"^\s*[\U0001F300-\U0001FAFF\u2600-\u27BF]\s", re.M)
RE_NOT_ONLY = re.compile(r"\bnot\s+only\b[^.]{1,80}?\bbut\s+also\b", re.I)
RE_COLON_SETUP = re.compile(r"(?:^|[.\n]\s*)(my take|the result|the answer|the upshot|the kicker|bottom line):", re.I)

def _sentences(text):
    parts = re.split(r"(?<=[.!?])\s+", text.replace("\n", " "))
    return [p.strip() for p in parts if p.strip()]

def _find(rx, text):
    return [m.group(0) for m in rx.finditer(text)]

def _rule_of_three(text):
    hits = []
    for s in _sentences(text):
        for m in re.finditer(r"\b(\w+),\s+(\w+),\s+and\s+(\w+)\b", s):
            a, b, c = m.group(1), m.group(2), m.group(3)
            if all(len(w) > 3 and w.isalpha() for w in (a, b, c)):
                hits.append(m.group(0))
    return hits

def _staccato(text):
    hits, run = [], []
    for s in _sentences(text):
        wc = len(re.findall(r"\w+", s))
        if 0 < wc <= 5:
            run.append(s)
        else:
            if len(run) >= 3:
                hits.append(" ".join(run))
            run = []
    if len(run) >= 3:
        hits.append(" ".join(run))
    return hits

def _title_case_headings(text):
    hits = []
    small = {"a", "an", "the", "and", "or", "of", "to", "in", "on", "for",
             "with", "at", "by", "from", "as", "but", "vs"}
    for line in text.split("\n"):
        line = line.strip()
        if not line or len(line) > 80 or line.endswith((".", ":", "?", "!")) or line.isupper():
            continue
        if "|" in line:  # pipe-delimited footer/nav meta, not a prose heading
            continue
        words = re.findall(r"[A-Za-z][A-Za-z'-]*", line)
        if len(words) < 3:
            continue
        capd = sum(1 for w in words if w[0].isupper())
        lowered = sum(1 for w in words if w.lower() in small and not w[0].isupper())
        if capd >= len(words) - lowered and capd >= 3 and capd > len(words) * 0.7:
            hits.append(line)
    return hits

def _add(findings, severity, rule, evidence, fix):
    for e in (evidence if isinstance(evidence, list) else [evidence]):
        findings.append({"severity": severity, "rule": rule, "evidence": e, "fix": fix})

def ai_writing_scan(text, profile="report"):
    """Return {'clean': bool, 'score': int, 'findings': [...]}.
    profile: 'report' (client deliverables, default), 'linkedin', or 'email'.
    LinkedIn and email are stricter on semicolons, parentheticals and softeners."""
    findings = []
    if not text or not text.strip():
        return {"clean": True, "score": 0, "findings": []}
    if EM_DASH in text:
        _add(findings, "critical", "em dash",
             [f"...{text[max(0,i-15):i+16]}..." for i in
              [m.start() for m in re.finditer(EM_DASH, text)][:5]],
             "Replace every em dash with a comma, period, or parentheses.")
    for m in EN_DASH_SPACED.finditer(text):
        _add(findings, "major", "spaced en dash used as em dash", m.group(0),
             "Use a comma, period, or parentheses.")
    if any(c in text for c in CURLY):
        _add(findings, "major", "curly quotes", "curly quote character present", "Use straight quotes.")
    for ev in set(_find(RE_VERBS, text)):
        _add(findings, "major", "banned verb", ev, "Use the plain-word swap from motif-ai-hygiene.")
    for ev in set(_find(RE_ADJ, text)):
        _add(findings, "major", "banned adjective", ev, "Cut it or say the specific thing.")
    for ev in set(_find(RE_NOUNS, text)):
        _add(findings, "major", "banned noun/AI-signal", ev, "Replace with a concrete term.")
    for ev in set(_find(RE_PHRASES, text)):
        _add(findings, "critical", "banned phrase", ev, "Delete or rewrite plainly.")
    for ev in set(_find(RE_SELFNARR, text)):
        _add(findings, "critical", "self-narration", ev, "Delete; if the point landed it is dead weight.")
    for ev in set(_find(RE_CONTRAST, text) + _find(RE_NOT_JUST, text)):
        _add(findings, "critical", "contrast framing", ev, "Delete; state what it is.")
    for ev in set(m.group(0).strip(".\n ") for m in RE_RHET_Q.finditer(text)):
        _add(findings, "major", "rhetorical transition question", ev, "Delete; only ask real questions.")
    for ev in set(_rule_of_three(text)):
        _add(findings, "major", "possible rule-of-three", ev, "Use two items or four; three every time is the tell.")
    for ev in _staccato(text):
        _add(findings, "major", "staccato burst (3+ short sentences)", ev, "Vary sentence length.")
    for ev in set(_title_case_headings(text)):
        _add(findings, "minor", "title-case heading", ev, "Use sentence case.")
    # ---- A1: thoughtful-essayist tells ----
    for ev in set(m.group(0) for m in RE_ESSAYIST.finditer(text)):
        _add(findings, "major", "essayist tell", ev, f"Rewrite: {ESSAYIST.get(ev.lower(), 'say it plainly')}.")
    # ---- A2: punctuation and structure ----
    casual = profile in ("linkedin", "email")
    semis = text.count(";")
    if semis and casual:
        _add(findings, "major", "semicolon in casual copy", f"{semis} semicolon(s)", "Split into two sentences.")
    elif semis > 2:
        _add(findings, "minor", "semicolon habit", f"{semis} semicolons", "Use periods; keep semicolons for lists.")
    for m in list(RE_ELLIPSIS.finditer(text))[:3]:
        _add(findings, "major", "suspense ellipsis", text[max(0, m.start()-15):m.end()], "End the sentence with a period.")
    sents = max(1, len(_sentences(text)))
    parens = len(RE_PAREN.findall(text))
    if parens and parens / sents > 0.34:
        _add(findings, "major" if casual else "minor", "parenthetical habit",
             f"{parens} asides in {sents} sentences", "Fold asides into the sentence or cut them.")
    bangs = text.count("!")
    if bangs > (0 if profile == "report" else 1):
        _add(findings, "major", "exclamation inflation", f"{bangs} exclamation mark(s)", "Use periods.")
    for ev in RE_EMOJI_BULLET.findall(text)[:3]:
        _add(findings, "major", "emoji as bullet", ev.strip(), "Use a plain bullet or none.")
    for ev in set(m.group(0) for m in RE_NOT_ONLY.finditer(text)):
        _add(findings, "critical", "not only... but also", ev, "State the stronger point alone.")
    for ev in set(m.group(1) for m in RE_COLON_SETUP.finditer(text)):
        _add(findings, "major", "colon setup", ev + ":", "Say the thing directly.")
    # ---- A3: email softeners ----
    for ev in set(m.group(0) for m in RE_SOFTENERS.finditer(text)):
        _add(findings, "critical" if profile == "email" else "major", "softener / filler opener", ev,
             "Open with the point or the ask.")
    score = sum({"critical": 5, "major": 3, "minor": 1}[f["severity"]] for f in findings)
    return {"clean": len(findings) == 0, "score": score, "findings": findings}

if __name__ == "__main__":
    import json, sys
    if len(sys.argv) > 1:
        prof = sys.argv[2] if len(sys.argv) > 2 else "report"
        with open(sys.argv[1]) as fh:
            print(json.dumps(ai_writing_scan(fh.read(), prof), indent=2))
