"""
motif_output_qa.py — the single, file-opening QA gate for every Motif deliverable.

Covers .pptx / .docx / .xlsx (Office) and .html / .htm / .jsx (web). For every
file it:
  1. Hard-stops charts/tables shipped as images (allowlist only for real logos/photos).
  2. Confirms charts/tables are NATIVE, editable objects.
  3. Verifies native charts are styled to the Mosaic palette + Inter (INSIDE the object).
  4. Checks the Mosaic palette, Inter typography, the 45h template layouts, and the 'Motif Platforms_' filename.
     Build standard v1 (4 Dec 2026) adds: theme fonts, typed page numbers, hand-built footers, duplicated
     masters, bold text used as headings, tables without a table style, missing page fields, the LLC legal
     name, stale 'Last updated' dates, embedded fonts and the white-space (content fill) check.
  5. Verifies the header/footer meta standard (Inter 9pt not italic, ' | ' spacing, trimmed).
  6. Runs the AI-writing detector (motif_ai_scan.ai_writing_scan) AUTOMATICALLY on extracted text.

Requires motif_ai_scan.py and motif_footer.py in the same directory / import path.
"""
import os
import re

try:
    from motif_ai_scan import ai_writing_scan
except Exception:  # detector must be present; degrade loudly, never silently pass
    def ai_writing_scan(text):
        return {"clean": False, "score": -1, "findings": [
            {"severity": "major", "rule": "detector missing",
             "evidence": "motif_ai_scan.py not importable",
             "fix": "Place motif_ai_scan.py alongside motif_output_qa.py"}]}

try:
    from motif_footer import scan_footer_text, OK_FOOTER_FONTS, FOOTER_SIZE_PT
except Exception:  # footer helper must be present
    def scan_footer_text(text):
        return ["motif_footer.py not importable"]
    OK_FOOTER_FONTS = {"Inter", "+mn-lt"}
    FOOTER_SIZE_PT = 9

# ---- Mosaic palette (from your brand guide; Motif's house brand; replace with your own tokens) ----
MOTIF_HEX = {
    "252525", "333333", "4D4D4D", "656565", "737373", "8C8C8C",   # ink-900..400
    "ADADAD", "D9D9D9", "EBEBEB", "F4F4F4", "FFFFFF",             # ink-300..white
    "FF5B1F", "C2410C", "FFE9E0",                                 # accent-500/700/100
    "1F7A4D", "8A6A00", "B42318", "5BC48E", "E0B341", "FF7A6B",   # status (light/dark)
    "000000",                                                     # auto text
}
ACCENT_HEX = {"FF5B1F", "C2410C"}
# Retired: old Motif navy/steel identity, old gold/teal, and the 45h template's neon green
RETIRED_HEX = {"1A2B4A", "2E5F8A", "D6E4F0", "6B7280", "1A1A1A", "E5E7EB", "F9FAFB",
               "C8A951", "E8D5A3", "048A81", "2E4057", "3AFB3F"}
OK_FONTS = {"Inter", "Inter Light", "Inter Medium", "Inter SemiBold", "Inter Display",
            "+mn-lt", "+mj-lt", "+mn-ea", "+mj-ea", "+mn-cs", "+mj-cs"}
FONT_FIX = ("Use Inter from the theme (no Arial fallback). Only a solicitation-mandated font is allowed: "
            "pass font_override='<font>' to run_qa and log it")
THEME_FONTS = ("Inter Light", "Inter")          # major, minor
# Build standard v1 (4 Dec 2026): thresholds for the white-space check
SLIDE_FILL_MIN = 0.50      # share of the content area a content slide must use
PAGE_FILL_MIN = 0.60       # share of the text height a Word page (not the last) must use
LAST_PAGE_FILL_MIN = 0.25
CONTENT_AREA_IN = (0.58, 1.85, 12.17, 4.85)
NO_FOOTER_LAYOUTS = {"1_Title Slide", "Title Slide", "Section slide", "Section Header", "1_Section slide",
                     "Custom Layout", "2_Custom Layout", "2_Blank empty + logo", "1_Blank empty + logo",
                     "Blank empty + logo", "Content/Agenda slide"}
DENSITY_FIX = ("Add substance the reader can use (evidence, an example, a table, a figure) or merge this "
               "with a neighbour. Do not fill space with larger type, padding or decoration")
MONTHS = ("january february march april may june july august september october november december").split()
# Layout names in the bundled Mosaic 45h template (your template folder)
TEMPLATE_LAYOUTS = {
    "Bold headline", "Title and Content", "Content slide", "Section Header", "Blank slide",
    "2_Custom Layout", "Custom Layout", "Content/Agenda slide", "Section slide",
    "Blank empty + logo", "Title Slide", "2_Blank empty + logo", "1_Blank empty + logo",
    "Grey slide", "1_Section slide", "1_Bold headline", "1_Title Slide", "EMPTY SLIDE",
    "1_Custom Layout", "1_Title and Content", "08 : Large text – no title"}
CHART_WORDS = ("chart", "graph", "plot", "viz", "figure", "diagram",
               "barchart", "linechart", "piechart", "dashboard")


