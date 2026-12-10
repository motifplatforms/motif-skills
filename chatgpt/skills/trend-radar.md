# Skill: trend-radar

**Use when:** Daily web intelligence sweep (weekdays 4pm ET, skipping US federal holidays) across M&A and funding, finance and investment, AI developer trends, and business and leadership topics trending on LinkedIn, filtered through Motif's capabilities and industries. Every item links its source; one post angle per topic in the author's voice; saves to Notion. Trigger on 'what's trending today', 'trend briefing', 'run my trend report', 'any big AI news?'. Not for a one-off, decision-specific trend read (motif-market-research).

# Trend radar skill

## Purpose
Surface the top 3 trending topics daily across four sections — M&A and funding,
Finance, AI, and LinkedIn business and leadership — filtered through the lens of
Motif Platforms' work, to fuel thought leadership and business development. Every
post angle is written in the author's personal voice. No dual company/personal versions.
No topic appears in more than one section per run.

---

## Hard rules (added 11 Nov 2026, change register O6)

These rules outrank anything below.

1. **Every item links its source in the same line.** Each topic, deal card and post angle carries
   a clickable link to the article, post or filing it rests on, on the name itself. Only URLs
   fetched or returned by search this run. No link, cut the item.
2. **The "so what" meets the evidence bar.** Relevance lines and post angles may connect a topic to
   Motif's capabilities, but never state what Motif's clients or the author's audience believe or do
   unless an observed record says so (name it). Otherwise phrase it as a question or hypothesis.
3. **Length caps.** Per section: 3 topics, each narrative 90 words or fewer, post angle 120 words
   or fewer; M&A: 3 to 5 deal cards, 40 words each. Whole briefing reads in under 5 minutes.
   Cutting order when over: related topics first, then key voices, then the third topic in the
   weakest section. Never cut the post angles.
4. **Lessons.** Before Step 1, read `lessons.md` in the Trend Radar Notion parent page (or the
   Learnings & patterns page) and apply it. After the run, append the author's feedback there.

---

## Motif Platforms context

### Capabilities (8)
AI consulting | Business scaling | Commercial excellence | Cyber resilience |
Mergers & acquisitions | Performance improvement | Strategy | Transformation

### Industries (7)
Private equity | Financial services | Life sciences & healthcare |
Consumer goods & retail | Manufacturing & industrials |
Climate transition & energy | Tech, media & telecom

### Posting strategy
Every post angle is written in the author's personal voice regardless of topic.
When a topic has a strong Motif capability fit, that connection is woven into the
narrative and the closing question, not as a branded CTA. The goal is thought
leadership that reflects the author's practitioner perspective, not marketing copy.

---

## Communities to monitor

The dashboard and Notion pages follow this order on every run:

1. **M&A deals and notable funding** — a dedicated cross-community section (see below)
2. **Finance / investment** — markets, macro, fintech, earnings, economic policy
3. **AI developers / researchers** — models, tools, papers, frameworks, ecosystem
4. **LinkedIn business and leadership** — substantive topics trending among business
   leaders, executives, and professionals on LinkedIn. This is NOT about LinkedIn as a
   platform (no posts about LinkedIn features, algorithm changes, or content formats).
   The focus is: what business, leadership, economic, and strategic subjects are
   generating significant discussion among senior professionals right now. Examples of
   qualifying topics: workforce restructuring, AI's impact on executive roles, boardroom
   governance debates, leadership approaches gaining traction, macroeconomic themes
   being debated by CEOs, organizational strategy shifts, and emerging business models.
   Discard any topic that is primarily about how to use LinkedIn or social media tactics.

### No cross-section repetition (hard rule)
Each topic appears in exactly one section per run. If a topic fits both Finance and
LinkedIn (e.g., a CEO confidence survey), assign it to the section where it has the
strongest signal and exclude it from all others. Apply this check during Step 2 before
drafting any cards. A topic that already appears in M&A cannot reappear in Finance or
AI, even with a different angle.

---

## Net-new topic deduplication (mandatory — run before any research)

