# Link 5 · Validator · plan

Client canvas (content source only): https://claude.ai/artifact/GCQygNXwQjwZmNF4einh1h
Client grouping: 154 screens to design · 272 states & variants (106 are repeats) · 32 reuse from Creator Studio = 458 boards.
Price agreed separately (see chat); scope = everything in the client canvas.

## Canvases (512-file limit per canvas)
Every screen is desktop + mobile, so ~2 files per board. Two new canvases:
- **Link 5A · Becoming a validator** (batches 1–6): ~234 client boards → ~480 files.
- **Link 5B · Validator work** (batches 7–12): ~222 client boards → ~460 files.

## Batches
| # | Batch | Client boards | Canvas |
|---|---|---|---|
| 1 | Shell & dashboard: layout, bell, Copilot, account menu, dialog/state patterns (S0); validator dashboard states D-01…D-10b; updates (UPD); Nova notices (NOVA) | ~28 | 5A |
| 2 | Onboarding & qualification status: OB-01…OB-13 (sign-up, roles, Copilot, review, you're in); QU-01…QU-07 | ~24 | 5A |
| 3 | Readiness: R-01…R-13 (ID check, evidence, expiry, area mapping, declarations, conflict of interest) | ~28 | 5A |
| 4 | Orientation: VO-00…VO-05, modules M1–M6 (overview, video, transcript, remember, knowledge check, questions, passed, retry) | ~85 (70 repeats) | 5A |
| 5 | Role training & walkthrough: RT pathways, EV / SMV / AV tracks, WT-01…07, VC-13/14 | ~51 (24 repeats) | 5A |
| 6 | Readiness assessment: RA intro, question types Q1–Q9, timer / offline states, submit, results, history | ~25 | 5A |
| 7 | Validation workspace: WS-01…WS-31 (video, reading, assessment, capture, Nova, team, creator, summary, report, re-review, evidence vault, case chat) | ~32 | 5B |
| 8 | Practice case & assignments: PC-01…PC-18; ASG-001…ASG-005 (invites, roles, decline, conflict, accepted, team) | ~37 | 5B |
| 9 | Work management: My validations (MV), discussions (DSC), calendar & availability (CAL) | ~33 | 5B |
| 10 | Performance: PER-001…PER-006 (overview, breakdown, disputes, corrections, inbox, history, development, requests) | ~51 | 5B |
| 11 | Growth: promotion (PRO), qualifications (QUAL) | ~29 | 5B |
| 12 | Account: profile (VP), settings (SET), allowance (YA), help / earnings / terms (reuse) | ~40 | 5B |

Repeats are built as one source with a prop (module, role, question), so they cost little but every board still ships.
After batch 12: audit, then handoff (same set as Landing / Link 4).

## Progress
Canvas 5A: https://claude.ai/artifact/32JUkwQKfQunJHbtreJVvo (local `design/canvas5a/project/`).
Build: `design/generator/link5/` (`v5kit.py` shell, `vb1.py` + `vb1.css` batch 1, `canvas5a.py` lays out canvas.json from `vb*_boards.json` + `vb*_h.json`). After running a generator, run `design/tools/cleancss.py design/canvas5a/project`.

- **Batch 1, part 1 (done 2026-11-28):** 10 screens × desktop + mobile = 20 boards, one source `Validator.dc.html` (`state` = layout | new | approved | active | nowork | returning; `ov` = bell | me | cop | ask, also toggled live in Play).
  S0-Layout, S0-Bell, S0-Account, S0-Copilot, S0-AskCopilot, D-01 just joined, D-05 approved, D-06 active work, D-07 no work, D-08b back after time away.
- **Batch 1 done (2026-12-01):** + S0 patterns (page states, dialogs), D-02/03/03b/03c/04/08/09/10/10b, UPD-001 (`Revalidation.dc.html`), UPD-002 (`Invite.dc.html`, focus mode), NOVA-015/016/017 (`Lesson.dc.html`, focus mode + Ask Nova panel). 26 screens, 52 boards. Quality pass + independent review done (25 findings fixed: one canonical 5-step path Apply · Review · Training · Assessment · Live, state-aware sidebar (applicant items locked, badges hidden), one Nova band with the gradient, one primary per screen, tips use cobalt dots not green checks, outcome order emblem → pill → H1, focus mode for lessons and invitations, mobile dialogs as bottom sheets).
- Build: `vb1.py` (Validator.dc.html) · `vb1c.py` + `vb1c.css` (Revalidation, Invite, Lesson) · `vb2.py` + `vb2.css` (Join.dc.html, batch 2 sign-up, in progress). `v5kit.py` holds the shell, overlays, `focus()` and `head()`.
- **Batch 2, cycle 1 done (2026-12-01):** OB-01 start, OB-07 expertise, OB-08 roles + OB-08b role details (SMV/EV/AV), OB-09 areas, OB-10 Copilot · `Join.dc.html` (prop `step`, `role`). Same language as the Link 1 onboarding plus a "validator pass" card that fills in (desktop ≥1400 only). Review fixes: Log in only on the entry step, Terms line, whole-segment track, role details sheet with sticky footer and "Selected" state, locked "later" reviews as tags, Copilot step single column with the Nova-card preview.
- **Batch 2 done (2026-12-01):** + OB-02/03 email states, OB-04/05 code, OB-06 about you, OB-11 review (+ 11b terms viewer: Terms, Code of Conduct, Privacy Policy), OB-12 setting up, OB-13 you're in · QU-01…QU-07 My Qualifications (`Qualifications.dc.html`, prop `q`: six-requirement track, status hero, summary grid; several-roles view). 25 + 7 screens, 64 boards. Independent reviews after each cycle; all findings fixed.
- **Batch 3 done (2026-12-01):** Readiness hub (R-01/12/13, `Readiness.dc.html`), identity check (R-02…07, `Identity.dc.html`, focus mode, consent like Link 1 KYC), credentials & evidence (R-08/08a/10/10b/10c, `Evidence.dc.html`), add a certificate (R-09…09j, `Certificate.dc.html`, focus mode with a live certificate preview), agreements + conflict of interest (R-11/11b/11c/11d, `Agreements.dc.html`; COI in focus mode). 37 screens, 74 boards. Two independent reviews (24 findings) fixed. Creio shows 200 (starter gift) on applicant boards via `v-app`.
- **Batch 4 done (2026-12-01):** orientation (VO-*), `vb4.py` → `Orientation.dc.html` (hub, welcome, locked, paused) + `Module.dc.html` (all 6 modules: overview with a module-specific section, video, transcript, what to remember, check intro, 30 questions from `vo_q.json`, passed / retry). 83 boards (all client VO boards). Independent review (12 findings) fixed: one rail (tabs on mobile only), progress segments in the focus bar, Ask Nova pill, calmer “not quite” state, cobalt progress pills, tooltips for side notes.
- **Batch 5 done (2026-12-01):** role training (RT-*: pathways, 3 roles × intro + 4 lessons + 5-question check + passed/retry, complete / partial), workspace walkthrough (WT-01…07) and Validation Centre (VC-14, VC-13, VC-13b) · `vb5.py` → `Training.dc.html` (prop `s`), `Pathway.dc.html` (`p`), `Walkthrough.dc.html` (`w`), `Centre.dc.html` (`c`). 51 screens, 102 boards. Independent review (12 findings) fixed: one focus shell for orientation → training → walkthrough (segments in the bar, Ask Nova hidden during checks), one name for the next stage (workspace assessment = walkthrough → practice test → Role Assessment), no internal codes, retry lists the missed questions with lesson links, amber/green glows on outcomes, renewal first in the Validation Centre. Open: “Start practice test” is `#` (no client boards for the practice test).
- **Batch 6 done (2026-12-01):** Role Assessment (RA-*) · `vb6.py` + `vb6.css` → `Assessment.dc.html` (prop `a`: intro, readiness failed, begin dialog, resume, attempts used, submitted, submitted at time-up, passed, not passed, history) + `Exam.dc.html` (prop `x`: exam mode with timer, saved state and navigator; the nine formats Q1–Q9, offline, 10 minutes left, leave blocked, time up, review, submit, submit failed). 26 screens (+ RA-12b time-up submission), 52 boards. Independent review (27 findings) fixed: one consistent attempt story (attempt 1 = 72%, attempt 2 = 86% pass), different topic bands for pass and fail with hand-mapped lesson links, mobile navigator shows the current question + Review link, short SMV bar title, Nova-off note, grey emblem for awaiting result, amber offline banner, readiness first on mobile intro. Question 29 (10-minutes and time-up states) is written by us. Open: “Go to first unanswered” and Q10–Q30 are `#` (no client boards). Canvas 5A is full (496 files): batches 7–12 go to Link 5B.
- **Batch 7 done (2026-12-01):** Canvas 5B: https://claude.ai/artifact/Y53DuJtrUQ4wDtijayCURd (local `design/canvas5b/project/`, layout `canvas5b.py`; `v5kit` writes there when `V5_CANVAS=5b` and remaps blob ids with `L5A_TO_L5B`). Validation workspace (WS-*) · `vb7.py` + `vb7.css` → `Workspace.dc.html` (prop `w`, `mp` = mobile pane: three panes — review items, the lesson, My Review / Nova / Discuss; mobile shows one pane with a bottom tab bar) + `Case.dc.html` (prop `c`: summary, blocked, submitted, report waiting, report, Case Lead + release, re-review summary, final, evidence vault). 32 screens, 64 boards. Independent review (22 findings) fixed: one primary per screen (Mark as reviewed is a ghost), compact 0–4 scale so evidence, finding and critical fit, one timeline for scores and evidence, v1.1 frame on re-review, Changed/Unchanged tags, report labels Subject / Learning / Assessment + correction deadline, mobile items strip, sticky capture footer. Role Assessment dates moved to November (qualify before casework). Open: My Validations links are `#` until batch 9.
- **Loop (designer away, 2026-12-01):** 5 distinct screens per cycle → quality pass → independent reviewer → fix → publish → commit; 5-minute break after each batch.
- Sidebar links other than Dashboard are `#` until their batches exist.