def _norm_hex(v):
    if v is None:
        return None
    s = str(v).upper().lstrip("#")
    if len(s) == 8:  # ARGB from openpyxl / drawingml
        s = s[2:]
    if len(s) == 3:  # shorthand css
        s = "".join(c * 2 for c in s)
    return s if re.fullmatch(r"[0-9A-F]{6}", s or "") else None


def _defect(sev, where, rule, found, fix):
    return {"severity": sev, "where": where, "rule": rule, "found": found, "fix": fix}


def _check_color(h, where, defects):
    if h is None:
        return
    if h in RETIRED_HEX:
        defects.append(_defect("critical", where, "retired color",
                               f"#{h}", "Replace with a Mosaic token (your brand guide section 2)"))
    elif h not in MOTIF_HEX:
        defects.append(_defect("major", where, "off-palette color",
                               f"#{h}", "Use a Mosaic token (your brand guide section 2)"))


def _check_filename(path):
    name = os.path.basename(path)
    if not name.startswith("Motif Platforms_"):
        return [_defect("critical", "filename", "naming",
                        name, "Prefix filename with 'Motif Platforms_'")]
    return []


def _verdict(defects):
    return "FAIL" if any(d["severity"] in ("critical", "major") for d in defects) else "PASS"


def _ai_defects(text, where="extracted text"):
    """Run the AI-writing detector and map its findings to QA defects."""
    out = []
    res = ai_writing_scan(text or "")
    for f in res["findings"]:
        sev = f["severity"] if f["severity"] in ("critical", "major") else "minor"
        out.append(_defect(sev, where, f"AI-writing: {f['rule']}",
                           str(f["evidence"])[:80], f["fix"]))
    return out


# ---------- header/footer META checks (single footer standard) ----------
def _hf_docx(path):
    from docx import Document
    defects = []
    for si, section in enumerate(Document(path).sections, 1):
        for zname, zone in (("header", section.header), ("footer", section.footer)):
            where = f"section {si} {zname}"
            paras = list(zone.paragraphs)
            for tbl in zone.tables:
                for row in tbl.rows:
                    for cell in row.cells:
                        paras.extend(cell.paragraphs)
            for p in paras:
                for issue in scan_footer_text(p.text):
                    defects.append(_defect("major", where, "footer/header format",
                                           issue, "Join fields with ' | ' and strip whitespace"))
                for run in p.runs:
                    if not run.text.strip():
                        continue
                    fn = run.font.name
                    if fn and fn not in OK_FOOTER_FONTS:
                        defects.append(_defect("major", where, "footer/header font",
                                               f"'{fn}'", FONT_FIX))
                    sz = run.font.size
                    if sz is not None and round(sz.pt) != FOOTER_SIZE_PT:
                        defects.append(_defect("major", where, "footer/header size",
                                               f"{round(sz.pt)}pt", f"Use {FOOTER_SIZE_PT}pt"))
                    if run.font.italic:
                        defects.append(_defect("minor", where, "footer/header italic",
                                               "italic run", "Header/footer meta is not italic"))
    return defects


def _hf_pptx(path):
    from pptx import Presentation
    from pptx.util import Inches
    band_top = Inches(6.8)
    defects = []
    for si, slide in enumerate(Presentation(path).slides, 1):
        for shp in slide.shapes:
            if not getattr(shp, "has_text_frame", False) or not shp.has_text_frame:
                continue
            txt = shp.text_frame.text
            in_footer = shp.top is not None and shp.top >= band_top
            if in_footer:
                for issue in scan_footer_text(txt):
                    defects.append(_defect("major", f"slide {si} footer", "footer format",
                                           issue, "Join fields with ' | ' and strip whitespace"))
                for para in shp.text_frame.paragraphs:
                    for run in para.runs:
                        if not run.text.strip():
                            continue
                        fn = run.font.name
                        if fn and fn not in OK_FOOTER_FONTS:
                            defects.append(_defect("major", f"slide {si} footer", "footer font",
                                                   f"'{fn}'", FONT_FIX))
                        if run.font.size is not None and round(run.font.size.pt) != FOOTER_SIZE_PT:
                            defects.append(_defect("major", f"slide {si} footer", "footer size",
                                                   f"{round(run.font.size.pt)}pt", f"Use {FOOTER_SIZE_PT}pt"))
                        if run.font.italic:
                            defects.append(_defect("minor", f"slide {si} footer", "footer italic",
                                                   "italic run", "Footer meta is not italic"))
            elif "|" in txt:
                for issue in scan_footer_text(txt):
                    defects.append(_defect("minor", f"slide {si}", "separator format",
                                           issue, "Join fields with ' | ' and strip whitespace"))
    return defects


def _hf_xlsx(path):
    from openpyxl import load_workbook
    defects = []
    for ws in load_workbook(path).worksheets:
        for hname, hf in (("footer", ws.oddFooter), ("header", ws.oddHeader)):
            for pos in ("left", "center", "right"):
                part = getattr(hf, pos)
                txt = part.text
                if not txt:
                    continue
                where = f"sheet '{ws.title}' {hname} {pos}"
                for issue in scan_footer_text(txt):
                    defects.append(_defect("major", where, "footer/header format",
                                           issue, "Join fields with ' | ' and strip whitespace"))
                if part.font and part.font not in OK_FOOTER_FONTS:
                    defects.append(_defect("major", where, "footer/header font",
                                           f"'{part.font}'", FONT_FIX))
                if part.size is not None and int(part.size) != FOOTER_SIZE_PT:
                    defects.append(_defect("major", where, "footer/header size",
                                           f"{part.size}pt", f"Use {FOOTER_SIZE_PT}pt"))
    return defects


