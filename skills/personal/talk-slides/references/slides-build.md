# Slides build notes

Learned on real decks, last confirmed 2026-12. The Slides type changes, so its own instructions win where they differ.

## Fonts

- A font loads only if it is registered under `faces` in `project/deck.json`. An `@font-face` rule in `deck.css` silently falls back.
- Uploaded fonts: woff2, subset to common Traditional Chinese plus the deck's own text, about 1 to 2 MB each. A 3 to 7 MB file may never finish loading. Keep the family name from the font file, so Canva matches it.
- A font file that is already bold needs `font-weight: 700` in CSS, or the page will not match it.
- To reuse fonts from another deck, copy the assets with `copy_asset` and use the new `/_blob/` addresses.
- Text inside an SVG ignores custom fonts. Put words in `<p>` over the drawing.
- Chinese set in a monospaced Latin font gets half-width gaps.

## Elements

- At most 24 positioned elements inside one div, nested ones included. Past that the whole block disappears. Merge pure shapes into one SVG, or split the block.
- A wrapper div needs its own position, offsets and size, or everything in it drops down the page.
- Elements the user may want to drag go directly under `section`; children of a positioned wrapper can turn read-only in the editor.
- Keep a filled or bordered box and its text as two separate elements, or Canva shifts them.
- One font size per text box. Split a number from its unit, and give the number `white-space: nowrap` with room to spare.
- Use a div for an intentionally empty cell; an empty `<p>` shows "Text" in the editor.
- Shadows can be lost on export; prefer a border or a solid shape behind. One soft glow on a navigation pill did survive import to Canva, so test before relying on it.
- In nested rounded shapes, make the inner radius smaller so the curves run parallel.

## Publishing

- The editor may rewrite a page the user touched as `data-flat` with inline styles only. Edit the values in that version.
- Saves count against a shared daily limit, so gather changes into few publishes.
- With several writers, send new slide files first, then change only the `order` in `deck.json`.
- If a publish is refused as restoring an old version, re-read the live deck to confirm nothing newer is being lost before you change anything.
