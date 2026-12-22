# Learner quality rules (from every designer comment on Links 1–5)

Source: 41 canvas comments and about 30 chat corrections from the Link 5 review (Dec 2026), plus the earlier `design-quality-prompt.md`, the Landing and Link 4 checklists and the brand deck review.
These are the mistakes that keep coming back. Each one has cost a review round. Read this before designing any screen, and check every screen against it before publishing.

## What went wrong, by how often the designer flagged it

| # | Mistake | Share of comments | Real comments (abridged) |
|---|---|---|---|
| 1 | **No breathing space**: things stacked too close vertically or horizontally, sections touching, text touching edges | ~40% | "pls have some breathing space here all these are too much closely vertically stacked" · "this is sticking too much" · "too much sticking should have space" · "This new section is touching the Top section too much looks suffocating" · "the number inside this progress circle is suffocating" · "the horizontal spacing is not equal… sticking together too close" · "heading and subheading space from top and bottom is inconsistent" · "cluttered" · "what is this rubbish clutter" |
| 2 | **Lazy, unthought design**: the first idea shipped, generic layout, no story | ~30% | "Bad design, lazy design" · "very poorly thought design" · "worst thought design, on both mobile and desktop" · "bro this design is so soo sooo bad on all screens" · "This graphics is not good. Please think deeper and creatively" · "this is not good design pls redesign it" |
| 3 | **Wasted height / wrong placement**: buttons under text instead of beside it, tall boxes, buttons dumped at the bottom | ~15% | "These two buttons can go on the right side… the vertical height of the box can be smaller" · "This button can be on the right side. We are unnecessarily increasing the vertical height" · "these button are too much at the bottom" · "these 3 buttons are chaotic" · "too long page" |
| 4 | **No separators**, so lists are hard to scan | ~10% | "so much stacked closely, its hard to scan, have the separators" · "there should be separators between these chats. apply to all the places like this" · "Hard to scan, everything sticking to each other, add separators" · "there should be one horizontal line too between both the rows" |
| 5 | **"AI slop" patterns** | ~10% | "square AI slop looking square and the number inside it" · "onee card on the right separately floating looks awkward" · rows of Q1 Q2 Q3 tick tiles ("bad design, lazy") |
| 6 | **Dead space / empty screens** | ~8% | "too empty screen" · "the white dead space on the bottom left side is looking bad" · "unnecessary empty space up and down" |
| 7 | **Inconsistency** | chat, repeated | Outcome screens left-aligned when every earlier one is centred ("You are not maintaining consistency… check all") · bottom illustration cropped or too short on some screens · a fix made on one canvas but not the other |
| 8 | **Mobile not designed** | inside 1–3 | "left and right text both should be in one line" · "this should be in one line" · "these can be vertically stacked" · "full width pls" · "touch base of the box" |
| 9 | **Delivery artefacts** | brand deck | soft shadows / blends turning into boxes in PDFs · copying another brand's graphic style · copy that reads machine-written · any mention of Claude/Anthropic |

**The pattern behind 1 and 2:** quality was uneven, not uniformly low. Screens built with care were fine; screens built fast at the end of a cycle, or states built as quick variants of a good screen, were the "pathetic and lazy" ones. Self-review looked at thumbnails, where crowding is invisible, and reviewers found problems but nothing forced a redesign instead of a tweak.

## Hard spacing rules (numbers, not taste)

Use these values everywhere. Put them in the shared kit once (classes or CSS variables) and use the kit; never set ad-hoc margins per screen.

| Where | Desktop | Mobile |
|---|---|---|
| Between page sections / cards | 32–40px | 24–28px |
| Inside a card: padding to its edge (text, icons, buttons) | 28–32px | 20px |
| Between groups inside a card (e.g. stats → list → actions) | 24px **plus a hairline** | 20px plus a hairline |
| List rows | a 1.5px hairline between every row, 16px above and below each row's content | 14px above and below |
| Heading → its sub-line | 8px | 6px |
| Label → its value | 4–6px | 4px |
| Text inside a ring, chip, tile or pill | at least 22% of the shape's size clear around the text | same |
| Buttons in a row | 12px apart | 10px apart; never 3 buttons in one mobile row |
| Below the top bar | 28px | 28px |
| Under the H1 block before the first card | 28px | 24px |

