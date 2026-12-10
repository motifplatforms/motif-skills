# Skill: motif-output-qa

**Use when:** The single pre-delivery QA gate for every Motif .pptx, .docx, .xlsx and web (.html/.jsx) file. Runs scripts/motif_output_qa.py on the finished file: hard-stops charts/tables shipped as images, verifies native chart colors and fonts, checks Mosaic tokens, Inter, the 45h template layouts, the footer standard and the filename, and runs the AI-writing detector. Runs inside motif-grader; call directly with 'QA this deck/doc/sheet/page'. Not a content review (that is motif-grader).

**Scripts:** motif_footer.py, motif_output_qa.py live in https://github.com/motifplatforms/motif-skills/tree/main/skills/motif-output-qa/scripts. Run them in ChatGPT's code tool after uploading them, or locally.

# motif-output-qa

The one QA gate every Motif deliverable passes before it ships: PowerPoint,
Word, Excel, and web (HTML / JSX). It opens the finished file and runs the checks
The owner asked for:

1. **Native objects only.** Charts and tables must be native, editable objects.
2. **Hard stop on image charts/tables.** Any embedded raster chart or table is
   blocked; only an explicitly declared logo or photo is allowed.
3. **Native charts are verified on-brand.** The gate reads the colors and fonts
   *inside* each native chart object and fails a chart whose series are off
   palette or whose text is not Inter. Native and ugly is still a fail.
4. **Header/footer meta is consistent.** Page numbers and other running
   header/footer meta must be Inter 9pt not italic, joined by a single ` | `,
   with no leading/trailing spaces (the Motif footer standard, in scripts/motif_footer.py).
5. **AI-writing detection is automatic.** The gate imports `ai_writing_scan`
   from `motif-ai-hygiene` and runs it on text pulled from the finished file. No
   separate manual pass, no "remember to also run hygiene."

It also verifies the Mosaic palette, Inter typography, and the
`Motif Platforms_` filename.

## Build standard v1 checks (added 4 Dec 2026)

The gate now covers the structure and layout rules in your Office builder (pptx/docx/xlsx) section 0, not only charts
and tables.

| Check | Format | Severity |
|---|---|---|
| Typed page number ("Page 4 of 37" as text) | pptx | critical |
| Theme fonts not Inter Light / Inter; Normal style not Inter | pptx, docx | critical |
| "Motif Platforms LLP" anywhere (the legal name is LLC) | pptx, docx | critical |
| Text box in the footer band instead of the footer or source placeholder | pptx | major |
| Content slide with no slide-number field; Word footer with no PAGE field | pptx, docx | major |
| More than one slide master | pptx | major |
| White space: content area under 50% used on a content slide; a Word page (not the last) under 60% used | pptx, docx | major |
| Bold Normal text used as a heading; long document with no heading styles | docx | major |
| Table with no table style (formatted cell by cell) | docx | major |
| "Last updated: <month year>" that does not match the file's date | pptx, docx | major |
| Embedded fonts when the file is not an Office-required delivery | pptx, docx | major |
| Typed list marker; header row that does not repeat; nearly empty last page | docx | minor |

```python
run_qa(path)                                        # default: Inter, PDF delivery
run_qa(path, font_override="Times New Roman")      # only when the solicitation mandates the font
run_qa(path, delivery="office")                    # solicitation requires .docx/.pptx: embedded Inter allowed
```

The report adds `content_fill` (share of the content area used, per content slide), `page_fill`
(share of each Word page used, measured on a LibreOffice render) and `manual_text_shapes`. The
white-space fix is always substance: evidence, an example, a table or a figure, or merging the
slide or page with its neighbour. Larger type and padding are not fixes. Arial is no longer an
accepted font; there is no portable mode.



---

## Setup

Put the three scripts on the import path, then run:

```bash
S=<skills dir>
export PYTHONPATH="$S/motif-output-qa/scripts:$S/motif-ai-hygiene/scripts"
python3 "$S/motif-output-qa/scripts/motif_output_qa.py" "Motif Platforms_X.pptx"
```

If a helper is missing the gate does not pass silently: it reports "detector missing" or
"motif_footer.py not importable".

---

## When this runs

- **Automatic.** Invoked (inside motif-grader) at the end of every
  your Office builder (pptx/docx/xlsx) and your web builder build, once
  per file.
