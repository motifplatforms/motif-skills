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

