# Learner links · plan (start here)

Brief and client direction: `docs/learner-brief.md` (read it first). Client canvases are a **content source only**; design from scratch.
- **Learner Link 1 · Learner, people & account**, client canvas https://claude.ai/artifact/1wvFwfv9g38La8Lg7wshcZ (board list saved in `reference/learner1/project/canvas.json`; read board files from the client artifact with the Artifact tool as needed).
- **Learner Link 2 · Explore Learning**, client canvas https://claude.ai/artifact/DRiumbWdYxv5GKE1aExXGX (`reference/learner2/project/canvas.json`).

## Scope
| | Client boards | Real screens | Notes / rules boards | Placeholders |
|---|---|---|---|---|
| Link 1 | 251 | **222** | 26 | 3 |
| Link 2 | 470 | **405** | 50 | 15 |
| Total | 721 | **627** | 76 | 18 |
Every real screen gets desktop (1440) + mobile (390): about 1,250 boards. Notes/rules boards become content (tooltips, copy, states), not boards.
Placeholders ("Stub-…") point to other links; wire those buttons to `#` or to our existing boards.
Counts are approximate (sorted by board name and size).

## Agreement (2026-12-21)
$3,400 for both learner links, 2–3 weeks. Milestones: $1,200 to activate, $1,100 after complete delivery, $1,100 after revisions.
Brand guidelines deck for the client: `design/brand/` (built by `design/tools/brand/deck/deck.py`); reuse its colours, type and logo SVGs.

## The feeling (from the client, never lose it)
Credalio's **Become Engine**: not a course platform, an experience that helps people become the next version of themselves.
- Every screen answers: **where am I heading, how far have I come, why it matters, what have I achieved** (direction, progress, purpose, achievement).
- **Nova = personal AI coach and companion.** Woven into the page where help is useful (a next step on the dashboard, a tip when stuck, encouragement after a milestone). Never a separate chatbot page, never popping up everywhere.
- Personal, intuitive, warm, inspiring, easy to navigate. Less on each screen. No information overload.
- End feeling: "Credalio knows who I am, who I want to become, and is helping me get there."

## Canvases (512-file limit, ~2 files per screen)
- **Learner L1** (batches 1–9): ~222 screens → ~450 files.
- **Learner L2A · Explore, access & learning** (batches 10–16): ~225 screens.
- **Learner L2B · Collections, backpack, rewards, wallets & Nova** (batches 17–21): ~180 screens.
Create each canvas from the Design artifact type when its first batch starts; record its link here.

## Batches (client prefixes in brackets)
| # | Batch | Canvas |
|---|---|---|
| 1 | Learner shell, profile menu / role switch (GLB), Nova coach patterns; adaptive dashboard part 1: new learner, journey being prepared / ready / pending (DSH-01, DSH-02) | L1 |
| 2 | Dashboard part 2: active, programme, certification, overdue, returning, schedule disrupted, access interrupted, goal completed (DSH-03…06) | L1 |
| 3 | Learning Intelligence Profile: overview, goal, skills, qualifications, CV with Nova, preferences (LIP) | L1 |
| 4 | My profile (PRF) + identity verification (KYC) | L1 |
| 5 | Community overview + discover (COM, CDS) | L1 |
| 6 | Community space, discussion, member profile (CSP, CDD, CMP) | L1 |
| 7 | Messages: inbox + conversation (MSG, CNV) | L1 |
| 8 | Notifications centre (NTF) + account & settings (SET) | L1 |
| 9 | Help & support + support requests (HLP, SUP) | L1 |
| 10 | Explore learning + browse courses / certifications / career paths / programmes (EXP-001…005, shared catalogue states) | L2A |
| 11 | Details pages: course, certification, career path, programme (EXP-006…009) | L2A |
| 12 | Access: DLP confirmation, credit purchase, access options, top-up (ACC-001…004) | L2A |
| 13 | Payment method, processing & result, access success (ACC-005…007) | L2A |
| 14 | My learning + course workspace + formal assessment (MYL, WS, ASM) | L2A |
| 15 | Certification, career path and programme workspaces (PCW, CP, PG) | L2A |
| 16 | Assignments + schedule (ASG, SCH) | L2A |
| 17 | Collections, collection details, sharing (COL, COLD, CS) | L2B |
| 18 | Digital Backpack: credentials, evidence, sharing & verification (DBP) | L2B |
| 19 | Learning rewards: activity / LAS, streaks, seasons, claim MFORGE (RWD) | L2B |
| 20 | Wallets: DLP, credits, Creio, MFORGE, activity (WAL) | L2B |
| 21 | Nova AI coach workspace + AI learning journey (AIC, AJ) | L2B |
After batch 21: audit, then handoff (same set as Link 5; tools in `design/tools/link5/`).

## How each batch runs (same as Link 5)
To run it unattended, paste the loop in `docs/learner-loop.md` into a new chat. **Read `docs/learner-quality-rules.md` first**: the designer's real complaints, with hard spacing numbers.
1. Read the client boards for the batch (content only). Apply the designer's rule in `CLAUDE.md`: think from scratch, $24k quality.
2. Build with the shared kit (`design/generator/landing3/kit.py` values, `design/generator/link5/v5kit.py` shell patterns): one responsive source per screen, states as variants, desktop + mobile boards.
3. Run `docs/batch-quality-prompt.md` on the batch and fix everything.
4. Fresh reviewer subagent (not anchored on our reasoning) checks UX/UI and consistency with earlier screens; fix its findings.
5. `audit.py` + `cleancss.py`, name grep (claude|anthropic empty), wire buttons, measure heights, publish, update `screens.md` and this file, commit as mayank1096 (no trailers), push.

## Reuse from earlier links
- Shell, top bar, gold Creio pill, bell, account menu, outcome page, focus mode, tooltip, Nova card + thinking state: same as Links 1–5.
- Creio is always gold; Credits are the cobalt C coin; DLP and MFORGE need their own (non-gold) treatment, decide in batch 12 / 20.
- Status colours, hairline separators, no box-in-box, round icons, one primary per screen.

## Progress
- 2026-12-18: brief saved, client board lists saved, scope counted. Link 5 handoff delivered first.
- Next: **batch 1** (create the L1 canvas).