- **Manual.** "QA this deck / doc / sheet / page", "check this against Motif
  standards", "run output QA on the file at X".

**Per-file rule.** If one build produced several files, run this once per file.
Each file passes or fails on its own merits. Never approve a batch as a unit.

---

## The native-vs-image hard stop

Every chart or table goes in as a native object:
- PowerPoint: `slide.shapes.add_chart(...)` and `slide.shapes.add_table(...)`
- Excel: `openpyxl.chart` objects added with `ws.add_chart(...)`
- Word: native tables via `doc.add_table(...)`. Word has no native chart API, so
  chart data goes in as a native table, never a picture of a chart.
- Web: inline `<svg>`, `<canvas>`, or a charting library (recharts, d3, Chart.js)
  for charts; a native `<table>` for tabular data. An `<img>` or CSS
  `background-image` whose src/alt/class/id names a chart is a hard stop.

The QA opens the file and counts native charts, native tables, and image charts.
An image chart is a **critical hard stop**. Real logos and product photos are
the only rasters that ever ship; pass them explicitly, e.g.
`allow_images=["cover_logo", "product_photo"]`. Charts and tables are never on
that allowlist.

---

## Native-chart style verification

Being native is necessary, not sufficient. The gate reads inside each native
chart:
- **PowerPoint / Excel:** every series fill must be a Mosaic palette color. A
  retired color (`C8A951`, `E8D5A3`, `048A81`, `2E4057`) is critical; any other
  off-palette color is major; a chart with no explicit series color set is major
  (Office auto-theme colors are not the Mosaic palette).
- **PowerPoint chart text:** any typeface that is not Inter is
  critical.

---

## Header/footer meta check

The gate reads the running header/footer of every format and enforces the
Motif footer standard (scripts/motif_footer.py):
- **Word:** every header/footer paragraph run (including cells of the
  letterhead/footer table) must be Inter 9pt, not italic.
