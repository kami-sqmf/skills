---
name: talk-script
description: Turn research into a spoken script for a class report or talk, from storyline to outline to word-for-word lines with timing. Use when the user says "寫講稿", "寫逐字稿", "上台要講什麼", "口白", "講稿大綱", or a talk needs its content settled before slides.
---

# Talk script

Talk to the user in Traditional Chinese; the script is in the language of the talk, and Chinese follows `chinese-documentation`.

This is the middle of three parts: **research → script → slides** (`talk-slides`). The script settles what is said, so slides never have to.

## 0. Research in hand

The script draws only on a research report. If one exists, read it. If not, build it first with the skills that already do this:

- a company, industry or case → the `biz-analysis-team-framework` lens (in the `nuwa-tw` plugin; full version under its `examples/`)
- a topic with its own lens (such as an ERP implementation framework) → that one as well
- a topic no lens covers → offer `nuwa-tw` to distil one, or use `research` for plain fact gathering

A lens is a way to look, so do your ordinary full analysis first and use it to go deeper. If none of these are installed, research directly.

The report is ready when every number that might be spoken has a source link, a year, a scope (consolidated or parent-only, full year or quarter) and an evidence grade: 一手 / 一手自述經媒體刊載 / 二手 / 推論. Where the textbook and the evidence disagree, both are recorded. What could not be found says 查不到.

## 1. Frame

Settle on one question card, skipping anything the brief or files already answer: topic and required parts, time limit, how many speakers, whether the grading split is binding, who is listening.

## 2. Storyline

Offer 2 or 3 storylines that differ in kind, and let the user pick. A storyline is one thread the audience can follow from the first sentence to the last. Following an object, opening on a mystery, defending a decision, comparing two rivals and running a trial are all storylines; find the one this material wants. Test each: can every required part hang on it without a detour?

## 3. Outline

One line per slide: its single point, and what is said to make it. List the candidate numbers separately with a recommendation for each. Stop here until the user has reacted; direction is cheap to change now and expensive after the full script.

Emoji comments the user leaves on a document are feedback: 👍 good, 👀 wants to understand more, 🫣 awkward. When the meaning is unclear, ask on a card what bothers them.

## 4. Full script

Write it as speech, with a time range on every slide. Chinese runs about 285 characters a minute including pauses; add time for audience interaction.

- **Concrete before abstract.** Give each abstract idea a situation the audience has lived through. When the user says something is 抽象, replace the principle with a scene: who asks whom, what goes wrong.
- **Few numbers.** About six carry the talk; the rest go to footers, notes or the appendix. Invented figures are called 示範.
- **Say it once.** Each analogy, figure or story belongs to one slide; later slides may echo it in a sentence.
- **One caveat, early.** Gather the 查不到 disclaimers into a single line and leave details to the appendix.
- **An ending the audience takes part in.** Make them use what they just heard, and know the answer you would defend.

Titles are where the user likes drama: short, like a news headline, playful. The exaggeration stays in the title while the spoken line stays true. Use everyday words and politically neutral material. Read each title aloud for a wrong word break (「這張訂單卡在哪」 reads as 訂單卡). For a title or chapter names, use `brainstorm`.

## 5. Independent review

Have a reviewer with a fresh context window read the script without your opinions. Ask for: real running time, repeats, one name used for two things, claims the evidence cannot carry, terms used wrongly, and whether the ending's premise holds. Show the user the proposed changes, with before and after wording, and edit once they agree.

## While editing

Read the latest version first, since the user edits the document too. Change what was asked; a correction you notice yourself is a suggestion, not an edit. A question such as 「這樣有關係嗎」 gets an answer and a recommendation, with the script untouched.

Done when the timing fits, the user has approved titles and lines, and unverified numbers are listed for them to check before the talk. Then hand over to `talk-slides`.