# ---------- chart-style verification (colors + fonts INSIDE the chart) ----------
def _scan_chart_xml(xml_text, where, defects):
    """Given a DrawingML chart XML string, flag off-palette series colors and
    non-Inter chart fonts. Also flag a chart with no explicit series color set."""
    srgb = set(m.upper() for m in re.findall(r'<a:srgbClr val="([0-9A-Fa-f]{6})"', xml_text))
    typefaces = set(re.findall(r'typeface="([^"]+)"', xml_text))
    if not srgb:
        defects.append(_defect("major", where, "chart series color not set",
                               "no explicit srgbClr in chart",
                               "Set every series fill/line to a Mosaic token explicitly"))
    for h in srgb:
        if h in RETIRED_HEX:
            defects.append(_defect("critical", where, "chart retired color",
                                   f"#{h}", "Recolor series to the Mosaic palette"))
        elif h not in MOTIF_HEX:
            defects.append(_defect("major", where, "chart off-palette color",
                                   f"#{h}", "Recolor to the Mosaic series: ink-900, ink-600, ink-300, ink-200, plus at most one accent-500 highlight"))
    for tf in typefaces:
        if tf and tf not in OK_FONTS:
            defects.append(_defect("critical", where, "chart font",
                                   f"'{tf}'", "Set chart text (axes, labels, title) to Inter"))


# ---------- build standard v1: entity, dates, fonts, native structure, white space ----------
def _apply_override(font_override):
    """A solicitation-mandated font is the only permitted non-Inter font."""
    ok = set(OK_FONTS)
    theme = THEME_FONTS
    if font_override:
        ok.add(font_override)
        theme = (font_override, font_override)
    return ok, theme


def _entity_date_defects(text, path, where):
    out = []
    if re.search(r"Motif Platforms,?\s+LLP\b", text or ""):
        out.append(_defect("critical", where, "wrong legal name", "Motif Platforms LLP",
                           "The legal name is Motif Platforms LLC"))
    m = re.search(r"Last updated:?\s*([A-Za-z]+)\s+(\d{4})", text or "")
    fm = re.search(r"(\d{4})-(\d{2})-\d{2}", os.path.basename(path))
    if m and fm and m.group(1).lower() in MONTHS:
        if (int(m.group(2)), MONTHS.index(m.group(1).lower()) + 1) != (int(fm.group(1)), int(fm.group(2))):
            out.append(_defect("major", where, "stale date", m.group(0),
                               "Update the 'Last updated' text to the month of this version, or remove it"))
    return out


def _zip_names(path):
    import zipfile
    with zipfile.ZipFile(path) as z:
        return [(i.filename, i.file_size) for i in z.infolist()]


def _embedded_font_defects(path, delivery):
    fonts = [(n, sz) for n, sz in _zip_names(path) if "/fonts/" in n or n.endswith((".odttf", ".fntdata"))]
    if not fonts:
        return []
    mb = sum(sz for _, sz in fonts) / 1e6
    if delivery != "office":
        return [_defect("major", "file", "embedded fonts", f"{len(fonts)} font files, {mb:.1f} MB",
                        "Do not embed fonts in working files. External files go out as PDF; embed Inter only "
                        "when the solicitation requires an Office file (run_qa(..., delivery='office'))")]
    if mb > 8:
        return [_defect("minor", "file", "large embedded fonts", f"{mb:.1f} MB of fonts",
                        "Check the recipient's attachment limit; subset the fonts if needed")]
    return []


def _theme_fonts(path, kind):
    import zipfile
    with zipfile.ZipFile(path) as z:
        names = sorted(n for n in z.namelist() if re.match(rf"{kind}/theme/theme\d+\.xml$", n))
        if not names:
            return None
        x = z.read(names[0]).decode("utf-8", "ignore")
    mj = re.search(r'<a:majorFont>\s*<a:latin typeface="([^"]*)"', x)
    mn = re.search(r'<a:minorFont>\s*<a:latin typeface="([^"]*)"', x)
    return (mj.group(1) if mj else "", mn.group(1) if mn else "")


