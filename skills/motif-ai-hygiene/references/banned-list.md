# Comprehensive banned list

Moved out of SKILL.md on 11 Nov 2026 (H2). The detector enforces these; this file explains them.



Use this for a thorough scrub or when the input is dense with patterns. This is
the human-readable master list; `motif_ai_scan.py` above encodes the
high-frequency subset for the automated pass. When you add a new tell here, add
it to the detector's lists too, so the standard and the scanner stay in sync.

### Transition words to avoid
Arguably, Certainly, Consequently, Hence, However (as a sentence opener),
Indeed, Moreover, Nevertheless, Nonetheless, Thus, Undoubtedly, Accordingly,
Additionally, On the contrary, Furthermore, Notably, Essentially, Fundamentally,
Inherently, Particularly (as a sentence opener).

### Adjectives AI overuses
Adept, Commendable, Compelling, Comprehensive, Crucial, Cutting-edge, Dynamic,
Efficient, Ever-evolving, Exciting, Exemplary, Game-changing, Genuine,
Groundbreaking, Holistic, Innovative, Invaluable, Meticulous, Multifaceted,
Noteworthy, Nuanced, Paramount, Pivotal, Profound, Remarkable, Robust, Scalable,
Seamless, Significant, State-of-the-art, Streamlined, Substantial, Synergistic,
Tailored, Thought-provoking, Transformative, Unprecedented, Vibrant, Vital.

### Adverbs AI overuses
Drastically, Genuinely, Meticulously, Notably, Profoundly, Remarkably,
Significantly, Strategically, Substantially, Truly.

### Abstract nouns that signal AI
Bandwidth (figurative), Bedrock, Cadence, Catalyst, Cornerstone, Deep dive,
Ecosystem (figurative), Efficiency, Framework (when vague), Game-changer,
Guardrails (figurative), Headwinds/Tailwinds (figurative), Implementation,
Innovation, Institution, Integration, Interplay, Intersection (figurative),
Intricacies, Juxtaposition, Landscape (figurative), Linchpin, North star
(figurative), Optimization, Pain point, Paradigm/Paradigm shift, Realm, Synergy,
Takeaway/Key takeaway, Tapestry (figurative), Transformation.

### Verbs AI defaults to
Aligns, Amplify, Augment, Bolster, Catalyze, Craft (figurative), Cultivate,
Curate, Delve, Demystify, Dive in, Double down, Elevate, Embark, Empower,
Enhance, Facilitate, Foster, Garner, Harness, Leverage, Maximize, Navigate
(figurative), Reimagine, Resonate, Revolutionize, Showcase, Spearhead,
Streamline, Underscore, Unlock (figurative), Unpack (figurative), Utilize.

### Phrases to delete
"A testament to...", "In conclusion...", "In summary...", "It's important to
note/consider...", "It's worth noting/mentioning that...", "This is not an
exhaustive list", "At its core...", "In today's [rapidly evolving/fast-paced/
competitive] landscape...", "At the end of the day...", "Moving forward...",
"That said...", "That being said...", "With that in mind...", "When it comes
to...", "In terms of...", "At the intersection of...", "Here's the thing...",
"Make no mistake...", "Simply put...", "To put it simply...", "In a nutshell...",
"The reality is...", "Let that sink in", "Read that again", "Full stop.",
"Period." (as emphasis), "Think about that for a second", "This can't be
overstated", "It bears mentioning...", "What's more...", "To be sure...",
"First and foremost...", "Last but not least...", "Needless to say...", "It goes
without saying...", "Rest assured...", "Here's why that matters", "And that's
okay", "Spoiler alert:", "Hot take:", "Pro tip:", "The takeaway?", "The bottom
line?", "Level up", "Move the needle", "Low-hanging fruit", "Circle back", "It's
a marathon, not a sprint", "The elephant in the room", "Only time will tell",
"Stands out as", "Serves as a reminder", "Paves the way for", "Sheds light on",
"Bridges the gap", "Strikes a balance", "Pushes the envelope", "Raises the bar".

### Self-narration phrases (the worst category, delete on sight)
"This highlights...", "This underscores...", "This speaks to...", "This
illustrates...", "This demonstrates...", "This signals...", "This points to...",
"This reflects...", "This suggests that...", "This is a clear sign that...",
"This is a reminder that...", "Here's why this matters", "Here's why that's
important", "Here's why that's a big deal", "Here's the real story", "Here's
what's really going on", "The key takeaway is...", "The big picture here is...",
"The real lesson here is...", "The important thing is...", "The point is...",
"Now for the interesting part", "And that's where it gets interesting", "Which
brings us to the real question", "What does this tell us?", "What does this
mean?", "Why does this matter?", "Why should you care?", "And here's where...",
"And that's where...", "And this is where...", "And here's the thing...", "And
here's what most people miss...", "And here's the best part...", "And here's the
crazy part...", "And that's exactly why...", "And that's the point".

