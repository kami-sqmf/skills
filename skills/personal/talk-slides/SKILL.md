---
name: talk-slides
description: Design and build the slide deck for a class report or talk, with several real versions of each page for the user to choose from. Use when the user says "做簡報", "做投影片", "改投影片", "照上次的方式做簡報", "把講稿做成簡報", or a finished script needs slides.
---

# Talk slides

Talk to the user in Traditional Chinese; Chinese on the slides follows `chinese-documentation`.

This is the last of three parts: **research → script (`talk-script`) → slides**. For a new deck without a settled script, do that part first, unless the user wants only the visuals. For a change to an existing page, go straight to it and follow "While editing" and "Build limits".

What repeats from deck to deck is the way of working: the user judges real pages, not descriptions. What a deck looks like is decided fresh each time.

## Examples are evidence, not templates

[references/examples.md](references/examples.md) describes three finished decks that look different from each other on purpose. Open it at two moments only:

1. **After** you have written down your own directions for this topic, to check them against the level of finish the user accepts.
2. When the user asks to reuse something from a named deck. Reuse that thing and design the rest.

Every look you propose must have a reason from this topic: its objects, its setting, its mood. When you present directions, at most one may borrow its palette or signature device from an example, and it says so.

## 1. Direction

Read the script and note what this subject looks like: its physical objects, documents, places, shapes. Offer 2 to 4 directions as real covers in a separate **review deck**. Each direction fixes a palette with roles (background, main, light main, one accent, ink), a type pairing and one visual motif. If the user supplies a reference deck, ask or infer which parts to take from it (colour, structure, tone) and take only those.

## 2. Skeleton

With the direction chosen, settle the pages that carry no content, one kind at a time, 2 to 4 versions each: cover, contents, chapter divider, references. What each has to do:

- **Cover**: the subject is obvious at a glance; the subtitle is clearly quieter than the title.
- **Contents**: after reading it, the audience knows what this talk will do.
- **Divider**: feels like a scene change, and shows where we are and how much is left.
- **Navigation**: every content page says which chapter it is in and how far along. How it looks is part of the direction.
- **References**: one source per entry with its link, scannable, plus an AI-use line that is true for this team and fits the course rules.

Done when the user has kept one of each. The review deck is now the main deck.

## 3. Content pages, chapter by chapter

1. Write a **split table**: what each chapter covers, and which analogy, picture and number it owns. Check it for repeats before drawing.
2. Give each chapter its own trial deck, with fonts and shared styles copied from the main deck. In a project, chapters can run in parallel threads if the user wants that.
3. Design each page from its own content. Name what the audience must see (a wait, a shortfall, a trade-off, a flow, a part of a whole), then use `brainstorm` for ways to make it visible, and build about three that differ in idea, not in arrangement. Build all of them when the user says 全部做. Label versions on the page and put the spoken lines in the notes.
4. Refine the version the user keeps. Deleted pages are rejected ideas and stay gone.

A row of cards with a title is the default everyone reaches for. Use it when the content really is a set of equal items.

## 4. Merge

Copy approved pages into the main deck behind their divider, with styles scoped to the chapter. When a page count changes, update every place that shows it in one pass: page numbers, contents, divider lists, progress marks on all pages including the appendix. Bring the script in line with the final pages.

## 5. Appendix

List candidates before building: things the speaker promised to put there, sources cited in a footer but missing from the references, calculations and definition differences the teacher is likely to ask about. The user picks; references plus one or two worked calculations is often enough.

## 6. Check and hand over

Screenshot every page (`artifact-emulator` where available) for overlap, overflow, uneven gaps and too many accents; match each footer source to its page and to the references. For a wider critique use `design-critique`. Custom fonts may not load in your preview, so ask the user to confirm them on the page. List numbers still unverified.

For Canva: export from Slides as PowerPoint with current fonts (editable), then import.

## What the user's eye wants

These held across decks:

- One focus per page and few colour blocks: the main colour, neutrals, one accent.
- Alignment, symmetry and even whitespace are the most frequent corrections. Close a gap by resizing or centring the layout, not by enlarging the text.
- 「大一點」 means a small step, 2 to 6 px on a 1920-wide slide.
- Small illustrations stay simple; contrast in quantity reads better than detail.
- Empty space gets information or stays empty; no filler sentences.
- Title hierarchy: a quiet subtitle, normal weight, sitting right under the title.

## While editing

- The user edits the live deck while you work. Re-read the live file before every change, work on that version, and keep their wording, positions and deletions. On a version conflict, re-read and reapply.
- Liking one element is not a request to spread it. Do what was said and offer the rest in a line.
- 「A＋B」 or 「融合」: add a combined version at the end and keep the originals for comparison.
- 「退步了」 or 「變差了」: return to the previous version and try a different direction.
- A bare number is the item in a list you just gave, otherwise usually the page position. Act on the likelier reading and say which you used.
- A screenshot showing old content: check which page it is and whether their tab is stale before changing anything.

## Build limits

Default to the Slides artifact type and read its own instructions first; use another format when the user names one. Before building in Slides, read [references/slides-build.md](references/slides-build.md): it lists failures that are silent, such as fonts that never load and blocks that vanish.