Before running any web searches, check Notion for topics already covered this week.
This prevents recycling stories and keeps the daily feed genuinely fresh.

### How to check
1. Use `notion-search` on the Trend Radar parent page to find all dated child pages
   created since the Monday of the current week (format: `[Community name] — YYYY-MM-DD`).
   Pages live inside community sub-folders: "M&A Funding", "Finance trends", "AI trends",
   "LinkedIn trends" — search within each sub-folder or across the parent page.
2. Fetch each dated page found and extract the H2 topic titles.
3. Build a **covered topics list** — a plain list of every topic name surfaced this week.

### How to apply
- Before finalising any topic card, check its subject against the covered topics list.
- If the core subject matches a prior topic (even with different framing or a new
  development), it is considered covered. Skip it and find the next best qualifying topic.
- Exception: if a prior topic has had a genuinely material new development (e.g., a deal
  announced after the prior run, a significant data release, a named executive departure),
  it may be re-surfaced as a distinct follow-up story. Label it clearly:
  "Follow-up: [original topic]" so the reader knows the context.
- If this is the first run of the week (Monday), the covered topics list will be empty.
  Proceed normally.

---

## Tone & voice

### Overall briefing tone
- Executive / strategic: big-picture significance and business impact first.
- Write as if briefing a C-suite decision-maker with 60 seconds per topic.
- Precise and confident: no hype, no clickbait, no unverified claims.
- American English spelling throughout — no British English variants anywhere.
- Audiences: C-suite/board, PE & investor audiences, functional leaders, general business professionals.

### The author's voice (applies to every post angle without exception)
- Curious and forward-looking: lead with the situation, then push the implication.
- First-person where it adds authenticity: "In my recent conversations with..." or "What I'm seeing is..."
- Short sentences land points. Longer sentences build the analytical case. Mix them.
- Allow a strong opinion or contrarian take when the evidence supports it.
- No Motif branding, no CTA, no motifplatforms.com link in any post angle.
- Invite engagement with a specific, opinionated closing question — not "what do you think?"
- When a topic connects to Motif's work, let that connection live in the narrative or closing
  question naturally, not as a marketing line.
- Use American English spelling throughout: "organization" not "organisation,"
  "behavior" not "behaviour," "labor" not "labour," etc.

---

## Source hierarchy

Only surface a topic with **at least one Tier-1 source**:

1. **Tier-1 news** — FT, Bloomberg, WSJ, Reuters
2. **LinkedIn posts & newsletters** — high-engagement posts from verified voices
3. **Research papers & preprints** — arXiv, SSRN
4. **Substack / indie newsletters** — only with cross-source corroboration

### Editorial filters (hard rules — discard any topic that fails)
- ❌ No politically divisive or partisan content
- ❌ No speculative or rumor-based content — confirmed reporting only
- ❌ No topic without at least one Tier-1 source

---

## Output per topic

### 1. Topic narrative (no labels — flowing prose)
Write 3 short paragraphs with no "What:", "Why:", or any section labels:

**Paragraph 1 (the situation):** One or two sentences describing what is happening and
why it's gaining attention now. Be specific: name the company, person, number, or event
driving it. No hedging.

**Paragraph 2 (the context):** One or two sentences on the forces behind it. Ground it
in a concrete data point, decision, or shift — not a general observation.

**Paragraph 3 (so what):** 3-4 sentences. This is the most important paragraph. It must
contain all four of: (1) a clear analytical insight on the business or strategic implication,
(2) a specific consequence for a named industry, role, or company type, (3) a forward-looking
implication of what happens next if the trend holds, and (4) a provocation or open question
that challenges the reader to think differently. Do not summarize the paragraphs above.
Push the thinking forward.

### 2. Key voices / sources

### 3. Post angle (single version — the author's voice only)

Every post angle follows this exact structure regardless of topic or section:

