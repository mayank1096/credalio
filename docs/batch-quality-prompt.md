# Batch quality pass (paste after every batch)

Do a full quality pass on everything built in this batch, desktop (1440 and 1280) and mobile (390). Render every board, look at it, fix it, and render again. Don't report "done" until you have seen each board after the fixes.

**1. Spacing and breathing room**
- No crowded or suffocating screens. Generous section padding, clear gaps between header, content and actions; at least 28px under bars on mobile.
- Related things grouped, unrelated things separated (gap or a hairline). No text touching borders, lines or other elements.
- No card inside a card, no box inside a box just to hold one line.
- Consistent rhythm: the same spacing for the same kind of element across the batch.

**2. Overlap, clipping and overflow**
- Nothing overlaps or is cut off: text, badges, tags, avatars, coins, tooltips, sticky bars, dropdowns, dialogs.
- No horizontal scroll on mobile. Long words and numbers don't break the layout.
- Board heights fit the content: no clipped bottoms, no big empty tails.
- Dialogs and confirm cards centred; drawers become bottom sheets on mobile.

**3. Layout quality (desktop)**
- Use the width well: no half-empty rows, no lonely small cards, main column and rail end together.
- No needless line breaks: titles, buttons and chips don't wrap to 2–4 lines when a better layout fits them on one.
- One clear primary action per screen; secondary actions visibly secondary.

**4. Mobile**
- Efficiency first: compact rows, H1 24, body 14–15, full-width primary button, sticky bottom actions in flows.
- Long content in accordions, chip rows swipe, tables become cards.
- Touch targets ≥ 44px (invisible hit area on small links). Nothing stuffed under the top bar.

**5. Design quality, not low effort**
- Every screen must feel like a $24k product: premium, calm, intelligent, "the feeling of becoming". If a screen looks like a plain form, a default list or a copy of the client wireframe, redesign it.
- Find the job of the screen and give it a clear focal point (hero number, progress path, status emblem, visual summary) instead of stacked grey boxes.
- Use real visual ideas: progress paths, rings, timelines, illustrated empty states, data shown as visuals, not just text.
- Don't copy the client layout. Think from scratch.

**6. Motion (world-class, not gimmicky)**
- Look for 2–3 places in the batch where a meaningful animation makes it feel alive: progress filling, status changing, success moments (confetti on the outcome screens), Nova thinking, cards settling in, a live pulse on "in progress", a timer, a reveal.
- Smooth and calm (ease, 200–600 ms), and it turns off under reduced motion. Animations only run in Play mode.

**7. Consistency with the system**
- Use only the shared kit (buttons, chips, tags, options, inputs, tooltip, outcome layout, Nova card, coins); if something is missing, add it to the kit first.
- Colours: navy text, one cobalt accent, status colours only for status (green done, cobalt in progress, amber action, grey not started). No rainbow colours, no emojis.
- Tags, chips and pills are weight 500; 600 only for headings, buttons and key values. Creio always gold; Credits always the cobalt C coin.
- Explanations go in an ⓘ tooltip, not extra paragraphs. Don't repeat the H1 in the sub. No screen-ID eyebrows.
- Outcome screens use the one standard outcome layout.

**8. Copy**
- Warm, short, human, UK spelling ("Organization" with a z). No "teach/teacher" in creator copy. No placeholder or lorem text.
- Client content kept, but trimmed where it overloads the screen.

**9. Working prototype**
- Every button that leads somewhere is linked; unwired ones are `href="#"` on purpose.
- No page errors, broken images or broken links. States switch with the right prop.

**10. Finish**
- Run the audit and CSS cleanup (no unused CSS, no build comments or dates in code).
- Fit heights, fix overlapping boards on the canvas, check the live canvas before publishing, publish, commit and push.
- Nothing anywhere mentions Claude, Anthropic or AI-built.
- Reply with a SHORT list: what you fixed, anything you could not fix and why, and anything that needs my decision.
