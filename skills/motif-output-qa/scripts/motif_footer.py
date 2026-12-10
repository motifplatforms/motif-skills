"""
motif_footer.py — canonical Motif header/footer META helpers, shared by every
format builder and by motif-output-qa.

Standard (Nov 2026, Mosaic styling): Inter 9pt, sentence case, ink-600 656565, NOT italic.
Text: left "Confidential | © Motif Platforms", right "Page X of Y" in Word and Excel (real fields)
and "Page X" in PowerPoint (a slide-number field; PowerPoint has no total-slides field).
Page numbers are always fields, never typed. The legal name, where used, is Motif Platforms LLC.
Zones: meta left, page number right. Fields within a zone join with ' | '.
Everything trimmed; never a dangling ' | ' or an empty field.
"""
import re

FOOTER_FONT = "Inter"
FOOTER_SIZE_PT = 9
FOOTER_COLOR = "656565"          # Mosaic ink-600
SEP = " | "
OK_FOOTER_FONTS = {"Inter", "+mn-lt"}      # Arial portable mode retired 4 Dec 2026
LEFT_TEXT = "Confidential | © Motif Platforms"


def join_meta(*fields):
    """Join non-empty, stripped fields with ' | '. Never produces a dangling
    separator, an empty field, or edge whitespace.
    join_meta('Confidential', '', '© Motif Platforms') -> 'Confidential | © Motif Platforms'."""
    parts = [str(f).strip() for f in fields if f is not None and str(f).strip()]
    return SEP.join(parts)


def page_label(current, total):
    """Reference text only ('Page 3 of 12'). Never type this into a file: use PAGE/NUMPAGES
    fields in Word and the slide-number field in PowerPoint."""
    return f"Page {current} of {total}"


def scan_footer_text(text):
    """Return a list of separator/whitespace issues in a header/footer string.
    Empty list means the string is clean."""
    issues = []
    if not text:
        return issues
    if text != text.strip():
        issues.append("leading/trailing whitespace")
    t = text.strip()
    if not t:
        return issues
    if t.startswith("|") or t.endswith("|"):
        issues.append("dangling ' | ' at edge")
    if re.search(r"\|\s*\|", t):
        issues.append("empty field between separators")
    for m in re.finditer(r"\s*\|\s*", t):
        if m.group(0) != SEP:
            issues.append(f"bad separator spacing {m.group(0)!r} (use ' | ')")
    return issues