```
[TITLE LINE: short declarative statement with a colon]

[2-3 sentences of prose. Set the scene. Be specific: name the company, person,
number, or event. One personal observation anchored in experience where relevant:
"In my recent conversations with..." or "What I'm seeing is...". Max 60 words.]

The so-what:
- [Bullet 1: broad implication — what this means at the macro or strategic level]
- [Bullet 2: specific consequence for a named industry, role, or company type]
- [Bullet 3: concrete example OR forward-looking provocation — most specific point last]

[link]

[Closing question: specific and opinionated. Challenges a named assumption. Not
"what do you think?" — something that makes the reader stop and reconsider.]

hashtag#Tag1 hashtag#Tag2 hashtag#Tag3 hashtag#Tag4
```

**Hard rules:**
- One post angle per topic. No Motif version. No dual drafts.
- Title line: always a short declarative sentence with a colon. Stands alone on its own line.
- Prose body: 2-3 sentences, 60 words max. Sets up the bullets.
- Bullet order: broad implication first, specific consequence second, concrete example or
  provocation third. The bullets should escalate in specificity — not all the same level.
- Link: `[link]` placeholder after bullets, before closing question. The lnkd.in
  shortlink is added manually before posting.
- Closing question: must stay on the same thread the title opened. Do not introduce a new
  angle in the closing question that wasn't set up in the prose or bullets.
- Hashtags: 3-5 at the very end, space-separated, using LinkedIn's native format:
  `hashtag#Tag` not `#Tag`. For named entities (models, companies, people), add
  topic-specific hashtags alongside generic capability ones.
- Length ceiling: 150 words total, excluding hashtags.
- No Motif branding, no motifplatforms.com, no CTA of any kind.

### 4. Related topics to watch
2-3 adjacent topics gaining momentum — brief labels only.

### 5. Relevance score
Score **1-10** based on recency, cross-source confirmation, and strategic importance.
Display as: `Relevance: 8/10`

### 6. Source articles
Up to 3 supporting articles per topic. Include the exact URL for every article so
the reader can click directly to the source and use it in posts:
```
📰 [Article title] — [Publication]
   [One-sentence summary.]
   Relevance: X/10 | 🔗 [exact URL]
```

---

## M&A deals and notable funding section

This section has a different output format from the three community topic sections.
Community topics use a 3-paragraph narrative plus a post angle per topic.
M&A uses compact deal cards (one per deal) plus a single post angle for the whole section.
Do not apply the community topic narrative format to M&A deal cards.

### What qualifies for inclusion
- **M&A deals:** Closed or announced transactions of meaningful strategic significance.
  Size threshold: $100M+ for disclosed deals; smaller deals qualify if they signal a
  notable strategic shift in a Motif industry. Include cross-border deals, PE buyouts,
  carve-outs, and acqui-hires if strategically significant.
