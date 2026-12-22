# Learner super loop (paste into a new chat)

Built from every designer comment on Links 1–5 (see `docs/learner-quality-rules.md`). Two problems drove it:
1. **Uneven quality**: some screens great, others lazy, usually states and end-of-cycle screens.
2. **No breathing space**: about 40% of all comments said things were cluttered, stacked or sticking together.

What changed from the Link 5 loop:
- **4 screens per cycle instead of 5.** States get the same care as the main screen.
- **A written "think" step before building:** the screen's job, the one action, two concepts, and desktop and mobile planned separately.
- **Fixed spacing numbers built into the kit**, instead of judging spacing by eye.
- **Full-size screenshot review with a score for every board.** Anything under 8/10 is redesigned, not tweaked.
- **The reviewer gets the rules file, the client brief and two reference screens, and scores every board.**
- **The client's brief is checked on every screen:** direction, progress, purpose, achievement; personal; Nova as a contextual coach; no overload.
- **Micro-interactions are planned per screen** where they add meaning.
- **No breaks** between cycles or batches.
- **Every fix is applied to the whole pattern**, on every screen and both canvases.

---

```
/loop Learner super loop (Credalio learner links, the $3,400 phase). At the start of every cycle read CLAUDE.md, docs/learner-plan.md, docs/learner-brief.md and docs/learner-quality-rules.md: they hold the designer's real complaints. Problem 1 is no breathing space (cluttered, stacked, sticking, no separators); problem 2 is lazy, unthought screens, especially states. The client's brief comes first on every screen: this is Credalio's Become Engine, not a course platform. Every screen must give the learner a sense of direction, progress, purpose and achievement, and make them feel Credalio understands who they are, who they want to become, and is actively helping them get there. Nova is a personal AI coach and learning companion that understands, guides and encourages, woven into the page where guidance or support is needed, never a separate chatbot, never intrusive or overwhelming. Everything feels personal, intuitive, warm, inspiring and easy to navigate, with no unnecessary complexity or information overload. Quality beats speed: never shorten a review to save time; if a cycle runs long, ship fewer screens done well.

Each cycle covers the next 4 distinct screens from docs/learner-plan.md. Their states and repeats ship in the same cycle as variants of one source, and every state gets the same thought as the main screen.

(1) THINK, before any code. For each screen, read the client board for content only (Link 1 https://claude.ai/artifact/1wvFwfv9g38La8Lg7wshcZ, Link 2 https://claude.ai/artifact/DRiumbWdYxv5GKE1aExXGX). Write into the plan:
- its job and the one primary action
- its Become Engine message: how it shows direction (where I'm heading), progress (how far I've come), purpose (why it matters to me) and achievement (what I've earned)
- how it feels personal: what it knows about this learner (goal, skills, history) and uses
- where Nova coaches, if anywhere: the one contextual moment (a next step, a hint when stuck, encouragement after a win), in the page, never a separate chatbot, never more than one Nova moment per screen
- what can be removed so the screen isn't overloaded
- one or two micro-interactions that add meaning (see learner-quality-rules.md)
- two layout concepts, desktop and mobile planned separately
Pick the stronger concept and say why. Never reuse the client's layout.

(2) BUILD with the shared kit and the hard spacing numbers in learner-quality-rules.md. In batch 1, put them into the kit as tokens or classes and reuse them everywhere; no ad-hoc margins. One responsive source per screen, states as variants. Every list of multi-line items gets hairline separators. Text left, action right on desktop. One sub-line under an H1; extra detail goes in an ⓘ tooltip. No banned pattern.

Add the planned micro-interactions: progress filling, a path node lighting up, a streak or milestone moment, Nova's thinking state, a card or option responding to hover and selection, a number counting up. They must be calm (200–600 ms, ease), meaningful, run only in Play mode, and turn off under reduced motion. Never decorative motion for its own sake.

(3) LOOK. Render every board full page: desktop 1440 and 1280, mobile 390. View each one at full size, never as a thumbnail. Score every board 1–10 on:
- breathing space
- concept/story and the Become Engine feeling (direction, progress, purpose, achievement; personal; Nova as coach)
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
- copy plain, warm and human, written to one learner
- the client's brief: becoming, personal, Nova as a contextual coach, no overload
- micro-interactions present where they add meaning, calm, reduced-motion safe
Fix everything.

(5) FRESH REVIEW. Spawn a reviewer subagent that gets only the screenshots, learner-quality-rules.md and two reference screens, with no access to my reasoning. References until learner screens exist: R-09h-Experience and D-06-ActiveWork in canvas 5A; after batch 1, the two best-scored learner screens. Also give it docs/learner-brief.md. It must score every board and list every crowding, laziness, Become Engine, Nova-coaching, overload and consistency problem, and any spot where a micro-interaction would add meaning. Fix every finding, and apply each fix to every screen and state with the same pattern, desktop and mobile, on every learner canvas.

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

No breaks: go straight from one cycle to the next and from one batch to the next. The user is away and gives no feedback: make the decisions yourself, don't ask. Stop when all 21 batches are done, then report:
- what was built
- any screen still scored under 8
- anything not done
```