def _est_text_height_in(tf, width_in):
    """Rough rendered height of a text frame: wrapped line count x line height."""
    total = 0.0
    for para in tf.paragraphs:
        txt = "".join(r.text for r in para.runs)
        if not txt.strip():
            continue
        sizes = [r.font.size.pt for r in para.runs if r.font.size is not None]
        size = max(sizes) if sizes else 14.0
        chars_per_line = max(8.0, (width_in * 72.0) / (size * 0.50))
        lines = max(1, -(-len(txt) // int(chars_per_line)))
        total += lines * size * 1.3 / 72.0
    return total


def _slide_fill(slide, emu_per_in=914400.0):
    """Share of the content area covered by real content. Empty panels count for nothing;
    text counts for the height its words need, not the size of its box."""
    ax, ay, aw, ah = CONTENT_AREA_IN
    cols, rows = 60, 24
    grid = [[False] * cols for _ in range(rows)]

    def mark(x, y, w, h):
        x0, x1 = max(ax, x), min(ax + aw, x + w)
        y0, y1 = max(ay, y), min(ay + ah, y + h)
        if x1 <= x0 or y1 <= y0:
            return
        for r in range(int((y0 - ay) / ah * rows), min(rows, int((y1 - ay) / ah * rows + 0.999))):
            for c in range(int((x0 - ax) / aw * cols), min(cols, int((x1 - ax) / aw * cols + 0.999))):
                grid[r][c] = True

    for shp in slide.shapes:
        if shp.left is None or shp.width is None:
            continue
        x, y, w, h = (shp.left / emu_per_in, shp.top / emu_per_in, shp.width / emu_per_in, shp.height / emu_per_in)
        if getattr(shp, "has_chart", False) and shp.has_chart:
            mark(x, y, w, h)
        elif getattr(shp, "has_table", False) and shp.has_table:
            n = len(shp.table.rows)
            mark(x, y, w, max(h, 0.3 * n))
        elif shp.shape_type is not None and "PICTURE" in str(shp.shape_type):
            mark(x, y, w, h)
        elif getattr(shp, "has_text_frame", False) and shp.has_text_frame and shp.text_frame.text.strip():
            if shp.is_placeholder and shp.placeholder_format.idx in (0, 10, 20, 21, 22):
                continue                      # title, tracker, footer, page number, source
            th = _est_text_height_in(shp.text_frame, max(w, 0.5))
            mark(x, y, w, min(max(th, 0.2), max(h, th)))
    return sum(sum(r) for r in grid) / float(cols * rows)


def _pptx_standard_defects(path, prs, ok_fonts, theme_fonts, delivery):
    from pptx.util import Inches
    defects, manual_text, fills = [], 0, []
    if len(prs.slide_masters) != 1:
        defects.append(_defect("major", "deck", "duplicated slide master",
                               f"{len(prs.slide_masters)} masters, {sum(len(m.slide_layouts) for m in prs.slide_masters)} layouts",
                               "Rebuild from mosaic_deck.new_deck(); never merge decks or paste slides in"))
    tf = _theme_fonts(path, "ppt")
    if tf and tuple(tf) != tuple(theme_fonts):
        defects.append(_defect("critical", "theme", "theme fonts", f"{tf[0]} / {tf[1]}",
                               f"Theme fonts must be {theme_fonts[0]} / {theme_fonts[1]}. " + FONT_FIX))
    band = Inches(6.8)
    for si, slide in enumerate(prs.slides, 1):
        lname = (slide.slide_layout.name or "").strip()
        content_slide = lname not in NO_FOOTER_LAYOUTS
        has_field = 'type="slidenum"' in slide._element.xml
        texts = []
        for shp in slide.shapes:
            if not (getattr(shp, "has_text_frame", False) and shp.has_text_frame):
                continue
            txt = shp.text_frame.text.strip()
            texts.append(txt)
            if not txt or shp.is_placeholder:
                continue
            manual_text += 1
            typed_no = re.fullmatch(r"(Page\s+)?\d+(\s*(of|/)\s*\d+)?", txt)
            if typed_no and (txt.lower().startswith("page") or (shp.top is not None and shp.top >= band)):
                defects.append(_defect("critical", f"slide {si}", "typed page number", txt,
                                       "Use the layout's slide-number field (mosaic_deck.finish adds it)"))
            elif shp.top is not None and shp.top >= band:
                defects.append(_defect("major", f"slide {si}", "hand-built footer text", txt[:60],
                                       "Put footer and source text in the layout's footer and source placeholders "
                                       "(add_slide(source=...), finish(footer_left=...))"))
        if content_slide and not has_field:
            defects.append(_defect("major", f"slide {si}", "no page-number field", f"layout '{lname}'",
                                   "Add the native slide-number field with mosaic_deck.finish()"))
        defects += _entity_date_defects("\n".join(texts), path, f"slide {si}")
        if content_slide and lname not in ("Grey slide", "08 : Large text – no title"):
            fill = _slide_fill(slide)
            fills.append(fill)
            if fill < SLIDE_FILL_MIN:
                defects.append(_defect("major", f"slide {si}", "white space",
                                       f"content area {fill:.0%} used (minimum {SLIDE_FILL_MIN:.0%})", DENSITY_FIX))
    defects += _embedded_font_defects(path, delivery)
    return defects, manual_text, fills


def _docx_page_fill(path):
    """Render the document and measure how much of each page's text height is used.
    Returns a list of fractions, or None when the renderer is not available."""
    import shutil, subprocess, tempfile
    if not shutil.which("soffice"):
        return None
    try:
        import pymupdf as fitz
    except Exception:
        try:
            import fitz
        except Exception:
            return None
    tmp = tempfile.mkdtemp()
    try:
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", tmp, path],
                       check=True, capture_output=True, timeout=240)
        pdf = os.path.join(tmp, os.path.splitext(os.path.basename(path))[0] + ".pdf")
        out = []
        for page in fitz.open(pdf):
            H = page.rect.height
            top, bottom = 0.09 * H, 0.91 * H          # body zone between header and footer
            ys = [b[3] for b in page.get_text("blocks") if b[4].strip() and top <= b[1] <= bottom]
            ys += [d["rect"].y1 for d in page.get_drawings() if top <= d["rect"].y0 <= bottom and d["rect"].height > 2]
            words = len(page.get_text("words"))
            out.append(((min(max(ys), bottom) - top) / (bottom - top) if ys else 0.0, words))
        return out
    except Exception:
        return None
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _docx_standard_defects(path, doc, ok_fonts, theme_fonts, delivery, check_density=True):
    from docx.oxml.ns import qn
    defects = []
    tf = _theme_fonts(path, "word")
    normal = doc.styles["Normal"].font.name
    body_font = normal or (tf[1] if tf else None)
    if body_font not in ok_fonts and body_font != theme_fonts[1]:
        defects.append(_defect("critical", "styles", "body font", f"Normal style resolves to '{body_font}'",
                               "Start from mosaic_doc.new_doc() so Normal inherits Inter from the theme. " + FONT_FIX))
    body_el = doc.element.body
    heading_n, text_n = 0, 0
    for p in doc.paragraphs:                       # paragraphs outside tables
        if p._p.getparent() is not body_el:
            continue
        txt = p.text.strip()
        if not txt:
            continue
        text_n += 1
        sname = (p.style.name or "").lower()
        if sname.startswith(("heading", "title", "subtitle", "tracker")):
            heading_n += 1
            continue
        runs = [r for r in p.runs if r.text.strip()]
        is_list = sname.startswith("list") or p._p.find(".//" + qn("w:numPr")) is not None
        if runs and all(r.bold for r in runs) and len(txt) < 100 and not is_list and not txt.endswith((".", ":", ";")):
            defects.append(_defect("major", "body", "bold text used as a heading", txt[:60],
                                   "Apply a heading style (Tracker, Heading 1-3). Bold Normal text does not "
                                   "appear in the navigation pane or a contents field"))
        if re.match(r"^[•\-–▪●○]\s", txt) and not is_list:
            defects.append(_defect("minor", "body", "typed list marker", txt[:40],
                                   "Use the List Bullet or List Number style"))
    if text_n > 40 and heading_n == 0:
        defects.append(_defect("major", "document", "no heading styles", f"{text_n} paragraphs, 0 headings",
                               "Structure the document with Heading 1-3"))
    for ti, t in enumerate(doc.tables, 1):
        tblpr = t._tbl.tblPr
        st = tblpr.find(qn("w:tblStyle")) if tblpr is not None else None
        sid = st.get(qn("w:val")) if st is not None else None
        if sid in (None, "TableNormal", "TableGrid"):
            defects.append(_defect("major", f"table {ti}", "table has no table style",
                                   f"style '{sid}'", "Use mosaic_doc.table(), which applies the 'Mosaic Table' style"))
        if len(t.rows) > 1 and t._tbl.find(".//" + qn("w:tblHeader")) is None:
            defects.append(_defect("minor", f"table {ti}", "header row does not repeat", "no tblHeader",
                                   "Mark the first row as a repeating header row"))
    # footer: page number must be a field
    hf_text, has_page_field = [], False
    for sec in doc.sections:
        for zone in (sec.header, sec.footer):
            xml = zone._element.xml
            hf_text.append(" ".join(p.text for p in zone.paragraphs))
            if zone is sec.footer and re.search(r"instrText[^>]*>[^<]*PAGE|w:instr=\"[^\"]*PAGE", xml):
                has_page_field = True
    if not has_page_field:
        defects.append(_defect("major", "footer", "no page-number field", "footer has no PAGE field",
                               "Use mosaic_doc.new_doc(), whose footer carries 'Page X of Y' fields"))
    all_text = "\n".join([p.text for p in doc.paragraphs] + hf_text +
                         [c.text for t in doc.tables for row in t.rows for c in row.cells])
    defects += _entity_date_defects(all_text, path, "document")
    defects += _embedded_font_defects(path, delivery)
    fills = None
    if check_density:
        fills = _docx_page_fill(path)
        if fills is None:
            defects.append(_defect("note", "document", "white space not checked",
                                   "renderer unavailable", "Render to PDF and check each page by eye"))
        else:
            n = len(fills)
            for i, (f, words) in enumerate(fills, 1):
                if i == 1 and words < 80 and n > 1:
                    continue                       # cover page
                if i < n and f < PAGE_FILL_MIN:
                    defects.append(_defect("major", f"page {i}", "white space",
                                           f"{f:.0%} of the page used (minimum {PAGE_FILL_MIN:.0%})", DENSITY_FIX))
                elif i == n and n > 1 and f < LAST_PAGE_FILL_MIN:
                    defects.append(_defect("minor", f"page {i}", "nearly empty last page", f"{f:.0%} used",
                                           "Tighten the text to pull this back a page, or add the substance it needs"))
    return defects, fills


# ======================= PPTX =======================
def qa_pptx(path, allow_images=None, font_override=None, delivery="pdf"):
    from pptx import Presentation
    from pptx.enum.shapes import MSO_SHAPE_TYPE
    allow_images = allow_images or []
    OK_FONTS, theme_fonts = _apply_override(font_override)
    prs = Presentation(path)
    defects, native_charts, native_tables, pictures = [], 0, 0, 0

    for si, slide in enumerate(prs.slides, 1):
        for shp in slide.shapes:
            if getattr(shp, "has_chart", False) and shp.has_chart:
                native_charts += 1
                try:
                    _scan_chart_xml(shp.chart.part.blob.decode("utf-8", "ignore"),
                                    f"slide {si} chart", defects)
                except Exception:
                    pass
                continue
            if getattr(shp, "has_table", False) and shp.has_table:
                native_tables += 1
                continue
            if shp.shape_type == MSO_SHAPE_TYPE.PICTURE:
                pictures += 1
                if not allow_images:
                    defects.append(_defect(
                        "critical", f"slide {si}", "image hard-stop",
                        "embedded picture with no allow_images manifest",
                        "Rebuild as a native chart/table, or pass "
                        "allow_images=['cover_logo'/'product_photo'] for a real photo/logo"))
                continue
            if shp.has_text_frame:
                for para in shp.text_frame.paragraphs:
                    for run in para.runs:
                        fn = run.font.name
                        if fn and fn not in OK_FONTS:
                            defects.append(_defect("critical", f"slide {si}", "font",
                                                   f"'{fn}'", FONT_FIX))
                        _check_color(_norm_hex(_rgb(run.font.color)), f"slide {si}", defects)
            _check_color(_norm_hex(_shape_fill_hex(shp)), f"slide {si}", defects)

    # --- 45h template + one-accent checks (Mosaic, Nov 2026) ---
    for si, slide in enumerate(prs.slides, 1):
        lname = (slide.slide_layout.name or "").strip()
        if lname not in TEMPLATE_LAYOUTS:
            defects.append(_defect("major", f"slide {si}", "not on template layout",
                                   f"layout '{lname}'",
                                   "Build from your deck template and pick one of its layouts"))
        accents = 0
        for shp in slide.shapes:
            hits = {_norm_hex(_shape_fill_hex(shp))}
            if shp.has_text_frame:
                hits |= {_norm_hex(_rgb(r.font.color)) for p in shp.text_frame.paragraphs for r in p.runs}
            if hits & ACCENT_HEX:
                accents += 1
        if accents > 2:
            defects.append(_defect("minor", f"slide {si}", "more than one accent",
                                   f"{accents} shapes use Signal orange",
                                   "Keep orange on the single point the reader must notice"))

    std, manual_text, fills = _pptx_standard_defects(path, prs, OK_FONTS, theme_fonts, delivery)
    defects += std
    defects += _check_filename(path)
    defects += _ai_defects(extract_text_pptx(path), "slide text")
    try:
        defects += _hf_pptx(path)
    except Exception:
        pass
    return {"path": path, "kind": "pptx", "slides": len(prs.slides),
            "native_charts": native_charts, "native_tables": native_tables,
            "pictures": pictures, "manual_text_shapes": manual_text,
            "content_fill": [round(f, 2) for f in fills],
            "defects": defects, "verdict": _verdict(defects)}


def _rgb(color):
    try:
        from pptx.enum.dml import MSO_COLOR_TYPE
        if color and color.type == MSO_COLOR_TYPE.RGB:
            return str(color.rgb)
    except Exception:
        pass
    return None


def _shape_fill_hex(shp):
    try:
        fill = shp.fill
        if fill.type is not None and fill.fore_color and fill.fore_color.type is not None:
            return str(fill.fore_color.rgb)
    except Exception:
        pass
    return None


# ======================= DOCX =======================
def qa_docx(path, allow_images=None, font_override=None, delivery="pdf", check_density=True):
    from docx import Document
    allow_images = allow_images or []
    OK_FONTS, theme_fonts = _apply_override(font_override)
    doc = Document(path)
    defects = []
    native_tables = len(doc.tables)
    pictures = len(doc.inline_shapes)

    if pictures and not allow_images:
        defects.append(_defect(
            "critical", "document", "image hard-stop",
            f"{pictures} inline picture(s) with no allow_images manifest",
            "Word has no native chart. Present data as a native table, or pass "
            "allow_images=['letterhead_logo'/'cover_image'] for real logos/photos"))

    for p in doc.paragraphs:
        for run in p.runs:
            fn = run.font.name
            if fn and fn not in OK_FONTS:
                defects.append(_defect("critical", "body", "font",
                                       f"'{fn}'", FONT_FIX))
            h = _norm_hex(run.font.color.rgb if run.font.color and run.font.color.type else None)
            _check_color(h, "body", defects)

    std, fills = _docx_standard_defects(path, doc, OK_FONTS, theme_fonts, delivery, check_density)
    defects += std
    defects += _check_filename(path)
    defects += _ai_defects(extract_text_docx(path), "document text")
    try:
        defects += _hf_docx(path)
    except Exception:
        pass
    return {"path": path, "kind": "docx", "native_tables": native_tables,
            "pictures": pictures, "page_fill": [round(f, 2) for f, _ in fills] if fills else None,
            "defects": defects, "verdict": _verdict(defects)}


# ======================= XLSX =======================
def qa_xlsx(path, allow_images=None):
    from openpyxl import load_workbook
    allow_images = allow_images or []
    wb = load_workbook(path)
    defects, native_charts, images = [], 0, 0
    for ws in wb.worksheets:
        for ch in ws._charts:
            native_charts += 1
            _scan_excel_chart(ch, f"sheet '{ws.title}' chart", defects)
        n_img = len(ws._images)
        images += n_img
        if n_img and not allow_images:
            defects.append(_defect(
                "critical", f"sheet '{ws.title}'", "image hard-stop",
                f"{n_img} worksheet image(s)",
                "Use a native Excel chart (openpyxl.chart), or pass "
                "allow_images=['cover_logo'] for a real logo"))
        for row in ws.iter_rows():
            for cell in row:
                if cell.value is None:
                    continue
                fn = cell.font.name if cell.font else None
                if fn and fn not in OK_FONTS:
                    defects.append(_defect("critical", f"{ws.title}!{cell.coordinate}",
                                           "font", f"'{fn}'", FONT_FIX))
                fill = cell.fill
                if fill and fill.fgColor and fill.fgColor.rgb:
                    _check_color(_norm_hex(fill.fgColor.rgb), f"{ws.title}!{cell.coordinate}", defects)
    defects += _check_filename(path)
    defects += _ai_defects(extract_text_xlsx(path), "cell text")
    try:
        defects += _hf_xlsx(path)
    except Exception:
        pass
    return {"path": path, "kind": "xlsx", "native_charts": native_charts,
            "images": images, "defects": defects, "verdict": _verdict(defects)}


def _extract_openpyxl_fill_hex(fill):
    """Pull a 6-hex string from an openpyxl solidFill, which on reload is a
    ColorChoice (fill.srgbClr is the hex string) or, when set inline, a plain str."""
    if fill is None:
        return None
    if isinstance(fill, str):
        return _norm_hex(fill)
    srgb = getattr(fill, "srgbClr", None)
    if isinstance(srgb, str):
        return _norm_hex(srgb)
    if srgb is not None:
        return _norm_hex(getattr(srgb, "val", None) or getattr(srgb, "value", None))
    return _norm_hex(getattr(fill, "value", None))


def _scan_excel_chart(chart, where, defects):
    """Inspect an openpyxl chart's series fills for palette compliance."""
    try:
        series = getattr(chart, "series", []) or []
        any_color = False
        for s in series:
            gp = getattr(s, "graphicalProperties", None)
            fill = getattr(gp, "solidFill", None) if gp else None
            hexv = _extract_openpyxl_fill_hex(fill)
            if hexv:
                any_color = True
                if hexv in RETIRED_HEX:
                    defects.append(_defect("critical", where, "chart retired color",
                                           f"#{hexv}", "Recolor series to the Mosaic palette"))
                elif hexv not in MOTIF_HEX:
                    defects.append(_defect("major", where, "chart off-palette color",
                                           f"#{hexv}", "Recolor to the Mosaic series (ink ramp + one accent-500)"))
        if series and not any_color:
            defects.append(_defect("major", where, "chart series color not set",
                                   "no explicit series solidFill",
                                   "Set s.graphicalProperties.solidFill to a Motif palette hex"))
    except Exception:
        pass


# ======================= HTML / JSX (web) =======================
def qa_web(path, mode="motif", allow_images=None):
    """Web QA. mode='motif' enforces the Mosaic palette + Inter; mode='client' skips those
    (client brand governs) but still enforces native visuals, no em dashes, AI-hygiene."""
    allow_images = allow_images or []
    with open(path, encoding="utf-8", errors="ignore") as fh:
        raw = fh.read()
    ext = os.path.splitext(path)[1].lower()
    defects = []
    svg_count = len(re.findall(r"<svg\b", raw, re.I))
    canvas_count = len(re.findall(r"<canvas\b", raw, re.I))
    table_count = len(re.findall(r"<table\b", raw, re.I))
    chart_lib = bool(re.search(r"recharts|chart\.js|chartjs|d3(?:\.min)?\.js|d3-|plotly|visx|nivo|echarts",
                               raw, re.I))

    # --- chart-as-image hard stop ---
    for m in re.finditer(r"<img\b[^>]*>", raw, re.I):
        tag = m.group(0)
        attrs = " ".join(re.findall(r'(?:src|alt|class|id)="([^"]*)"', tag)).lower()
        if any(w in attrs for w in CHART_WORDS):
            defects.append(_defect("critical", "html <img>", "chart-as-image hard-stop",
                                   tag[:80],
                                   "Render the chart natively (inline <svg>, <canvas>, or a chart "
                                   "library like recharts/d3), never as a raster image"))
    for m in re.finditer(r"background(?:-image)?\s*:\s*url\(([^)]+)\)", raw, re.I):
        url = m.group(1).lower()
        if any(w in url for w in CHART_WORDS):
            defects.append(_defect("critical", "css background-image", "chart-as-image hard-stop",
                                   m.group(0)[:80], "Render the chart natively, not as a CSS background image"))

    # --- palette + font (motif mode only) ---
    if mode == "motif":
        for h in set(_norm_hex(x) for x in re.findall(r"#([0-9A-Fa-f]{3,8})\b", raw)):
            _check_color(h, "css/inline hex", defects)
        fams = re.findall(r"font-family\s*:\s*([^;{}\"']+)", raw, re.I)
        for fam in fams:
            if "inter" not in fam.lower() and "var(" not in fam.lower():
                defects.append(_defect("major", "css font-family", "font",
                                       fam.strip()[:60],
                                       "Use Inter via the Mosaic font token (your web builder)"))

    # --- native-visual advisory: page reads data-heavy but has no native viz primitive ---
    text = _extract_text_web(raw)
    looks_data = any(w in text.lower() for w in ("revenue", "growth", "%", "trend", "forecast", "market share"))
    if looks_data and not (svg_count or canvas_count or chart_lib) and table_count == 0:
        defects.append(_defect("minor", "page", "no native data visual detected",
                               "data-heavy copy but no <svg>/<canvas>/chart-lib/<table>",
                               "If the page shows data, present it as a native chart or table"))

    # --- AI-hygiene on visible text ---
    defects += _ai_defects(text, "visible web text")

    defects += _check_filename(path)
    if mode == "client":
        for d in defects:
            if d["rule"] == "naming":
                d["severity"] = "note"

    return {"path": path, "kind": ext.lstrip("."), "mode": mode,
            "svg": svg_count, "canvas": canvas_count, "tables": table_count,
            "chart_lib": chart_lib, "defects": defects, "verdict": _verdict(defects)}


def _extract_text_web(raw):
    try:
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(raw, "html.parser")
        for t in soup(["script", "style"]):
            t.decompose()
        return soup.get_text(" ")
    except Exception:
        no_tags = re.sub(r"<[^>]+>", " ", raw)
        return re.sub(r"\s+", " ", no_tags)


# ======================= dispatch =======================
def run_qa(path, allow_images=None, mode="motif", font_override=None, delivery="pdf"):
    """font_override: a font the solicitation mandates (the only permitted non-Inter font).
    delivery: 'pdf' (default; the Office file is the source and a PDF goes out) or 'office'
    (the solicitation requires .docx/.pptx, so embedded Inter is allowed)."""
    ext = os.path.splitext(path)[1].lower()
    if ext == ".pptx":
        return qa_pptx(path, allow_images, font_override, delivery)
    if ext == ".docx":
        return qa_docx(path, allow_images, font_override, delivery)
    if ext == ".xlsx":
        return qa_xlsx(path, allow_images)
    if ext in (".html", ".htm", ".jsx", ".tsx"):
        return qa_web(path, mode=mode, allow_images=allow_images)
    raise ValueError(f"Unsupported file type: {ext}")


# ---- text extraction (also used by the auto AI-hygiene pass above) ----
def extract_text_pptx(path):
    from pptx import Presentation
    out = []
    for slide in Presentation(path).slides:
        for shp in slide.shapes:
            if shp.has_text_frame:
                out.append(shp.text_frame.text)
            if getattr(shp, "has_table", False) and shp.has_table:
                for row in shp.table.rows:
                    for cell in row.cells:
                        out.append(cell.text)
            if getattr(shp, "has_chart", False) and shp.has_chart:
                try:
                    if shp.chart.has_title:
                        out.append(shp.chart.chart_title.text_frame.text)
                except Exception:
                    pass
    return "\n".join(t for t in out if t.strip())


def extract_text_docx(path):
    from docx import Document
    d = Document(path)
    parts = [p.text for p in d.paragraphs]
    for t in d.tables:
        for row in t.rows:
            for c in row.cells:
                parts.append(c.text)
    return "\n".join(t for t in parts if t.strip())


def extract_text_xlsx(path):
    from openpyxl import load_workbook
    wb = load_workbook(path)
    parts = []
    for ws in wb.worksheets:
        for row in ws.iter_rows(values_only=True):
            for v in row:
                if isinstance(v, str) and v.strip():
                    parts.append(v)
    return "\n".join(parts)


def format_report(result):
    v = result["verdict"]
    lines = [f"{os.path.basename(result['path'])}: {v}"]
    for d in result["defects"]:
        lines.append(f"  {d['severity'].upper()}: [{d['rule']}] {d['found']} @ {d['where']}")
        lines.append(f"      -> {d['fix']}")
    if v == "PASS" and not result["defects"]:
        lines.append("  Native objects verified; palette, fonts, filename, footer meta clean; AI-hygiene clean.")
    if result.get("content_fill"):
        lines.append("  Content-area fill by content slide: " + ", ".join(f"{f:.0%}" for f in result["content_fill"]))
    if result.get("page_fill"):
        lines.append("  Page fill: " + ", ".join(f"{f:.0%}" for f in result["page_fill"]))
    if "manual_text_shapes" in result:
        lines.append(f"  Manual text shapes: {result['manual_text_shapes']} (main narrative belongs in placeholders)")
    return "\n".join(lines)


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        print(format_report(run_qa(sys.argv[1])))