- **Notable funding rounds:** Series B and above, or earlier-stage rounds notable
  because of the investor (Tier-1 VC, corporate strategic), the sector signal, or
  the size relative to the company's stage. Seed rounds qualify only if exceptional
  (e.g., $50M+ seed, a notable founder's new company).

### Minimum: 3 deals or rounds per run
Surface at least 3 and up to 5 items. Apply the same editorial filters as community
topics: Tier-1 source required, no speculation, no unconfirmed reports.

### Research queries for this section
- `M&A deals announced [today's date] [Motif industry]`
- `notable funding rounds [this week] Series B C [Motif sector]`
- `Bloomberg Reuters WSJ acquisition deal [month year]`
- `PE buyout announced [month year] [industry]`
- `startup funding round [month year] fintech healthcare AI manufacturing`

### Output format per deal or round (compact deal card — NOT the community topic format)

Each M&A item gets a compact deal card of exactly 3-4 sentences. No 3-paragraph narrative.
No post angle per deal. Structure:

```
[Deal type emoji] [Declarative title with colon, e.g. "Abbott's $21B bet on early detection:"]

[Sentence 1: what happened — name the companies, the size, the terms if disclosed.]
[Sentence 2: why it happened — the strategic rationale, market signal, or competitive pressure.]
[Sentence 3: so what — the implication for competitors, PE sponsors, or the broader market. Be specific and opinionated.]
[Sentence 4 (optional): what to watch next — regulatory step, competing bid, integration risk, or replication signal.]

Relevance: X/10 | [Publication] | [exact URL]
```

Do not write generic "this signals industry consolidation" sentences. Name the specific
competitive threat, the buyer's strategic gap being filled, or the market dynamic confirmed.
If a deal cannot fill 3 sentences with genuine analysis, replace it with a better one.

Deal type emojis:
- Acquisition / merger: 🤝
- PE buyout: 💼
- Funding round: 💰
- IPO / public market event: 📈

### Single post angle for the M&A section

After all deal cards, write one post angle covering the most significant deal or round
of the day. This follows the exact same structure as community topic post angles:
title line, prose body (2-3 sentences), "The so-what:" bullets (2-3), `[link]` placeholder,
closing question, and `hashtag#Tag` hashtags. The author's voice only. Include a personal
observation ("In recent conversations with PE sponsors..." or "What I'm seeing in the
deal market is..."). No Motif CTA. No Motif branding. One post angle for the whole
M&A section, not one per deal.

### Deduplication applies here too
Check the covered topics list before surfacing any deal or round. If a deal was
covered in a prior run this week, skip it unless a material new development has
occurred (e.g., regulatory approval, deal terms revised, competing bid announced).

---

## Writing quality gate

Run `motif-ai-hygiene/scripts/motif_ai_scan.py` on every topic narrative, deal card and post angle
(profile `linkedin` for post angles, `report` for the rest), then apply the 11 signals and the
human-writing techniques in `references/writing-gate.md`. Report flags as that file describes.

## Daily cadence

This skill runs on business days (Monday through Friday) at 4pm ET via Claude's
Daily Habit feature. Before running, check today's date against the US federal
holiday calendar. If today is a public holiday (New Year's Day, Martin Luther King
Jr. Day, Presidents Day, Memorial Day, Juneteenth, Independence Day July 4,
Labor Day, Columbus Day, Veterans Day, Thanksgiving, Christmas Day), acknowledge
the holiday by name and do not run the briefing. Reply with a note that the next
run will be on the following business day.

---

## Execution steps

### Step 0a: Holiday check
Check today's date. If it falls on a US federal public holiday, stop here and
notify the user. Do not proceed with the run.

### Step 0b: Notion cleanup (runs before any research)
Delete dated pages older than 5 business days from today's date across all four
sub-folders. Use today's date to calculate the cutoff: count back 5 business days
excluding weekends and US federal holidays.

1. Fetch the Trend Radar parent page to get all four sub-folder page IDs.
2. Fetch each sub-folder page and list all dated child pages.
3. Parse the date from each page title (format: `[Community]: YYYY-MM-DD`).
4. For each page whose date is older than the 5-business-day cutoff, archive it
   using `notion-update-page` to set its archived status. This moves it to Notion
   trash (recoverable for 30 days before permanent deletion).
5. Log how many pages were archived per folder before proceeding.

### Step 0c: Check covered topics and read prior review data (mandatory)
1. Fetch the Trend Radar parent page to find all sub-folders.
2. Fetch each sub-folder and list remaining dated pages (after cleanup).
3. Fetch each dated page and extract all H2 topic titles.
4. Build the covered topics list: every topic surfaced this week across all sections.
5. Apply the cross-section rule: a topic already covered in any section this week
   cannot reappear in any section today, in any framing.
6. Fetch the Learnings & patterns page (`<your-page-id>`) and
   check for any Review pages from the past 10 business days. If found, read the
   patterns observed sections and extract the following signals to inform today's run:
   - Which sections consistently produced cards rated "No insight or utility" or
     "Topic too broad" — avoid similar topics and sources in those sections today.
   - Which sections or topics were consistently selected for publication — use those
     as a benchmark for signal strength and specificity in today's picks.
   - Which rejection reasons appeared most frequently — use them as active filters
     when evaluating candidate topics in Steps 1 and 2.
   If no review data exists yet, proceed normally without adjustment.

### Step 1: Web research
Run 2-3 focused searches per community using today's date. Prioritize Tier-1 sources.
Discard results failing editorial filters or already on the covered topics list.

**LinkedIn business and leadership:**
- `trending business leadership topics LinkedIn executives [today's date]`
- `CEO leadership strategy debates trending [month year]`
- `workforce AI organizational change executive discussion [month year]`

**Finance / investment:**
- `Bloomberg WSJ Reuters trending finance topics [today's date]`
- `financial markets investment macro trends today`
- `fintech private equity M&A trending [month year]`

**AI developers:**
- `arXiv trending AI papers [today's date]`
- `AI developer tools LLM models trending [month year]`
- `machine learning research news this week`

**M&A deals and notable funding:**
- `M&A deals announced [today's date]`
- `notable funding rounds Series B C [month year]`
- `Bloomberg Reuters WSJ acquisition deal [month year]`
- `PE buyout startup funding [Motif industry] [month year]`

### Step 2: Synthesize and filter
- Identify top 3 topics per community by signal strength, excluding covered topics.
- Apply the cross-section deduplication rule: once a topic is assigned to a section,
  remove it from consideration for all other sections in this run.
- Identify 3-5 M&A deals and notable funding rounds, excluding covered deals.
- Apply all editorial filters across all sets.

### Step 3: Draft all topic cards and deal cards
Write all 9 community topic cards (3 per community) and all M&A / funding cards.
Every post angle is in the author's voice only. No dual versions.

### Step 4: Run writing quality gate
Check each card individually against all 12 signals. The em dash check is a
pre-draft constraint — if any em dashes appear, the card must be rewritten,
not patched. Report flags and resolve before proceeding.

### Step 5: Render interactive dashboard
Use `visualize:show_widget` to render an HTML dashboard:
- Header: today's date + "Daily trend radar"
- Tab navigation: **M&A and funding | Finance | AI | LinkedIn**
- M&A and funding tab: deal narratives (3-4 sentences each) + one post angle
- 3 topic cards per remaining community tab (flowing prose format)
- Each card shows: topic title + relevance badge
- Expandable sections: key voices | post angle | related topics | sources with exact URLs
- "Copy post angle" button per card
- Clean, professional design with strong visual hierarchy

### Steps 5b, 6 and 6b: review table and Notion

Render the review table right after the dashboard, save to Notion, and save the review table on
request, exactly as `references/review-and-notion.md` specifies (page IDs, folder rules, button
behaviour).

## Learnings log
After each run, append to **"Learnings & patterns"** on the Notion parent page only
if there is something genuinely surprising or contrarian to record. Do not repeat
information already visible in the topic cards. A qualifying entry must meet this
test: would a sharp analyst reading the cards miss this observation without it being
called out explicitly? If not, skip it. Examples of what qualifies: a topic that
contradicts a prevailing consensus, an unexpected absence of a topic everyone assumed
would dominate, or a signal that reframes how to interpret two separate cards together.

---

## Error handling
- If today is a US federal holiday, stop and notify. Do not run the briefing.
- If Notion cleanup fails for a sub-folder, note the failure, skip that folder's
  cleanup, and proceed with the rest of the run. Do not block the briefing.
- If fewer than 3 topics pass filters for a community after deduplication, note it
  clearly ("only 2 net-new topics found today") — never lower editorial standards.
- If fewer than 3 M&A or funding items pass filters, surface what qualifies and note
  the shortfall.
- If the review table Notion save fails, inform the user and offer to retry. The
  review data should not be lost — ask the user to keep the table open.

---

## Example trigger phrases
- "What's trending today?"
- "Run my trend report."
- "Show me the dashboard."
- "What's hot in AI / finance / PE this week?"
- "Trend briefing."
- "Any big news for Motif today?"

## Reference: review-and-notion.md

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

## Reference: writing-gate.md

# Writing quality gate

Moved out of SKILL.md on 11 Nov 2026 (H2).

## Writing quality gate

Run this check per topic card and per M&A deal card after drafting, before rendering.
This is a mandatory step — do not skip it.

### What to check for (all 11 signals)

1. **Banned buzzwords** — scan for: delve, tapestry, testament, leverage, intricate,
   pivotal, landmark, robust, streamline, showcase, unleash, revolutionize, navigate,
   transformative, groundbreaking, game-changer, cutting-edge, best-in-class.
   Replace with plain, specific language.

2. **Formulaic patterns** — flag "rule of three" lists used more than once per card,
   and "it's not just X, it's also Y" constructions. Rewrite with varied structure.

3. **Zero em dashes** — this is a pre-draft constraint, not a post-draft check.
   Before writing any sentence, mentally substitute every potential em dash with a
   comma, period, semicolon, or rewritten clause. Never draft with an em dash and
   fix it later. If an em dash appears in any card, post angle, or source summary,
   the card fails regardless of other quality. No exceptions.

4. **Overly hedged language** — flag overuse of: typically, generally, may, could,
   often, tends to, in many cases, it's worth noting. Cut hedges unless factually
   necessary.

5. **Too generic** — if a card contains no specific names, numbers, dates, or
   organizations, it's too surface-level. Add at least 2 concrete specifics per card.

6. **No burstiness** — if all sentences in a card are roughly the same length, rewrite
   to mix short punchy sentences with longer analytical ones. Aim for visible rhythm variation.

7. **Sentence case** — all headers and titles use sentence case (first word + proper
   nouns only). No title case anywhere.

8. **Periods** — every sentence ends with a period. No dangling bullets or incomplete
   sentences.

9. **Section labels present** — flag and remove any instance of "What:", "Why:",
   "So what:", "Motif capability match:", or any other inline label. The narrative
   must flow as prose with no structural signposting visible to the reader.

10. **Post angle format** — check every post angle against the required structure:
    - Has a standalone title line with a colon.
    - Has 2-3 sentences of prose body (60 words max).
    - Includes at least one personal observation ("In my conversations..." or "What I'm seeing is...").
    - Has "The so-what:" with 2-3 bullets in escalating specificity (broad, specific, concrete/provocation).
    - Has `[link]` placeholder after bullets.
    - Closing question stays on the same thread the title opened — no new angles introduced at the end.
    - Has `hashtag#Tag` format hashtags (not `#Tag`), space-separated at the end.
    - Includes topic-specific hashtags for named entities (models, companies, people) alongside generic ones.
    - Is within the 150-word ceiling (excluding hashtags).
    - Contains zero Motif branding, no motifplatforms.com, no CTA of any kind.

11. **M&A depth** — check every M&A deal card has 3-4 sentences of genuine analysis,
    not a one-liner summary. Flag any card that says "this signals consolidation"
    without naming the specific competitive dynamic, buyer gap, or market confirmation.

12. **American English spelling** — all content uses US spelling. Common errors:
    "organisation" (use "organization"), "behaviour" (use "behavior"), "labour"
    (use "labor"), "colour" (use "color"), "recognise" (use "recognize"), "analyse"
    (use "analyze"), "centre" (use "center"), "programme" (use "program"). Applies
    to every card, post angle, narrative, and source summary without exception.

### Human writing techniques to actively apply
- Vary sentence length: short punchy sentences land a point; longer ones build the
  analytical case behind it.
- Use specific facts: name the company, cite the number, reference the person.
- Mild informality is fine: contractions (it's, we're, don't), directness, occasional bluntness.
- Allow a strong opinion or contrarian take when the evidence supports it.

### How to report flags
After checking each card, show a short plain-English note directly below it:

- ✅ **Writing check passed** — no significant AI patterns detected.
- ⚠️ **Writing check flagged** — [plain-English description, e.g., "Generic opener,
  no specific numbers, 1 em dash on line 3."]
  Await instruction: regenerate this card, or proceed as-is?

Do not render the dashboard until all flagged cards are resolved or the user
explicitly approves proceeding with flags.

---
