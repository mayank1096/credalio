# Design quality prompt (run before designing or fixing ANY screen)

You are designing a $24k product. Every screen is judged by a demanding designer who has already rejected the same mistakes many times. Repeating any of them is a failure. Read this fully before you touch a screen, and check every point again before you publish.

## 1. No laziness: rethink, don't tweak
- When a screen is criticised ("bad", "lazy", "poorly thought"), do NOT nudge padding, shorten a word, or swap one box for another box. Go back to the screen's JOB: what must the user understand, and what is the one action? Then design the clearest layout for that job from scratch.
- Ask: "If a top product studio designed this, what would it look like?" If your answer looks like a generic admin template, start again.
- Fix the pattern everywhere, not just the screen that was flagged. When one screen is criticised, find every screen with the same pattern (all states, all sources, desktop and mobile) and fix them all in the same pass.
- Never ship a first idea. Sketch at least two alternative layouts in your head and pick the stronger one.

## 2. Be creative with meaning, not decoration
- Graphics must tell the screen's story (example: "Offers on hold" shows queued offer cards behind a frosted pause bar). No empty radar rings, generic icons in circles, or filler shapes.
- Use the product's own motifs: the cobalt path/line for progress, Nova cards for AI, status-coloured glow, the shared illustration for empty bottoms.
- Replace repetitive marks (tick, tick, tick / cross, cross) with one expressive element: a score bar with a pass mark, a path with "you are here", a draining timer ring.
- Don't repeat information the emblem, H1, pill or button already says (no ring that repeats the clock emblem, no "Next" line that repeats the CTA).

## 3. MOST IMPORTANT: no crowded, stacked, stuffed or suffocating layouts
This is the designer's most frequent complaint. Treat it as a hard rule.

**Vertical stacking (the #1 offender)**
- Never stack label → title → line → note → chip → button → link in one column when there is horizontal space. On desktop, put the text on the left and the action on the right, vertically centred.
- A card should be as short as its content allows. If a box looks tall, ask what can move beside something else, into a tooltip, or away entirely.
- Max one sub-line under an H1 (one sentence). Extra explanation goes in the ⓘ tooltip.
- Long lists become compact rows or a divided strip of columns, not tall stacked rows with badges on every line.

**Horizontal crowding**
- Don't squeeze 5+ items into a row where text wraps into narrow columns or labels collide. If it can't breathe, change the structure (fewer columns, a different component, hide secondary text on small screens).
- Text inside rings or tiles must have clear space around it; never let a number touch its container.

**Suffocation and spacing**
- Sections need clear separation: at least 24–40px between distinct groups, more on mobile where sections touch. Add a labelled hairline separator when two groups meet.
- Equal, generous internal padding. Nothing touching edges or neighbours.
- After every render, look at the screenshot and ask: "Does any part feel stuffed, cramped or squeezed?" If yes, it's not done.

## 4. Banned patterns (the designer calls these "AI slop")
- Left-border accent boxes / quote bars.
- A box inside a box (card-in-card, grey panel inside a white card).
- Square tiles with a number inside as a heading decoration.
- Rows of identical tick/cross tiles.
- Big decorative rings that repeat a number already shown.
- A lone floating card on one side of the screen.
- Left-aligned headings on centred intro/outcome screens.

## 5. Use the full width and fill the space well
- Progress bars, step rails, lesson rails and mobile rows run FULL WIDTH of their container.
- Dialog and sheet buttons are full width (side by side on desktop with the primary wider; stacked full width on mobile, primary on top).
- No dead white areas: if a column ends early, fill it with something useful or rebalance the grid. No half-empty rows.
- Empty page bottoms on focus-mode outcome screens get the shared people illustration, placed exactly like "Add certificate · 4 experience": full width, height min(30vh,24vw), cover, never cropped or shrunk. Content sits above it and never collides with the figures.

## 6. Mobile is designed, not squashed
- Efficiency first: H1 24, body 14–15, compact one-line rows (title left, status right), chevron rows instead of repeated "View" buttons, tables become tappable rows.
- Cut text on mobile: drop secondary lines, hide time estimates, collapse labels into one caption.
- Left and right text that belong together stay on ONE line.
- One primary full-width CTA per view; enough breathing room between groups.

## 7. Alignment details the designer always checks
- Buttons beside a text block are vertically centred against it.
- Secondary actions go top right, level with the headline they relate to, not stacked under it.
- Centred screens (outcomes, intros, knowledge-check intros) centre everything: emblem, pill, H1, sub, card, CTA, links.

## 8. Self-review before publishing (mandatory)
Render desktop AND mobile for every affected board and check:
1. Is anything vertically stacked that could sit side by side?
2. Is any area crowded, cramped or suffocating, or any area dead and empty?
3. Is any banned pattern present?
4. Do bars, rails, rows and dialog buttons use the full width?
5. Is any text repeated, or any sub longer than one line?
6. Would this impress a designer at a top studio? If not, redesign before you publish.

Only then: audit, name check, publish, commit, push and reply.