- **PowerPoint:** any text box in the footer band (top >= 6.8") must be Inter
  9pt, not italic.
- **Excel:** every `oddHeader`/`oddFooter` zone (left/center/right) must be
  Inter, size 9.
- **All formats:** the zone text is scanned for separator/whitespace issues: a
  bad ` | ` (double space, bare pipe, doubled pipe), a dangling separator at an
  edge, or leading/trailing whitespace. Font/size/separator issues are major;
  italic is minor.

Verified behavior: a footer reading `Confidential | © Motif Platforms` (left)
and a `Page 3 of 12` field pair (right) in Inter 9pt passes; the same footer in Arial 11pt
italic with a doubled space around the pipe and a trailing space fails on font,
size, italic, separator spacing, and whitespace.

---

## How to run it

```python
from motif_output_qa import run_qa, format_report

# Office, no rasters:
print(format_report(run_qa("Motif Platforms_Q2 review_2026-07-30.pptx")))

# a real cover logo or product photo is present:
run_qa("Motif Platforms_Nutramax brief_2026-07-30.pptx", allow_images=["cover_logo"])

# web, Motif-branded (default) vs client-branded:
run_qa("Motif Platforms_Portfolio dashboard_2026-08-16.html")            # enforces palette + Inter
run_qa("Acme Corp_Launch microsite_2026-08-16.html", mode="client")      # client brand governs color/type
```

`run_qa` dispatches on the extension: `.pptx`, `.docx`, `.xlsx`, `.html`,
`.htm`, `.jsx`, `.tsx`. The AI-writing detector and the header/footer meta check
run automatically inside every Office path. A `FAIL` verdict (any critical or
major) blocks delivery. Fix every critical and major defect, rebuild, and re-run
until `PASS`.

---

## The QA script (tested, runnable)

The script is `scripts/motif_output_qa.py` in this skill. Run it; do not retype it.

---

## Deck-specific geometry checks (run in addition, for .pptx)

The programmatic native/palette/font checks above replace the old slides-only QA
for those categories. For decks, also verify the slide geometry that only
applies to PowerPoint, using `python-pptx`:

| Check | Threshold |
|-------|-----------|
| Title size | all titles >= 28pt |
| Headline size | >= 16pt |
| Body size | >= 10pt (never shrink below the floor to fit; fix the layout) |
| Symmetric margins | first text x >= 0.40", last ends x <= 12.93" |
| Title overflow | title frame height >= 1.05" when title > 40 chars |
| Body floor | no text frame past y = 6.78" |
| Bottom rule | horizontal rule at y ~ 6.93" on content slides |
| Footer meta | left meta box at x ~ 0.40" and page-number box ending x ~ 12.13", both at y ~ 7.05" |
| Dark-bg text | text over an ink-900 fill is white, ink-50, ink-200 or ink-300 (your brand guide 2.4) |
| Template | every slide uses a layout from the 45h template (`your template folder`) |
| One accent | at most one Signal-orange focal element per slide (minor flag above two shapes) |
| Appendix | last slide is the source appendix when sources were used |

**python-pptx gotcha.** Every autoshape reports `has_text_frame == True` even
when empty. Identify decorative bars (bottom rules, dividers) by geometry (thin,
height < ~0.1", wide, at a known y like 6.93") rather than by text-frame
presence, or a geometry check will apply the wrong rule to a decorative shape.

---

## Format-specific layout checks (run in addition)

The cross-format script above covers native objects, palette, fonts, filename,
header/footer meta, and AI-hygiene for every format. Each entry-point skill
layers its own layout/formula checks on top (your Office builder runs the docx
heading/letterhead/TOC checks; your Office builder runs the
header-row/frozen-pane/number-format/formula checks; your web builder runs the
responsive/accessibility/contrast checks). Those lists live in their skills; this
gate does not duplicate them.

---

## Defect severity

| Severity | Examples | Action |
|----------|----------|--------|
| **Critical** | Typed page number, non-Inter theme or body font, 'LLP' legal name, image chart/table (hard stop), chart with a retired color or non-Inter text, retired color, non-Inter body font, banned phrase / self-narration / contrast framing in copy, wrong filename | Block delivery; fix and re-QA |
| **Major** | White space under the fill minimum, hand-built footer text, missing page-number field, duplicated master, bold text used as a heading, table with no table style, stale 'Last updated' date, embedded fonts, off-palette color (incl. inside a chart), chart series color not set, footer/header meta wrong font/size or bad ' | ' spacing or leading/trailing whitespace, banned verb/adjective/noun, rule-of-three, staccato, missing source line | Fix and re-QA |
| **Minor** | Title-case heading, footer/header italic, no native data visual detected, slightly off page-number position | Fix in batch, re-QA |
| **Note** | Client-mode filename prefix, phrasing could be tighter | Flag to user; not blocking |

A `FAIL` verdict (any critical or major) blocks delivery.

---

## Output format

Per file, a one-line verdict plus full detail on failures. Example passes and
fails, verified against generated files:

```
Motif Platforms_Q2 review_2026-07-30.pptx: PASS
  Native objects verified; palette, fonts, filename, footer meta clean; AI-hygiene clean.
```

```
Motif Platforms_Client brief_2026-07-30.docx: FAIL
  MAJOR: [footer/header font] 'Arial' @ section 1 footer
      -> Use Inter from the theme (no Arial fallback)
  MAJOR: [footer/header format] bad separator spacing ' |  ' (use ' | ') @ section 1 footer
      -> Join fields with ' | ' and strip whitespace
```

```
Motif Platforms_Portfolio dashboard_2026-08-16.html: FAIL
  CRITICAL: [chart-as-image hard-stop] <img class="revenue-chart" ...> @ html <img>
      -> Render the chart natively (inline <svg>, <canvas>, or a chart library ...)
  MAJOR: [AI-writing: banned adjective] seamless @ visible web text
      -> Cut it or say the specific thing.
```

---

## Notes

- `allow_images` is the only escape hatch, and only for real logos and photos.
  Charts and tables are never eligible. If someone insists on a chart image,
  stop and confirm with the user before shipping.
- Off-palette colors surface as defects because chart auto-themes introduce
  stray colors; set series colors explicitly to the Mosaic palette.
- The AI-writing detector runs automatically, but a clean scan is not a clean
  read. After a PASS, still skim the extracted copy for flat voice and vague
  attribution the regex cannot catch. The scan is the floor, not the ceiling.
- The detector, the footer helper, and the palette set here are mirrors of
  `motif-ai-hygiene`, your agent rules (motif_footer.py), and
  your agent rules. If any changes, update this file in the same pass.
