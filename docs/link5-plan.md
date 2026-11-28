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
- **Batch 1, next:** S0 dialog / state patterns, remaining D states (D-02…D-04, D-08a, D-09, D-10a/b), UPD, NOVA notices. Then the quality pass (`docs/batch-quality-prompt.md`).
- Sidebar links other than Dashboard are `#` until their batches exist.
