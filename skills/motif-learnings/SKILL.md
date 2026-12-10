---
name: motif-learnings
description: "Captures learnings at the close of every Motif project or work session: what worked, what broke, what to reuse, then logs them to a canonical learnings log with a mirror in the project's `learnings.md`, and proposes the matching skill edits. Use on 'close out', 'wrap up', 'capture learnings', 'retro', 'what did we learn', or at the end of any multi-step project. Not for logging accomplishments."
---

# motif-learnings

The owner wants a learnings capture after every project that the next one can reuse. This skill
runs it.

## When it runs
- At the end of any multi-step project or build (offer it in one line if the owner hasn't asked).
- On "close out", "wrap up", "capture learnings", "retro", "what did we learn".

## Steps

1. **Gather evidence.** Re-read this session's decisions, failures, retries, the owner's
   corrections and anything that took longer than it should have. Read the project's existing
   `learnings.md` so you don't repeat a lesson already logged.
2. **Draft 3 to 8 lessons**, each one line in the house format:
   `- YYYY-MM-DD | <phase or topic> | <what happened, with the number or fact> | <do next time>`
   Keep only lessons that change future behaviour. The owner's stated preferences count as lessons
   when they are new. Skip generic advice.
3. **Tag each lesson** with where it should live next: `skill:<name>` (a skill should change),
   `project` (only this project), or `all` (every Motif project).
4. **Show the list** and ask for a yes or edits.
5. **Write** after the yes:
   - Mirror: append to `<project>/learnings.md` (create the folder if the
     project uses the standard layout and it is missing).
   - Canonical: your back office or learnings database. If you don't have one yet, append `all`-tagged lessons to
     `learnings/master-learnings.md` in your ops workspace. When the
     back-office learnings endpoint exists, post there instead and keep the markdown as the mirror.
   - Lessons tagged `skill:<name>`: propose the edit to that skill with `propose_skills` (as an
     `improvement` with `edits`), one card per call, at most three skills per call.
6. **Close** with one line: how many lessons, where they were written, which skill edits are
   waiting for review. Offer the daily accomplishments log if the session also produced outcomes.

## Recurring skills
For scheduled skills, the lessons file is the skill's own `lessons.md`. On day 5
of a new recurring skill, run step 2 over its lessons file and propose edits.