### Emojis to avoid
Avoid in professional writing entirely; use sparingly even in casual contexts.
The pattern to kill: emojis as bullet points, before headers, or scattered to
look engaging (rocket, lightbulb, target, check, fire, chart, trophy, key,
sparkle, etc.).

### Contrast framing (all variants, all banned)
- Basic: "It's not X, it's Y."
- Split: "This isn't about X. It's about Y."
- Escalation: "It's not A. It's not even B. It's actually C."
- Not-just: "Not just X, but Y" / "Not only X, but also Y"
- More-than: "More than just X, it's Y"
- Question version: "X? No. It's actually Y."
Fix: if you catch yourself writing "it's not," stop, delete the sentence, write
what it actually is.

### Rule-of-three (all variants)
Three adjectives, three nouns, three verbs, three parallel phrases, three
escalating negations. Use two when two is enough, four or five when you need
more. Three every time is the giveaway.

### Fake naming
Don't invent important-sounding names for ordinary ideas ("The Productivity
Paradox," "The 3C Framework," "The Innovation Flywheel," "The 5-Step Method").
Unless it is a real thing people actually name, describe it plainly.

### Significance inflation
Remove anything that announces importance instead of showing it: "marking a
pivotal moment," "a testament to," "setting the stage for," "reflects broader
trends," "indelible mark," "deeply rooted." If it matters, explain why with
specifics.

### Promotional tone
Remove brochure language: "nestled in," "vibrant," "rich cultural heritage,"
"stunning," "breathtaking," "renowned," "groundbreaking," "must-visit," "boasts
a," "in the heart of," "natural beauty." Use concrete facts.

### Formulaic endings
Remove "Despite these challenges, [subject] continues to thrive" closers and
generic positive enders ("The future looks bright," "Exciting times lie ahead,"
"a major step in the right direction"). End on a real fact.

### Style patterns
- Copula avoidance: replace "serves as / stands as / functions as / represents"
  with "is"; "boasts / features / offers" with "has."
- -ing phrase padding: cut "highlighting the importance of," "underscoring the
  need for," "reflecting a broader trend toward," "paving the way for,"
  "shedding light on."
- Synonym cycling: pick one term for a subject and keep it.
- False ranges: cut "from X to Y" when X and Y aren't on a real spectrum.
- Boldface abuse: bold sparingly or not at all.
- Vertical lists with inline headers: replace "- Performance: Performance
  improved" style with normal sentences.
- Title case: use sentence case for headings and titles.
- Curly quotes: use straight quotes.

### Filler to cut
"in order to" -> "to"; "due to the fact that" -> "because"; "at this point in
time" -> "now"; "has the ability to" -> "can"; "in the event that" -> "if".
Delete "it is important to note that" and "it's worth considering that" entirely.

### Hedging
One qualifier per claim. "It could potentially possibly be argued that the
policy might have some effect" becomes "The policy may affect outcomes."

### Vague attribution
Replace "experts say," "industry observers note," "some critics argue" with
named sources, or cut the claim.

---


### Thoughtful-essayist tells (added Nov 2026)

The fake-depth register: it performs insight instead of having it. Each is flagged with a rewrite
hint by the detector (`ESSAYIST` in the script). Examples: load-bearing, here's where I land,
make it land, name the thing, sit with it, does a lot of work, quietly, the tell is, the move is,
the real question is, zoom out, the through-line, the crux, fundamentally, the uncomfortable
truth, let's be honest, two things can be true, a feature not a bug, that's not nothing, which is
to say, put differently, table stakes, raise/clear the bar, punch above its weight, the good news
is, full stop, let that sink in, reads as, the shape of, the texture of.

### Punctuation and structure (added Nov 2026)

Semicolons in casual copy, trailing ellipses for suspense, a parenthetical aside in more than one
sentence in three, exclamation marks (none in reports, one at most elsewhere), emoji as bullets,
colon setups ("My take:", "The result:"), "not only... but also".

### Email softeners (added Nov 2026)

wanted to reach out, just wanted to, circling back, hope this finds you well, hope you're doing
well, per my last email, excited to share, thrilled to announce, delighted to, just checking in,
touching base, and "quick one" as an opener. Open with the point or the ask.
