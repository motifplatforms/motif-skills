# Review table and Notion saves

Moved out of SKILL.md on 11 Nov 2026 (H2).

### Step 5b: Render review table (separate widget, immediately after the dashboard)
After rendering the dashboard, render a second `visualize:show_widget` containing the
interactive review table. This is a standalone widget, not a tab inside the dashboard.

**Table structure — 12 rows, one per topic card:**
- Rows 1-3: M&A deal cards (one row per deal — 3 rows matching the 3 deals surfaced)
- Rows 4-6: Finance topics (one row each)
- Rows 7-9: AI topics (one row each)
- Rows 10-12: LinkedIn topics (one row each)

**Columns per row:**
1. Section — pre-filled (M&A / Finance / AI / LinkedIn)
2. Article title — pre-filled from today's card titles
3. Useful / informative? — dropdown: Yes | No
4. Selected for publication? — dropdown: Yes | No
5. Tone and content — dropdown: Yes | Minor revisions | Major revisions
   (active only when column 4 = Yes; visually muted when column 4 = No)
6. Reason not selected — dropdown: Topic too broad | No insight or utility |
   Already covered this week | Source quality too low | Timing not right
   (active only when column 4 = No; visually muted when column 4 = Yes)
7. Notes — free text field (optional, always editable)

**"Save review to Notion" button:**
- Appears below the table
- When clicked, calls `sendPrompt("Save today's review table to Notion")`
- This triggers Step 6b where Claude reads the completed table and saves to Notion

**Design rules for the review table widget:**
- Clean flat table, 0.5px borders, sentence case headers
- Dropdowns start at a neutral placeholder ("---")
- Columns 5 and 6 are visually muted (lighter text, lighter border) when not applicable
- Row height comfortable for reading full article titles
- No dark backgrounds, no gradients, no em dashes in any pre-filled text

### Step 6: Save to Notion

**Sub-folder page IDs (verified — use these directly):**
- M&A Funding: `<your-page-id>`
- Finance trends: `<your-page-id>`
- AI trends: `<your-page-id>`
- LinkedIn trends: `<your-page-id>`
- Learnings & patterns: `<your-page-id>`

**Steps:**
1. Create each dated page directly inside the correct sub-folder using `notion-create-pages`
   with `parent: {page_id: [sub-folder ID above]}`.
2. Page title format: `[Community]: YYYY-MM-DD` (e.g., `Finance: 2026-04-02`).
3. Page content per topic (no section labels, flowing structure):
   - Topic name as H2
   - 3-paragraph narrative as written
   - Single post angle (the author's voice) with hashtags
   - Key voices, related topics
   - Source articles with exact URLs
4. M&A page: full deal narratives (3-4 sentences each), plus one post angle.
5. Learnings log: append to the Learnings & patterns page only if a genuinely
   surprising or contrarian observation qualifies (see learnings log criteria below).

### Step 6b: Save review table to Notion (triggered by "Save today's review table to Notion")
When triggered:

1. Read the current state of all 12 rows from the review table.
2. Create a new page under Learnings & patterns (`<your-page-id>`)
   titled: `Review: YYYY-MM-DD` (e.g., `Review: 2026-04-03`).
3. Page content: a markdown table with all 12 rows and 7 columns as filled in.
   Include a header row. Leave blank for any fields the user left empty.
4. Below the table, add a "Patterns observed" section. Scan the completed review
   and write 2-3 plain sentences noting patterns — e.g., if multiple M&A cards
   scored "no insight or utility," if all LinkedIn cards were selected, or if a
   particular rejection reason appeared repeatedly across sections. This is the
   intelligence that feeds the skill improvement loop.

---