Rules that go with the numbers:
- **Any list of 2+ multi-line items gets hairline separators.** Chats, events, cases, transactions, questions, requirements, history rows. No exceptions.
- **Never stack label → title → line → note → chip → button → link in one column** when there's horizontal room. Text left, action right, vertically centred.
- **Cards are as short as their content.** If a card looks tall, move things beside each other, into a tooltip or out.
- **One sub-line under any H1** (one sentence). Everything else goes in the ⓘ tooltip.
- **No two pieces of content closer than the table says**, including a number and the ring around it, a meter and its label, and a section and the one above it.

## Design rules (no laziness)

1. **Start from the screen's job**, never from the client's layout: what must the learner understand, what is the one action, what is the emotion (direction, progress, purpose, achievement)?
2. **Two concepts before building.** Write both in one line each, pick the stronger, say why.
3. **Every screen tells its story with one meaningful visual**: the cobalt path with "you are here", a progress ring with the pass mark, a timeline, the learner's goal, an earned credential, Nova's next step. Never filler shapes, generic icons in circles or decorative rings that repeat a number.
4. **States are designed, not copied.** A "passed", "failed", "empty", "paused" or "error" state gets its own thought: the emblem, the headline, what changes and what to do next. It must look as considered as the main screen.
5. **Banned ("AI slop")**: left-border accent boxes, box-inside-box, square tiles with a number, rows of identical tick/cross tiles, a lone floating card, decorative rings repeating a number, left-aligned headings on centred screens, emojis, rainbow colours.
6. **No dead space.** Columns end together; half-empty rows get rebalanced; empty bottoms on focus/outcome screens get the shared illustration, full width, uncropped (as on "Add certificate · 4 experience").
7. **Desktop uses the width**: actions top right level with the heading; secondary actions beside, not below; bars, rails and dialog buttons full width.
8. **Mobile is designed separately**: H1 24, body 14–15, one-line rows (left and right text on one line), full-width primary, 2 buttons max per row, chevron rows instead of repeated "View" buttons, swipe chip rows, accordions for secondary content.

## Micro-interactions (add where they mean something)

Plan one or two per screen in the THINK step. Good uses, all in keeping with "the feeling of becoming":
- progress that fills when the screen opens (course, journey, goal, streak, wallet balance)
- the cobalt path: the current node lights up, completed nodes settle, the line draws towards the next step
- a milestone or achievement moment: the emblem lands, confetti only on real success screens
- Nova's thinking state before every reply (existing `nv-think`), and Nova's card easing in when it has a next step
- numbers that count up (score, hours, credits earned)
- cards, options and chips answering hover, press and selection; a saved or added item confirming itself
- skeletons that resolve smoothly while content loads
Rules: calm and quick (200–600 ms, ease-out), never looping for attention, never blocking reading. They only run in canvas Play mode and must switch off under `prefers-reduced-motion`. No motion on every element: one or two meaningful moments per screen.

## Consistency rules

- Reuse the kit (`ds-*`, tipx, `ko-*` outcome layout, Nova card + thinking state, coins). If something is missing, add it to the kit, then use it.
- Outcome screens (success, pending, failed, processing) are centred: emblem → status pill → H1 → sub → card → CTA → small links. Always.
- When the designer flags one screen, fix the pattern on **every** screen and state that has it, desktop and mobile, on every canvas.
- Same spacing, same row pattern, same header pattern across the whole learner product.

## Delivery rules

- No soft shadows, blurs, blends, masks or opacity tricks in anything exported to PDF; use flat colour and hairlines.
- Copy is plain and specific. No stock phrases ("seamless", "unlock", "elevate", "journey awaits", "X, not Y" slogans, em dashes). Read it aloud: if it sounds like marketing filler, rewrite it.
- Never mention Claude, Anthropic or AI-built anywhere delivered. Check text, metadata and file names.
