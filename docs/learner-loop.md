# Learner super loop (paste into a new chat)

Built from every designer comment on Links 1–5 (see `docs/learner-quality-rules.md`). Two problems drove it:
1. **Uneven quality**: some screens great, others lazy, usually states and end-of-cycle screens.
2. **No breathing space**: about 40% of all comments said things were cluttered, stacked or sticking together.

What changed from the Link 5 loop:
- **4 screens per cycle instead of 5.** States get the same care as the main screen.
- **A written "think" step before building:** the screen's job, the one action, two concepts, and desktop and mobile planned separately.
- **Fixed spacing numbers built into the kit**, instead of judging spacing by eye.
- **Full-size screenshot review with a score for every board.** Anything under 8/10 is redesigned, not tweaked.
- **The reviewer gets the rules file and two reference screens, and scores every board.**
- **Every fix is applied to the whole pattern**, on every screen and both canvases.

---

```
/loop Learner super loop (Credalio learner links, the $3,400 phase). At the start of every cycle read CLAUDE.md, docs/learner-plan.md, docs/learner-brief.md and docs/learner-quality-rules.md: they hold the designer's real complaints. Problem 1 is no breathing space (cluttered, stacked, sticking, no separators); problem 2 is lazy, unthought screens, especially states. Quality beats speed: never shorten a review to save time; if a cycle runs long, ship fewer screens done well.

Each cycle covers the next 4 distinct screens from docs/learner-plan.md. Their states and repeats ship in the same cycle as variants of one source, and every state gets the same thought as the main screen.

(1) THINK, before any code. For each screen, read the client board for content only (Link 1 https://claude.ai/artifact/1wvFwfv9g38La8Lg7wshcZ, Link 2 https://claude.ai/artifact/DRiumbWdYxv5GKE1aExXGX). Write into the plan:
- its job and the one primary action
- its Become Engine message: direction, progress, purpose or achievement
- where Nova helps as a coach, if anywhere, in the page, never as a separate chatbot
- two layout concepts, desktop and mobile planned separately
Pick the stronger concept and say why. Never reuse the client's layout.

(2) BUILD with the shared kit and the hard spacing numbers in learner-quality-rules.md. In batch 1, put them into the kit as tokens or classes and reuse them everywhere; no ad-hoc margins. One responsive source per screen, states as variants. Every list of multi-line items gets hairline separators. Text left, action right on desktop. One sub-line under an H1; extra detail goes in an ⓘ tooltip. No banned pattern.

(3) LOOK. Render every board full page: desktop 1440 and 1280, mobile 390. View each one at full size, never as a thumbnail. Score every board 1–10 on:
- breathing space
- concept/story
- hierarchy
- mobile
- consistency with earlier screens
Any board under 8 is redesigned from its job, not tweaked, then re-rendered and re-scored (at most 2 rounds). If it is still under 8, record it in the plan.

(4) QUALITY PASS. Run docs/batch-quality-prompt.md and the checklist in learner-quality-rules.md. Check:
- spacing numbers met
- separators present
- nothing stacked that could sit side by side
- no dead space
- outcome screens centred
- mobile rows on one line
- no banned pattern
- copy plain and human
Fix everything.

(5) FRESH REVIEW. Spawn a reviewer subagent that gets only the screenshots, learner-quality-rules.md and two reference screens, with no access to my reasoning. References until learner screens exist: R-09h-Experience and D-06-ActiveWork in canvas 5A; after batch 1, the two best-scored learner screens. It must score every board and list every crowding, laziness, Become Engine and consistency problem. Fix every finding, and apply each fix to every screen and state with the same pattern, desktop and mobile, on every learner canvas.

(6) SHIP.
- audit.py + cleancss.py
- name grep: claude|anthropic must return nothing
- wire every button (unwired = #)
- no page errors, broken images or broken links
- measure and set board heights
- check the 512-file limit
- re-read the live canvas before publishing, then publish
- update screens.md and the Progress section of docs/learner-plan.md, including the scores and any board still under 8
- commit as mayank1096 with no trailers, git pull --rebase, push

Canvases: L1 for batches 1–9, L2A for 10–16, L2B for 17–21. Create each from the Design artifact type when its first batch starts and record its link in the plan. Never re-run an old generator over live files.

No break between cycles. After each batch, take a 5-minute break, then continue. The user is away and gives no feedback: make the decisions yourself, don't ask. Stop when all 21 batches are done, then report:
- what was built
- any screen still scored under 8
- anything not done
```
