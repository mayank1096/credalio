# Credalio screen checklist

Source: client reference canvas, snapshot 2026-10-02 (`reference/project/canvas.json`).
Each screen = Desktop (1440) + Mobile (390) frame in Figma. Tick `D` / `M` when built.
**Active: 182 screens → 364 frames.**


## 00. Log in + password reset (client DxY95gKeGK4wSLyrTGp5Tg, 10)

- [x] D [x] M  `LOG-001` Log in
- [x] D [x] M  `LOG-001a` Check your details
- [x] D [x] M  `LOG-001b` Wrong email or password
- [x] D [x] M  `LOG-001c` Email not confirmed
- [x] D [x] M  `LOG-001d` Too many attempts
- [x] D [x] M  `LOG-002` Forgot your password
- [x] D [x] M  `LOG-002b` Reset link sent
- [x] D [x] M  `LOG-003` Choose a new password
- [x] D [x] M  `LOG-003b` Password updated
- [x] D [x] M  `LOG-003c` Reset link expired
- [x] D [x] M  `LOG-004` Enter your code (two-step on; 004r recovery code, 004e code didn’t work)

## 01. Creator onboarding: sign up → creator type → account → check inbox → email verified → password → about you → expertise → Copilot → ready (12)

- [x] D [x] M  `CR-ONB-001` CR-ONB-001 · Choose participation: Create
- [x] D [x] M  `CR-ONB-002` CR-ONB-002 · Creator type
- [x] D [x] M  `CR-ONB-002S` CR-ONB-002S · Organization waitlist (shared source; 001L learner, 001V validator)
- [x] D [x] M  `CR-ONB-001L` CR-ONB-001L · Learner waitlist
- [x] D [x] M  `CR-ONB-001V` CR-ONB-001V · Validator waitlist
- [x] D [x] M  `CR-ONB-003` CR-ONB-003 · Create account: email first, Google & Apple below, no password
- [x] D [x] M  `CR-ONB-003b` CR-ONB-003 · Check your inbox (verification link)
- [x] D [x] M  `CR-ONB-003v` CR-ONB-003V · Email verified → create password
- [x] D [x] M  `CR-ONB-003c` CR-ONB-003 · Link clicked → verified email captured, create password
- [x] D [x] M  `CR-ONB-004` CR-ONB-004 · About you
- [x] D [x] M  `CR-ONB-005` CR-ONB-005 · Creator profile & expertise
- [x] D [x] M  `CR-ONB-006` CR-ONB-006 · Meet & name your Creator Copilot (knows your expertise)
- [x] D [x] M  `CR-ONB-007` CR-ONB-007 · Copilot working style
- [x] D [x] M  `CR-ONB-008` CR-ONB-008 · Creator setup complete → Dashboard (no auto course)

## 02. Start creating: first dashboard → Nova chat or build it yourself (4)

- [x] D [x] M  `CR-DASH-NEW` What will you create first? (idea → skills → format with Nova)
- [x] D [x] M  `CR-CREATE-002A` CR-CREATE-002A · Start with Copilot: the outcome question lives here
- [x] D [x] M  `CR-CREATE-002Ab` CR-CREATE-002A · Copilot proposal: review & accept before the Studio
- [x] D [x] M  `CR-CREATE-002B` CR-CREATE-002B · Build from scratch → existing setup flow
- [x] D [ ] M  `CR-CREATE-002Bc` Build from scratch · Professional certification
- [x] D [ ] M  `CR-CREATE-002Bp` Build from scratch · Career path
- [x] D [ ] M  `CR-CREATE-002Bl` Build from scratch · Learning program

## 03. Readiness, Creator Centre & Orientation (10)

- [x] D [x] M  `CR-RDY-001` CR-RDY-001 · Readiness Centre (in review, action required, in progress)
- [x] D [x] M  `CR-RDY-001s` CR-RDY-001 · Readiness Centre: new creator
- [x] D [x] M  `CR-CTR-001` Creator Centre (orientation is one part)
- [x] D [x] M  `CR-ORI-001` CR-ORI-001 · Creator Orientation home
- [x] D [x] M  `CR-ORI-002` CR-ORI-002 · Orientation module
- [x] D [x] M  `CR-ORI-003` CR-ORI-003 · Orientation lesson
- [x] D [x] M  `CR-ORI-004` CR-ORI-004 · Quick knowledge check (immediate feedback)
- [x] D [x] M  `CR-ORI-005` CR-ORI-005 · Scenario exercise: AI-generated lesson
- [x] D [x] M  `CR-ORI-006` CR-ORI-006 · Module complete
- [x] D [x] M  `CR-ORI-007` CR-ORI-007 · Orientation complete → Readiness updated

## 04. Readiness task 1 · KYC: verify identity with Sumsub → next task (9)

- [x] D [x] M  `CR-KYC-001` KYC-001 · Verify identity: before you start (Sumsub)
- [x] D [x] M  `CR-KYC-002` KYC-002 · Sumsub WebSDK: choose document
- [x] D [x] M  `CR-KYC-002b` KYC-002 · Sumsub WebSDK: upload photos
- [x] D [x] M  `CR-KYC-002c` KYC-002 · Sumsub WebSDK: liveness check
- [x] D [x] M  `CR-KYC-002d` KYC-002 · Sumsub WebSDK: review & submit
- [x] D [x] M  `CR-KYC-003` KYC-003 · In review → next task
- [x] D [x] M  `CR-KYC-004` KYC-004 · Verified → next task
- [x] D [x] M  `CR-KYC-005` KYC-005 · Action required: retake photos
- [x] D [x] M  `CR-KYC-006` KYC-006 · Not verified: contact support

## 05. Readiness task 2 · Credentials & expertise: upload or verify online (AWS, Microsoft, Credly…) → next task (10)

- [x] D [x] M  `CR-CRED-001` CRED-001 · Your credentials & expertise
- [x] D [x] M  `CR-CRED-002` CRED-002 · Add a credential: choose type
- [x] D [x] M  `CR-CRED-002a` CRED-002 · Degree or diploma (upload)
- [x] D [x] M  `CR-CRED-002b` CRED-002 · AWS certification by credential ID (checked online)
- [x] D [x] M  `CR-CRED-002c` CRED-002 · Certification by badge link (Credly)
- [x] D [x] M  `CR-CRED-002d` CRED-002 · Licence or membership
- [x] D [x] M  `CR-CRED-002e` CRED-002 · Work experience
- [x] D [x] M  `CR-CRED-002f` CRED-002 · Other evidence (portfolio, publications)
- [x] D [x] M  `CR-CRED-003` CRED-003 · Verified online instantly → next task
- [x] D [x] M  `CR-CRED-003b` CRED-003 · Submitted for manual review → next task

## 06. Readiness task 4 · Creator Policies: read and accept → next task (2)

- [x] D [x] M  `CR-POL-001` POL-001 · Creator Policies: read and accept each
- [x] D [x] M  `CR-POL-002` POL-002 · All policies accepted → next task

## 07. Dashboard states (priority order) (5)

- [x] D [x] M  `CR-DASH-S01` STATE-01 · New creator: create, readiness, Copilot (= CR-DASH-NEW)
- [x] D [x] M  `CR-DASH-S02` STATE-02 · Draft started: Continue dominates (no start choice again)
- [x] D [x] M  `CR-DASH-S03` STATE-03 · Collaboration invitation in Needs Your Attention
- [x] D [x] M  `CR-DASH-S04` STATE-04 · Assigned contributor: My Assigned Work prominent
- [x] D [x] M  `CR-DASH-S05` STATE-05 · Readiness required: exact blocking requirement

## 08. Dashboard states, notifications & navigation (10)

- [x] D [x] M  `CR-DASH-S06` STATE-06 · In validation: case status
- [x] D [x] M  `CR-DASH-S07` STATE-07 · Validation action required rises to top
- [x] D [x] M  `CR-DASH-S08` STATE-08 · Published: learners, discussions, earnings appear
- [x] D [x] M  `CR-DASH-S09` STATE-09 · Established creator
- [x] D [x] M  `CR-NOT-001` CR-NOT-001 · Notification Centre (categories, deep links)
- [x] D [x] M  `CR-NOT-bell` Notification bell dropdown
- [x] D [x] M  `CR-HOME-EXP` CREATE · My creations
- [x] D [x] M  `CR-HOME-NEW` CREATE · Create New
- [x] D [x] M  `CR-HOME-SET` Settings · AI preferences (Copilot name & style)
- [x] D [x] M  `CR-HOME-SOON` Not-yet-built destination (example: Validation Centre)

## 09. Collaboration, assigned work & contributor declarations (9)

- [x] D [x] M  `CR-COL-001` CR-COL-001 · Invitation notification
- [x] D [x] M  `CR-COL-002` CR-COL-002 · Review invitation (Accept / Decline / Ask)
- [x] D [x] M  `CR-COL-003` CR-COL-003 · Collaboration consent (not the validation declaration)
- [x] D [x] M  `CR-COL-004` CR-COL-004 · Invitation accepted
- [x] D [x] M  `CR-ASG-001` WORK · Assigned to Me (across experiences)
- [x] D [x] M  `CR-DEC-001` CR-DEC-001 · Contributor declaration request (Mary)
- [x] D [x] M  `CR-DEC-002` CR-DEC-002 · Contributor declaration (Mary signs her own)
- [x] D [x] M  `CR-DEC-003` CR-DEC-003 · Declaration status: blocked while pending
- [x] D [x] M  `CR-DEC-004` CR-DEC-004 · Lead Creator submission declaration

## 10. Validation: Validation Centre lists cases; each workspace opens inside the Studio (6)

- [x] D [x] M  `CR-VAL-MC-001` CR-VAL-MC-001 · Validation Centre: list of cases (each opens in its Studio)
- [x] D [x] M  `CR-VAL-WS-lead` Validation Workspace inside Course Studio · Lead Creator sees every request
- [x] D [x] M  `CR-VAL-WS-mary` Validation Workspace inside Course Studio · Mary sees only hers
- [x] D [x] M  `CR-VAL-MC-002` CR-VAL-MC-002 · Routed request assigned to Mary (in the Studio)
- [x] D [x] M  `CR-VAL-MC-003` CR-VAL-MC-003 · Mary responds with evidence (in the Studio)
- [x] D [x] M  `CR-VAL-MC-002L` Lead Creator views Mary’s request (read-only, in the Studio)

## 11. Credit Wallet (8)

- [x] D [x] M  `CR-WAL-001` CR-WAL-001 · Credit Wallet
- [x] D [x] M  `CR-WAL-002` CR-WAL-002 · Fund Wallet: choose Credits
- [x] D [x] M  `CR-WAL-003` CR-WAL-003 · Payment method (supported rails)
- [x] D [x] M  `CR-WAL-004` CR-WAL-004 · Payment summary
- [x] D [x] M  `CR-WAL-005` CR-WAL-005 · Processing (no duplicate payment)
- [x] D [x] M  `CR-WAL-005f` CR-WAL-005 · Payment failed, not charged
- [x] D [x] M  `CR-WAL-006` CR-WAL-006 · Wallet funded
- [x] D [x] M  `CR-WAL-007` CR-WAL-007 · Transaction history (filters)
- [x] D [x] M  `CR-WAL-008` Bank transfer details (008w waiting, 008e expired, 008m different amount, 006b Credits added)
- [x] D [x] M  `CR-WAL-009` Local payment · USSD (009m mobile money, 009w confirming, 006l Credits added)

## 12. Payments & revalidation (9)

- [x] D [x] M  `CR-PAY-001` CR-PAY-001 · Validation quote (reusable)
- [x] D [x] M  `CR-PAY-002` CR-PAY-002 · Balance check: Additional Credits Required
- [x] D [x] M  `CR-PAY-002b` CR-PAY-002 · Balance check: enough Credits
- [x] D [x] M  `CR-PAY-002f` Fund Wallet from the payment (shortfall covered)
- [x] D [x] M  `CR-PAY-002r` Wallet funded → Return to Validation Payment
- [x] D [x] M  `CR-PAY-003` CR-PAY-003 · Payment confirmation (returned automatically)
- [x] D [x] M  `CR-PAY-003s` CR-PAY-003 · Payment successful → Validation case created
- [x] D [x] M  `CR-REVAL-001` Revalidation: content update → assessment (Standard)
- [x] D [x] M  `CR-REVAL-002` Revalidation quote: same wallet & payment

## 13. Earnings & payouts: PayPal, Payoneer, Tipalti or Direct Deposit · paid automatically each month once the balance reaches $25 (23)

- [x] D [x] M  `CR-EARN-001` CR-EARN-001 · Earnings & next automatic payout
- [x] D [x] M  `CR-EARN-001b` CR-EARN-001 · Below the $25 minimum (carries over)
- [x] D [x] M  `CR-PAYO-001` CR-PAYO-001 · Payout method: choose PayPal, Payoneer, Tipalti or Direct Deposit
- [x] D [x] M  `CR-PAYO-001a` CR-PAYO-001 · PayPal: connect
- [x] D [x] M  `CR-PAYO-001b` CR-PAYO-001 · PayPal: log in & approve (handoff)
- [x] D [x] M  `CR-PAYO-001c` CR-PAYO-001 · Payoneer: bank or prepaid Mastercard (handoff)
- [x] D [x] M  `CR-PAYO-001d` CR-PAYO-001 · Tipalti: secure bank & tax form (handoff)
- [x] D [x] M  `CR-PAYO-001e` CR-PAYO-001 · Direct Deposit (ACH): U.S. bank details
- [x] D [x] M  `CR-PAYO-001g` CR-PAYO-001 · PayPal connected & verified
- [x] D [x] M  `CR-PAYO-001p` CR-PAYO-001 · Payoneer linked: verification pending
- [x] D [x] M  `CR-PAYO-005` CR-PAYO-005 · Monthly payout status: Scheduled → Processing → Paid
- [x] D [x] M  `CR-PAYO-005a` CR-PAYO-005 · Payout status: action required
- [x] D [x] M  `CR-PAYO-006` CR-PAYO-006 · Payout history
- [x] D [x] M  `CR-EARN-001n` CR-EARN-001 · Earnings with no payout method yet
- [x] D [x] M  `CR-PAYO-001h` CR-PAYO-001 · Payoneer: connect
- [x] D [x] M  `CR-PAYO-001i` CR-PAYO-001 · Tipalti: open setup
- [x] D [x] M  `CR-PAYO-001j` CR-PAYO-001 · Direct Deposit: routing number invalid (error)
- [x] D [x] M  `CR-PAYO-001k` CR-PAYO-001 · Direct Deposit submitted: test deposit pending
- [x] D [x] M  `CR-PAYO-001m` CR-PAYO-001 · Tipalti submitted: verification pending
- [x] D [x] M  `CR-PAYO-001n` CR-PAYO-001 · Payout method: action required
- [x] D [x] M  `CR-PAYO-005f` CR-PAYO-005 · Monthly payout: failed
- [x] D [x] M  `CR-PAYO-005p` CR-PAYO-005 · Monthly payout: paid
- [x] D [x] M  `CR-PAYO-005r` CR-PAYO-005 · Monthly payout: returned by bank

## 14. Course Overview & Discussions (6)

- [x] D [x] M  `CR-COURSE-OV-001` CR-COURSE-OV-001 · Course Overview (canonical creator summary)
- [x] D [x] M  `CR-DISC-001` CR-DISC-001 · Discussions
- [x] D [x] M  `CR-DISC-001u` CR-DISC-001 · Discussions: Unanswered
- [x] D [x] M  `CR-DISC-002` CR-DISC-002 · Discussion thread (Creator badge, answer)
- [x] D [x] M  `CR-DISC-002b` CR-DISC-002 · Unanswered question → reply
- [x] D [x] M  `CR-DISC-003` CR-DISC-003 · Discussion notification → deep link

## 15. Calendar, availability & presence (8)

- [x] D [x] M  `CR-CAL-001` CR-CAL-001 · Calendar: month
- [x] D [x] M  `CR-CAL-001w` CR-CAL-001 · Calendar: week (unavailable hours shaded)
- [x] D [x] M  `CR-CAL-002` CR-CAL-002 · Event detail (role-based actions)
- [x] D [x] M  `CR-CAL-001d` CR-CAL-001 · Calendar: day
- [x] D [x] M  `CR-CAL-001a` CR-CAL-001 · Calendar: agenda
- [x] D [x] M  `CR-CAL-003` CR-CAL-003 · Weekly availability (multiple windows)
- [x] D [x] M  `CR-CAL-004` CR-CAL-004 · Availability exceptions
- [x] D [x] M  `CR-CAL-005` CR-CAL-005 · Presence & visibility

## 16. Learner Support, Learners & Analytics (10)

- [x] D [x] M  `CR-SUP-001` WORK · Learner Support inbox
- [x] D [x] M  `CR-SUP-002` Learner Support conversation (escalated from AI Coach)
- [x] D [x] M  `CR-LRN-001` LRN-001 · Learners
- [x] D [x] M  `CR-LRN-002` LRN-002 · Learner detail (need-to-know)
- [x] D [x] M  `CR-ANA-001` ANA-001 · Analytics overview
- [x] D [x] M  `CR-ANA-004` ANA-004 · Export report (CSV)
- [x] D [x] M  `CR-ANA-002` ANA-002 · Experience analytics: Course
- [x] D [x] M  `CR-ANA-002c` ANA-002 · Experience analytics: Certification
- [x] D [x] M  `CR-ANA-002p` ANA-002 · Experience analytics: Learning Program
- [x] D [x] M  `CR-ANA-003` ANA-003 · Compare courses
- [x] D [x] M  `CR-ANA-002path` ANA-002 · Experience analytics: Career Path
- [x] D [x] M  `CR-ANA-003c` ANA-003 · Compare cohorts

## 17. Creator Profile · My Organizations (coming soon) (5)

- [x] D [x] M  `CR-PROF-001` PROF-001 · Creator Profile management
- [x] D [x] M  `CR-PROF-001c` PROF-001 · Credentials (verification status)
- [x] D [x] M  `CR-PROF-001e` PROF-001 · Expertise tab
- [x] D [x] M  `CR-PROF-001v` PROF-001 · Public profile preview
- [x] D [x] M  `CR-PROF-002` PROF-002 · Public Creator Profile
- [x] D [x] M  `CR-ORG-SOON` My Organizations: coming soon

## 18. Settings (8)

- [x] D [x] M  `CR-SET-001` SET-001/002 · Settings: Account
- [x] D [x] M  `CR-SET-002d` SET-002 · Delete account: obligations first
- [x] D [x] M  `CR-SET-003` SET-003 · Security
- [x] D [x] M  `CR-SET-004` SET-004 · Notification preferences (matrix)
- [x] D [x] M  `CR-SET-005` SET-005 · Privacy
- [x] D [x] M  `CR-SET-006` SET-006 · Language & Region
- [x] D [x] M  `CR-SET-007` SET-007 · AI Preferences (= CR-HOME-SET, copied into the Studio canvas)
- [x] D [x] M  `CR-SET-008` Sign-in methods
- [x] D [x] M  `CR-SET-003a` Security states: change password (003a), two-step set-up (003b–d), forgot password (003e–f)

## 19. Copilot panel (CP-001 to CP-003), Search and Help & Support (10)

- [x] D [x] M  `CR-AI-001` CP-001/002 · Copilot panel, context-aware (shows AI Token balance)
- [x] D [x] M  `CR-AI-001a` CP-001 · Level 3 Act: Apply Changes / consequential action guided
- [x] D [x] M  `CR-AI-003` Nova chat open on Security (history is now CR-AI-001h / 002h); CR-AI-001r/h, CR-AI-002/r/h Nova on Dashboard and Creator profile
- [x] D [x] M  `CR-AI-001x` CP-001 · Copilot panel expanded (client CP-EXP)
- [x] D [x] M  `CR-SEARCH-002` SEARCH-001/002 · Global search results for "SQL"
- [x] D [x] M  `CR-SEARCH-EMPTY` SEARCH · No results
- [x] D [x] M  `CR-HELP-001` HELP-001 · Help & Support home
- [x] D [x] M  `CR-HELP-002` HELP-002 · Help article
- [x] D [x] M  `CR-HELP-003` HELP-003 · Contact Support
- [x] D [x] M  `CR-HELP-003e` HELP-003 · Contact Support: missing fields (error)
- [x] D [x] M  `CR-HELP-004` HELP-004 · Support ticket created
- [x] D [x] M  `CR-HELP-005` HELP-005 · My support requests
- [x] D [x] M  `CR-HELP-006` HELP-006 · Support conversation (ticket is the record)
- [x] D [x] M  `CR-HELP-001t` Help topic page

## 20. AI Tokens · Nova, Your Creator Copilot: overview, balance, buy (packages or custom amount), confirm, success (6)

- [x] D [x] M  `AI-001` AI-001 · Nova: Your Creator Copilot · Overview (= CR-NOVA-001)
- [x] D [x] M  `AI-001n` AI-001 · New creator, starting Creio balance (= CR-NOVA-001n)
- [x] D [x] M  `AI-002` AI-002 / AI-009 · AI Tokens: balance & purchase history (detail)
- [x] D [x] M  `AI-003` AI-003 · Buy AI Tokens (packages)
- [x] D [x] M  `AI-003c` AI-003 · Custom amount (enter AI Tokens, Credits update live)
- [x] D [x] M  `AI-003e` AI-003 · Custom amount below minimum (error) (= CR-CREIO-003e)
- [x] D [x] M  `AI-004` AI-004 · Confirm AI Token purchase
- [x] D [x] M  `AI-005` AI-005 · Purchase successful

## 21. AI Tokens · Not enough Credits → existing Fund Wallet flow → back to purchase (4)

- [x] D [x] M  `AI-006` AI-006 · Insufficient Credits → Fund Credit Wallet
- [x] D [x] M  `AI-006b` AI-006 · Fund Wallet in AI context (existing flow)
- [x] D [x] M  `AI-006c` AI-006 · Funded → Return to AI Token Purchase
- [x] D [x] M  `AI-006d` AI-006 · Back at purchase: “Wallet funded. You’re back where you left off.”

## 22. AI Tokens · Usage, preferences, low and depleted states, top-bar chip, estimates (8)

- [x] D [x] M  `AI-007` AI-007 / AI-008 · AI Usage with filters & usage detail
- [x] D [x] M  `AI-012` AI-012 · Copilot Preferences (= CR-AI-012, imports CR-HOME-SET; now in the Studio canvas)
- [x] D [x] M  `AI-TOP` Top-bar AI Token chip & popover: Nova ✦ 72.4K
- [x] D [x] M  `AI-010` AI-010 · Low AI Token balance (Copilot page)
- [x] D [x] M  `AI-010b` AI-010 · Low balance in the top bar: Nova ✦ 8.2K · Low
- [x] D [x] M  `AI-010c` AI-010 · Critical Creio balance (= CR-CREIO-010c)
- [x] D [x] M  `AI-011` AI-011 · AI Tokens depleted (manual creation still works)
- [x] D [x] M  `AI-011b` AI-011 · Copilot: not enough AI Tokens for this action
- [x] D [x] M  `AI-EST` Large AI action: estimate before running (= CR-CREIO-EST)

## 23. Account menu (avatar): status, profile, switch role between the roles you have, settings, sign out (3)

- [x] D [x] M  `PM-001` PM-001 · Account menu: status, profile, switch role, settings
- [x] D [x] M  `PM-002` PM-002 · Account menu for a creator with one role (no switcher)
- [x] D [x] M  `PM-003` PM-003 · Switching role (Validator workspace opens)

## 24. Message pop-ups: open the exact message · quick reply for Learner Support and Team Chat only (6)

- [x] D [x] M  `MSG-001` MSG-001 · Message pop-ups: learner, team, validator (each opens the exact message)
- [x] D [x] M  `MSG-002` MSG-002 · Quick reply to a learner from the pop-up
- [x] D [x] M  `MSG-003` MSG-003 · Quick reply sent (added to the conversation)
- [x] D [x] M  `MSG-004` MSG-004 · More than 3: collapsed into “+3 more · View all”
- [x] D [x] M  `MSG-005` MSG-005 · Preview hidden (screen-sharing setting)
- [x] D [x] M  `MSG-006` MSG-006 · Settings › Notifications: message pop-up preferences


## Ignored (not designed)

- Architecture reference (1)
- Retired: manual payout requests (replaced by automatic monthly payouts) (3)
- Retired: earlier verification screens (replaced by the readiness tasks above) (11)
- Shared components (each board shows its default screen; the boards above use them) (3)
- Retired: old onboarding component (replaced by the Creator onboarding row at the top) (1)
- Moved to the Organizations canvas (safe to delete these cards) (11)

## Link 2 · Orientation lessons (D3YR4Ee6ZP53iSMf3v6LQT, 52 screens)

- [x] D [x] M  `ORI-M1-00` M1 · Welcome to Credalio: module overview
- [x] D [x] M  `ORI-M1-L1` M1 · Lesson 1: What Credalio is for
- [x] D [x] M  `ORI-M1-L2` M1 · Lesson 2: How creating on Credalio works
- [x] D [x] M  `ORI-M1-K1` M1 · Knowledge check: unanswered
- [x] D [x] M  `ORI-M1-K2` M1 · Knowledge check: correct answers
- [x] D [x] M  `ORI-M1-K3` M1 · Knowledge check: incorrect answer (try again)
- [x] D [x] M  `ORI-M1-DONE` M1 · Module complete
- [x] D [x] M  `ORI-M2-00` M2 · Creating Trusted Learning: module overview
- [x] D [x] M  `ORI-M2-L1` M2 · Lesson 1: What makes learning trustworthy
- [x] D [x] M  `ORI-M2-L2` M2 · Lesson 2: Evidence of learning
- [x] D [x] M  `ORI-M2-K1` M2 · Knowledge check: unanswered
- [x] D [x] M  `ORI-M2-K2` M2 · Knowledge check: correct answers
- [x] D [x] M  `ORI-M2-K3` M2 · Knowledge check: incorrect answer (try again)
- [x] D [x] M  `ORI-M2-DONE` M2 · Module complete
- [x] D [x] M  `ORI-M3-00` M3 · Outcomes, Skills & Evidence: module overview
- [x] D [x] M  `ORI-M3-L2` M3 · Lesson 2: Skills and proficiency
- [x] D [x] M  `ORI-M3-L3` M3 · Lesson 3: Linking evidence
- [x] D [x] M  `ORI-M3-K1` M3 · Knowledge check: unanswered
- [x] D [x] M  `ORI-M3-K2` M3 · Knowledge check: correct answers
- [x] D [x] M  `ORI-M3-K3` M3 · Knowledge check: incorrect answer (try again)
- [x] D [x] M  `ORI-M4-L1` M4 · Lesson 1: What validators look at
- [x] D [x] M  `ORI-M3-DONE` M3 · Module complete (extra, no Link 1 slot; placed after CR-ORI-006)
- [x] D [x] M  `ORI-M4-L2` M4 · Lesson 2: The validation case
- [x] D [x] M  `ORI-M4-L3` M4 · Lesson 3: Tiers and revalidation
- [x] D [x] M  `ORI-M4-K1` M4 · Knowledge check: unanswered
- [x] D [x] M  `ORI-M4-K2` M4 · Knowledge check: correct answers
- [x] D [x] M  `ORI-M4-K3` M4 · Knowledge check: incorrect answer (try again)
- [x] D [x] M  `ORI-M4-DONE` M4 · Module complete
- [x] D [x] M  `ORI-M5-00` M5 · AI & Responsible Creation: module overview
- [x] D [x] M  `ORI-M5-L1` M5 · Lesson 1: Using your Copilot well
- [x] D [x] M  `ORI-M5-L2` M5 · Lesson 2: Review, disclose, own
- [x] D [x] M  `ORI-M5-K1` M5 · Knowledge check: unanswered
- [x] D [x] M  `ORI-M5-K3` M5 · Knowledge check: incorrect answer (try again)
- [x] D [x] M  `ORI-M5-S1` M5 · Scenario exercise: unanswered
- [x] D [x] M  `ORI-M5-S3` M5 · Scenario exercise: incorrect response
- [x] D [x] M  `ORI-M5-DONE` M5 · Module complete
- [x] D [x] M  `ORI-M6-00` M6 · Creator Economy: module overview
- [x] D [x] M  `ORI-M6-L1` M6 · Lesson 1: DLP and Credits
- [x] D [x] M  `ORI-M6-L2` M6 · Lesson 2: Credit Wallet vs Earnings
- [x] D [x] M  `ORI-M6-K1` M6 · Knowledge check: unanswered
- [x] D [x] M  `ORI-M6-K2` M6 · Knowledge check: correct answers
- [x] D [x] M  `ORI-M6-K3` M6 · Knowledge check: incorrect answer (try again)
- [x] D [x] M  `ORI-M6-DONE` M6 · Module complete
- [x] D [x] M  `ORI-M7-00` M7 · Creator Responsibilities: module overview
- [x] D [x] M  `ORI-M7-L1` M7 · Lesson 1: Your obligations to learners
- [x] D [x] M  `ORI-M7-L2` M7 · Lesson 2: Declarations and changes
- [x] D [x] M  `ORI-M7-K1` M7 · Knowledge check: unanswered
- [x] D [x] M  `ORI-M7-K2` M7 · Knowledge check: correct answers
- [x] D [x] M  `ORI-M7-K3` M7 · Knowledge check: incorrect answer (try again)
- [x] D [x] M  `ORI-M7-S1` M7 · Scenario exercise: unanswered
- [x] D [x] M  `ORI-M7-S2` M7 · Scenario exercise: correct response
- [x] D [x] M  `ORI-M7-S3` M7 · Scenario exercise: incorrect response
- [x] D [x] M  `ORI-M7-DONE` M7 · Module complete

## Link 1 · states & errors (D3YR4Ee6ZP53iSMf3v6LQT)

- [x] D [x] M  `ONB-003e` Account: invalid email (CR-ONB-003 variant invalid)
- [x] D [x] M  `ONB-003d` Change your email → new verification link (CR-ONB-003 variant change)
- [x] D [x] M  `ONB-003ce` Create password: too weak (CR-ONB-003c variant weak)
- [x] D [x] M  `ONB-004e` About you: missing display name (CR-ONB-004 variant err)
- [x] D [x] M  `ONB-005e` Expertise: missing required fields (CR-ONB-005 variant err)
- [x] D [x] M  `ONB-007p` Copilot style: Proactive selected (CR-ONB-007 variant proactive)
- [x] D [x] M  `RDY-001d` Readiness: all tasks complete (CR-RDY-001 variant done)
- [x] D [x] M  `ORI-001n` Orientation home: not started (CR-ORI-001 variant start)
- [x] D [x] M  `ORI-001c` Orientation home: all modules complete (CR-ORI-001 variant done)

<!-- link5 -->
## Link 5 · Validator (472 screens, desktop + mobile)

### Link 5A (32JUkwQKfQunJHbtreJVvo, 240 screens)

#### Validator shell, menus, Nova and shared patterns (7)

- [x] D [x] M  `S0-Layout` Shell · layout: sidebar, header, footer
- [x] D [x] M  `S0-Bell` Shell · notifications (bell)
- [x] D [x] M  `S0-Account` Shell · account menu
- [x] D [x] M  `S0-Copilot` Shell · Nova pill · Creio quick view
- [x] D [x] M  `S0-AskCopilot` Shell · Ask Nova panel
- [x] D [x] M  `S0-Patterns-States` Patterns · page states
- [x] D [x] M  `S0-Patterns-Dialogs` Patterns · dialogs, toasts and inputs

#### Dashboard while becoming a validator: applied → reviewed → training → assessed (8)

- [x] D [x] M  `D-01-NewJoined` Dashboard · just joined (readiness 2 of 4)
- [x] D [x] M  `D-03-UnderReview` Dashboard · application under review
- [x] D [x] M  `D-04-ActionNeeded` Dashboard · reviewer needs more information
- [x] D [x] M  `D-03c-NotApproved` Dashboard · application not approved
- [x] D [x] M  `D-03b-ApprovedNotice` Dashboard · application approved
- [x] D [x] M  `D-02-Qualifying` Dashboard · orientation in progress
- [x] D [x] M  `D-10-AwaitingResult` Dashboard · assessment submitted, awaiting result
- [x] D [x] M  `D-10b-ResultReady` Dashboard · passed, eligible for assignments

#### Dashboard as an active validator (6)

- [x] D [x] M  `D-05-Activated` Dashboard · newly approved: setup and offers
- [x] D [x] M  `D-06-ActiveWork` Dashboard · active work
- [x] D [x] M  `D-07-NoWork` Dashboard · no active work
- [x] D [x] M  `D-08b-Returning` Dashboard · back after time away
- [x] D [x] M  `D-08-Paused` Dashboard · offers paused
- [x] D [x] M  `D-09-Restricted` Dashboard · restricted

#### Course updates and learning with Nova (5)

- [x] D [x] M  `UPD-001-Updates` Appeals & Revalidation · course updates
- [x] D [x] M  `UPD-002-NewAssignment` Assignment invitation · course update case
- [x] D [x] M  `NOVA-015-Orientation` Orientation lesson · Ask Nova open
- [x] D [x] M  `NOVA-016-RoleTraining` Role training lesson · Ask Nova open
- [x] D [x] M  `NOVA-017-KCPaused` Knowledge check · Nova paused

#### Becoming a validator: sign-up (17)

- [x] D [x] M  `OB-01-Start` Become a validator · start
- [x] D [x] M  `OB-02-Email` Sign-up · email entered
- [x] D [x] M  `OB-03-EmailExists` Sign-up · email already registered
- [x] D [x] M  `OB-04-Code` Sign-up · check your email
- [x] D [x] M  `OB-05-CodeError` Sign-up · wrong or expired code
- [x] D [x] M  `OB-06-About` Sign-up · about you
- [x] D [x] M  `OB-07-Expertise` Sign-up · your expertise
- [x] D [x] M  `OB-08-Roles` Sign-up · choose roles
- [x] D [x] M  `OB-08b-RoleDetailsSMV` Sign-up · Subject Matter role details
- [x] D [x] M  `OB-08b-RoleDetailsEV` Sign-up · Educational role details
- [x] D [x] M  `OB-08b-RoleDetailsAV` Sign-up · Assessment role details
- [x] D [x] M  `OB-09-RoleAreas` Sign-up · areas for each role
- [x] D [x] M  `OB-10-Copilot` Sign-up · choose your Copilot
- [x] D [x] M  `OB-11-Review` Sign-up · review and agree
- [x] D [x] M  `OB-11b-TermsView` Sign-up · terms viewer
- [x] D [x] M  `OB-12-Creating` Sign-up · setting up
- [x] D [x] M  `OB-13-YoureIn` Sign-up · you’re in

#### My Qualifications (8)

- [x] D [x] M  `QU-01-Pending` My Qualifications · verification pending
- [x] D [x] M  `QU-02-ActionRequired` My Qualifications · action required
- [x] D [x] M  `QU-03-InfoSubmitted` My Qualifications · information submitted
- [x] D [x] M  `QU-04-Approved` My Qualifications · approved, setup incomplete
- [x] D [x] M  `QU-05-LiveEnabled` My Qualifications · live access enabled
- [x] D [x] M  `QU-06-MultiRole` My Qualifications · several roles
- [x] D [x] M  `QU-07-Restricted` My Qualifications · suspended
- [x] D [x] M  `QU-08-Decision` Qualification decision

#### Readiness and identity check (9)

- [x] D [x] M  `R-01-Readiness` Readiness · 2 of 4
- [x] D [x] M  `R-02-IdStart` Identity · choose document
- [x] D [x] M  `R-03-IdUpload` Identity · upload photos
- [x] D [x] M  `R-04-IdSelfie` Identity · selfie
- [x] D [x] M  `R-05-IdChecking` Identity · checking
- [x] D [x] M  `R-06-IdFailed` Identity · couldn’t verify
- [x] D [x] M  `R-07-IdVerified` Identity · verified
- [x] D [x] M  `R-12-Readiness4` Readiness · 4 of 4, submitted
- [x] D [x] M  `R-13-ReadinessDone` Readiness · approved, orientation next

#### Credentials and evidence (15)

- [x] D [x] M  `R-08-Evidence` Credentials & evidence · choose a role
- [x] D [x] M  `R-08a-RoleEmpty` Credentials & evidence · role chosen, none yet
- [x] D [x] M  `R-10-EvidenceList` Credentials & evidence · one area not covered
- [x] D [x] M  `R-10b-EvidenceEducational` Credentials & evidence · Educational
- [x] D [x] M  `R-10c-EvidenceReady` Credentials & evidence · all covered
- [x] D [x] M  `R-09-EvidenceAdd` Add certificate · 1 upload
- [x] D [x] M  `R-09b-ExpiryFound` Add certificate · 2 expiry found
- [x] D [x] M  `R-09c-NoExpiryFound` Add certificate · 2 no expiry
- [x] D [x] M  `R-09d-ExpiryAsk` Add certificate · 2 expiry asked
- [x] D [x] M  `R-09e-ExpiryMissing` Add certificate · 2 expiry missing
- [x] D [x] M  `R-09f-MapAreas` Add certificate · 3 areas
- [x] D [x] M  `R-09g-MapError` Add certificate · 3 no area ticked
- [x] D [x] M  `R-09h-Experience` Add certificate · 4 experience
- [x] D [x] M  `R-09i-Review` Add certificate · 5 review and save
- [x] D [x] M  `R-09j-EditCertificate` Edit certificate

#### Agreements and conflict of interest (4)

- [x] D [x] M  `R-11-Declarations` Agreements and declarations
- [x] D [x] M  `R-11b-AgreementView` Agreements · document viewer
- [x] D [x] M  `R-11d-ConflictOfInterest` Conflict of interest
- [x] D [x] M  `R-11c-ConflictForm` Conflict of interest · declare a conflict

#### Orientation · hub and welcome (6)

- [x] D [x] M  `VO-00-Locked` Orientation · locked until approved
- [x] D [x] M  `VO-01-Welcome` Orientation · welcome
- [x] D [x] M  `VO-02-WelcomeBack` Orientation · welcome back
- [x] D [x] M  `VO-03-Restricted` Orientation · paused
- [x] D [x] M  `VO-04-Overview` Orientation · modules, first visit
- [x] D [x] M  `VO-05-OverviewProgress` Orientation · modules, 2 of 6

#### Orientation · Module 1 (14)

- [x] D [x] M  `VO-M1-1-Overview` Module 1 · overview
- [x] D [x] M  `VO-M1-2-Video` Module 1 · video
- [x] D [x] M  `VO-M1-2b-Transcript` Module 1 · video, transcript open
- [x] D [x] M  `VO-M1-3-Remember` Module 1 · what to remember
- [x] D [x] M  `VO-M1-4-KCIntro` Module 1 · knowledge check intro
- [x] D [x] M  `VO-M1-Q1` Module 1 · question 1
- [x] D [x] M  `VO-M1-Q2` Module 1 · question 2
- [x] D [x] M  `VO-M1-Q2a-Selected` Module 1 · question 2, answer selected
- [x] D [x] M  `VO-M1-Q2b-Incorrect` Module 1 · question 2, not quite
- [x] D [x] M  `VO-M1-Q3` Module 1 · question 3
- [x] D [x] M  `VO-M1-Q4` Module 1 · question 4
- [x] D [x] M  `VO-M1-Q5` Module 1 · question 5
- [x] D [x] M  `VO-M1-Passed` Module 1 · passed
- [x] D [x] M  `VO-M1-Retry` Module 1 · retry needed

#### Orientation · Module 2 (12)

- [x] D [x] M  `VO-M2-1-Overview` Module 2 · overview
- [x] D [x] M  `VO-M2-2-Video` Module 2 · video
- [x] D [x] M  `VO-M2-2b-Transcript` Module 2 · video, transcript open
- [x] D [x] M  `VO-M2-3-Remember` Module 2 · what to remember
- [x] D [x] M  `VO-M2-4-KCIntro` Module 2 · knowledge check intro
- [x] D [x] M  `VO-M2-Q1` Module 2 · question 1
- [x] D [x] M  `VO-M2-Q2` Module 2 · question 2
- [x] D [x] M  `VO-M2-Q3` Module 2 · question 3
- [x] D [x] M  `VO-M2-Q4` Module 2 · question 4
- [x] D [x] M  `VO-M2-Q5` Module 2 · question 5
- [x] D [x] M  `VO-M2-Passed` Module 2 · passed
- [x] D [x] M  `VO-M2-Retry` Module 2 · retry needed

#### Orientation · Module 3 (12)

- [x] D [x] M  `VO-M3-1-Overview` Module 3 · overview
- [x] D [x] M  `VO-M3-2-Video` Module 3 · video
- [x] D [x] M  `VO-M3-2b-Transcript` Module 3 · video, transcript open
- [x] D [x] M  `VO-M3-3-Remember` Module 3 · what to remember
- [x] D [x] M  `VO-M3-4-KCIntro` Module 3 · knowledge check intro
- [x] D [x] M  `VO-M3-Q1` Module 3 · question 1
- [x] D [x] M  `VO-M3-Q2` Module 3 · question 2
- [x] D [x] M  `VO-M3-Q3` Module 3 · question 3
- [x] D [x] M  `VO-M3-Q4` Module 3 · question 4
- [x] D [x] M  `VO-M3-Q5` Module 3 · question 5
- [x] D [x] M  `VO-M3-Passed` Module 3 · passed
- [x] D [x] M  `VO-M3-Retry` Module 3 · retry needed

#### Orientation · Module 4 (12)

- [x] D [x] M  `VO-M4-1-Overview` Module 4 · overview
- [x] D [x] M  `VO-M4-2-Video` Module 4 · video
- [x] D [x] M  `VO-M4-2b-Transcript` Module 4 · video, transcript open
- [x] D [x] M  `VO-M4-3-Remember` Module 4 · what to remember
- [x] D [x] M  `VO-M4-4-KCIntro` Module 4 · knowledge check intro
- [x] D [x] M  `VO-M4-Q1` Module 4 · question 1
- [x] D [x] M  `VO-M4-Q2` Module 4 · question 2
- [x] D [x] M  `VO-M4-Q3` Module 4 · question 3
- [x] D [x] M  `VO-M4-Q4` Module 4 · question 4
- [x] D [x] M  `VO-M4-Q5` Module 4 · question 5
- [x] D [x] M  `VO-M4-Passed` Module 4 · passed
- [x] D [x] M  `VO-M4-Retry` Module 4 · retry needed

#### Orientation · Module 5 (12)

- [x] D [x] M  `VO-M5-1-Overview` Module 5 · overview
- [x] D [x] M  `VO-M5-2-Video` Module 5 · video
- [x] D [x] M  `VO-M5-2b-Transcript` Module 5 · video, transcript open
- [x] D [x] M  `VO-M5-3-Remember` Module 5 · what to remember
- [x] D [x] M  `VO-M5-4-KCIntro` Module 5 · knowledge check intro
- [x] D [x] M  `VO-M5-Q1` Module 5 · question 1
- [x] D [x] M  `VO-M5-Q2` Module 5 · question 2
- [x] D [x] M  `VO-M5-Q3` Module 5 · question 3
- [x] D [x] M  `VO-M5-Q4` Module 5 · question 4
- [x] D [x] M  `VO-M5-Q5` Module 5 · question 5
- [x] D [x] M  `VO-M5-Passed` Module 5 · passed
- [x] D [x] M  `VO-M5-Retry` Module 5 · retry needed

#### Orientation · Module 6 (13)

- [x] D [x] M  `VO-M6-1-Overview` Module 6 · overview
- [x] D [x] M  `VO-M6-2-Video` Module 6 · video
- [x] D [x] M  `VO-M6-2b-Transcript` Module 6 · video, transcript open
- [x] D [x] M  `VO-M6-3-Remember` Module 6 · commitment, not ticked
- [x] D [x] M  `VO-M6-3b-RememberTicked` Module 6 · commitment ticked
- [x] D [x] M  `VO-M6-4-KCIntro` Module 6 · knowledge check intro
- [x] D [x] M  `VO-M6-Q1` Module 6 · question 1
- [x] D [x] M  `VO-M6-Q2` Module 6 · question 2
- [x] D [x] M  `VO-M6-Q3` Module 6 · question 3
- [x] D [x] M  `VO-M6-Q4` Module 6 · question 4
- [x] D [x] M  `VO-M6-Q5` Module 6 · question 5
- [x] D [x] M  `VO-M6-Passed` Orientation · all six modules done
- [x] D [x] M  `VO-M6-Retry` Module 6 · retry needed

#### Role training · pathway (4)

- [x] D [x] M  `RT-01-Pathways` Role training · pathway, one role
- [x] D [x] M  `RT-02-PathwaysMulti` Role training · pathways, two roles
- [x] D [x] M  `RT-12-Complete` Training complete
- [x] D [x] M  `RT-13-CompletePartial` Training complete · one of two roles

#### Role training · Educational Validator (13)

- [x] D [x] M  `RT-EV-0-Intro` EV training · introduction
- [x] D [x] M  `RT-EV-L1` EV training · lesson 1
- [x] D [x] M  `RT-EV-L1a-Unanswered` EV training · lesson 1, reflection not answered
- [x] D [x] M  `RT-EV-L2` EV training · lesson 2
- [x] D [x] M  `RT-EV-L3` EV training · lesson 3
- [x] D [x] M  `RT-EV-L4` EV training · lesson 4
- [x] D [x] M  `RT-EV-Q1` EV check · question 1
- [x] D [x] M  `RT-EV-Q2` EV check · question 2
- [x] D [x] M  `RT-EV-Q3` EV check · question 3
- [x] D [x] M  `RT-EV-Q4` EV check · question 4
- [x] D [x] M  `RT-EV-Q5` EV check · question 5
- [x] D [x] M  `RT-EV-Passed` EV check · passed
- [x] D [x] M  `RT-EV-Retry` EV check · retry needed

#### Role training · Subject Matter Validator (12)

- [x] D [x] M  `RT-SMV-0-Intro` SMV training · introduction
- [x] D [x] M  `RT-SMV-L1` SMV training · lesson 1
- [x] D [x] M  `RT-SMV-L2` SMV training · lesson 2
- [x] D [x] M  `RT-SMV-L3` SMV training · lesson 3
- [x] D [x] M  `RT-SMV-L4` SMV training · lesson 4
- [x] D [x] M  `RT-SMV-Q1` SMV check · question 1
- [x] D [x] M  `RT-SMV-Q2` SMV check · question 2
- [x] D [x] M  `RT-SMV-Q3` SMV check · question 3
- [x] D [x] M  `RT-SMV-Q4` SMV check · question 4
- [x] D [x] M  `RT-SMV-Q5` SMV check · question 5
- [x] D [x] M  `RT-SMV-Passed` SMV check · passed
- [x] D [x] M  `RT-SMV-Retry` SMV check · retry needed

#### Role training · Assessment Validator (12)

- [x] D [x] M  `RT-AV-0-Intro` AV training · introduction
- [x] D [x] M  `RT-AV-L1` AV training · lesson 1
- [x] D [x] M  `RT-AV-L2` AV training · lesson 2
- [x] D [x] M  `RT-AV-L3` AV training · lesson 3
- [x] D [x] M  `RT-AV-L4` AV training · lesson 4
- [x] D [x] M  `RT-AV-Q1` AV check · question 1
- [x] D [x] M  `RT-AV-Q2` AV check · question 2
- [x] D [x] M  `RT-AV-Q3` AV check · question 3
- [x] D [x] M  `RT-AV-Q4` AV check · question 4
- [x] D [x] M  `RT-AV-Q5` AV check · question 5
- [x] D [x] M  `RT-AV-Passed` AV check · passed
- [x] D [x] M  `RT-AV-Retry` AV check · retry needed

#### Workspace walkthrough (7)

- [x] D [x] M  `WT-01-Overview` Workspace walkthrough · overview
- [x] D [x] M  `WT-02-Layout` Walkthrough · lesson 1
- [x] D [x] M  `WT-03-Lessons` Walkthrough · lesson 2
- [x] D [x] M  `WT-04-Scoring` Walkthrough · lesson 3
- [x] D [x] M  `WT-05-NovaDiscuss` Walkthrough · lesson 4
- [x] D [x] M  `WT-06-Submit` Walkthrough · lesson 5
- [x] D [x] M  `WT-07-Complete` Walkthrough complete

#### Validation Centre (3)

- [x] D [x] M  `VC-14-CentreEstablished` Validation Centre
- [x] D [x] M  `VC-13-Guide` Validation Centre · guide
- [x] D [x] M  `VC-13b-GuideThanks` Validation Centre · guide, feedback sent

#### Role Assessment · before you begin (5)

- [x] D [x] M  `RA-01-Intro` Role Assessment · introduction
- [x] D [x] M  `RA-01b-ReadinessFailed` Role Assessment · readiness check failed
- [x] D [x] M  `RA-02-BeginConfirm` Role Assessment · begin confirmation
- [x] D [x] M  `RA-16-Resume` Attempt in progress · resume
- [x] D [x] M  `RA-17-AttemptsUsed` Both attempts used

#### Role Assessment · the nine question formats (11)

- [x] D [x] M  `RA-Q1-Single` Question 1 · single choice
- [x] D [x] M  `RA-Q2-Multiple` Question 2 · multiple choice
- [x] D [x] M  `RA-Q3-BestResponse` Question 3 · best response
- [x] D [x] M  `RA-Q4-Ordering` Question 4 · ordering
- [x] D [x] M  `RA-Q5-Matching` Question 5 · matching
- [x] D [x] M  `RA-Q6-Evidence` Question 6 · evidence selection
- [x] D [x] M  `RA-Q7-ScoreJudgement` Question 7 · score judgement
- [x] D [x] M  `RA-Q8-ShortAnswer` Question 8 · short answer
- [x] D [x] M  `RA-Q9-Artefact` Question 9 · artefact review
- [x] D [x] M  `RA-Q17-Unanswered` Question 17 · from review
- [x] D [x] M  `RA-Q28-Single` Question 28 · single choice

#### Role Assessment · timer and connection states (4)

- [x] D [x] M  `RA-S1-Offline` Exam · offline, saved on this device
- [x] D [x] M  `RA-S2-TenMinutes` Exam · 10 minutes left
- [x] D [x] M  `RA-S3-LeaveBlocked` Exam · trying to leave
- [x] D [x] M  `RA-S4-TimeUp` Exam · time up, submitted

#### Role Assessment · review and submit (5)

- [x] D [x] M  `RA-10-Review` Review answers
- [x] D [x] M  `RA-11-SubmitConfirm` Submit confirmation
- [x] D [x] M  `RA-11b-SubmitFailed` Submit failed
- [x] D [x] M  `RA-12-Submitted` Submitted · awaiting result
- [x] D [x] M  `RA-12b-SubmittedTimeUp` Submitted when time ran out

#### Role Assessment · results (4)

- [x] D [x] M  `RA-13-Passed` Result · passed
- [x] D [x] M  `RA-14-NotPassed` Result · not passed
- [x] D [x] M  `RA-15-History` Attempt history
- [x] D [ ] M  `SG-End` Where to find each section

### Link 5B (Y53DuJtrUQ4wDtijayCURd, 232 screens)

#### Workspace · reviewing a lesson (8)

- [x] D [x] M  `WS-01-Video` Workspace · video lesson + My Review
- [x] D [x] M  `WS-02-Reading` Workspace · reading lesson
- [x] D [x] M  `WS-31-ReadingPage2` Workspace · reading, page 2 (ready to mark reviewed)
- [x] D [x] M  `WS-03-Assessment` Workspace · quiz with the answer key
- [x] D [x] M  `WS-27-MarkedReviewed` Workspace · item marked as reviewed
- [x] D [x] M  `WS-32-Video11` Workspace · lesson 1.1 video
- [x] D [x] M  `WS-33-Reading21` Workspace · lesson 2.1 reading
- [x] D [x] M  `WS-34-Video22` Workspace · lesson 2.2 video, last item

#### Workspace · scoring, evidence and findings (4)

- [x] D [x] M  `WS-04-ScoreLow` Workspace · low score, evidence required
- [x] D [x] M  `WS-05-Capture` Workspace · capture and attach evidence
- [x] D [x] M  `WS-06-FindingDone` Workspace · finding and evidence attached
- [x] D [x] M  `WS-30-LastQuestion` Workspace · last question scored

#### Workspace · Nova and Discuss (5)

- [x] D [x] M  `WS-07-Nova` Workspace · Nova, lesson summary
- [x] D [x] M  `WS-08-NovaAnswer` Workspace · Nova answer
- [x] D [x] M  `WS-09-Team` Workspace · Discuss, team
- [x] D [x] M  `WS-10-Creator` Workspace · Discuss, clarification
- [x] D [x] M  `WS-29-CaseChat` Workspace · Discuss, case chat

#### Workspace · other roles and states (4)

- [x] D [x] M  `WS-14-EVVariant` Workspace · Educational Validator
- [x] D [x] M  `WS-15-AVVariant` Workspace · Assessment Validator
- [x] D [x] M  `WS-25-SessionExpired` Workspace · secure session ended
- [x] D [x] M  `WS-26-Paused` Workspace · case paused

#### Submit and the validation report (5)

- [x] D [x] M  `WS-11-Summary` Review summary
- [x] D [x] M  `WS-12-SummaryBlocked` Review summary · items missing
- [x] D [x] M  `WS-13-Submitted` Review submitted
- [x] D [x] M  `WS-16-ReportWaiting` Report · waiting for reviews
- [x] D [x] M  `WS-17-Report` Validation report

#### Case Lead (2)

- [x] D [x] M  `WS-18-LeadSummary` Case Lead · coordination summary
- [x] D [x] M  `WS-19-ReleaseConfirm` Case Lead · release report

#### Re-review, final result and course updates (5)

- [x] D [x] M  `WS-20-ReReview` Re-review required
- [x] D [x] M  `WS-21-ReReviewCompare` Re-review · compare and rescore
- [x] D [x] M  `WS-22-ReSubmit` Re-review summary
- [x] D [x] M  `WS-23-Final` Validation complete
- [x] D [x] M  `WS-24-Update` Course update review

#### Evidence vault (2)

- [x] D [x] M  `WS-28-EvidenceVault` Evidence vault
- [x] D [x] M  `WS-28b-EvidenceEmpty` Evidence vault · empty

#### New assignments (2)

- [x] D [x] M  `ASG-001-NewAssignment` Dashboard · new assignment invitation
- [x] D [x] M  `ASG-001b-Invitations` Assignment Requests

#### Assignment preview (5)

- [x] D [x] M  `ASG-002-Overview` Assignment preview · overview
- [x] D [x] M  `ASG-002b-Outline` Assignment preview · course outline
- [x] D [x] M  `ASG-002c-RoleSMV` Assignment preview · responsibilities (Subject Matter)
- [x] D [x] M  `ASG-002d-RoleEV` Assignment preview · responsibilities (Educational)
- [x] D [x] M  `ASG-002e-RoleAV` Assignment preview · responsibilities (Assessment)

#### Decline and expiry (3)

- [x] D [x] M  `ASG-002f-DeclineDialog` Decline invitation
- [x] D [x] M  `ASG-002g-Declined` Invitation declined
- [x] D [x] M  `ASG-002h-Expired` Invitation expired

#### Declaration before accepting (6)

- [x] D [x] M  `ASG-003-NotStarted` Declaration · not started
- [x] D [x] M  `ASG-003b-Incomplete` Declaration · items missing
- [x] D [x] M  `ASG-003c-Ready` Declaration · ready to accept
- [x] D [x] M  `ASG-003d-Agreement` Declaration · agreement open
- [x] D [x] M  `ASG-003e-ConflictYes` Declaration · conflict disclosed
- [x] D [x] M  `ASG-003f-ConflictReview` Declaration · pending conflict review

#### Accepted and team (4)

- [x] D [x] M  `ASG-004-Accepted` Assignment accepted
- [x] D [x] M  `ASG-004b-TeamReady` Team ready
- [x] D [x] M  `ASG-004c-Withdrawn` Assignment withdrawn
- [x] D [x] M  `ASG-005-Team` Meet your validation team

#### Practice test · reviewing (9)

- [x] D [x] M  `PC-01-Intro` Practice test · intro
- [x] D [x] M  `PC-02-Video` Practice · video lesson
- [x] D [x] M  `PC-03-Reading` Practice · reading lesson
- [x] D [x] M  `PC-18-ReadingPage2` Practice · reading, page 2
- [x] D [x] M  `PC-04-Assessment` Practice · quiz with the answer key
- [x] D [x] M  `PC-16-MarkedReviewed` Practice · item marked as reviewed
- [x] D [x] M  `PC-19-Video11` Practice · lesson 1.1 video
- [x] D [x] M  `PC-20-Reading21` Practice · lesson 2.1 reading
- [x] D [x] M  `PC-21-Video22` Practice · lesson 2.2 video, last item

#### Practice test · scoring with Nova (6)

- [x] D [x] M  `PC-05-Nova` Practice · Nova explains only
- [x] D [x] M  `PC-06-NovaAnswer` Practice · Nova answer
- [x] D [x] M  `PC-07-ScoreLow` Practice · low score, evidence required
- [x] D [x] M  `PC-08-Capture` Practice · capture evidence
- [x] D [x] M  `PC-09-FindingDone` Practice · finding attached
- [x] D [x] M  `PC-17-LastQuestion` Practice · last question scored

#### Practice test · submit and feedback (5)

- [x] D [x] M  `PC-10-Summary` Practice · review summary
- [x] D [x] M  `PC-11-SummaryBlocked` Practice · summary, items missing
- [x] D [x] M  `PC-12-Submitted` Practice test submitted
- [x] D [x] M  `PC-13-Feedback` Practice feedback · close to the expert
- [x] D [x] M  `PC-14-FeedbackDifferences` Practice feedback · some differences

#### My Validations (7)

- [x] D [x] M  `MV-001-Active` My Validations · active
- [x] D [x] M  `MV-001b-Submitted` My Validations · submitted
- [x] D [x] M  `MV-001c-Completed` My Validations · completed
- [x] D [x] M  `MV-001d-Empty` My Validations · no cases
- [x] D [x] M  `MV-001e-Paused` My Validations · paused and withdrawn
- [x] D [x] M  `MV-002-Completed` Completed case summary
- [x] D [x] M  `MV-002b-Submitted` Submitted case · awaiting decision

#### Discussions (9)

- [x] D [x] M  `DSC-001-Inbox` Discussions · inbox
- [x] D [x] M  `DSC-001b-Creator` Discussions · creator thread
- [x] D [x] M  `DSC-001c-Team` Discussions · team thread
- [x] D [x] M  `DSC-001d-CoValidator` Discussions · co-validator thread
- [x] D [x] M  `DSC-002-New` Discussions · new message
- [x] D [x] M  `DSC-002b-Sent` Discussions · message sent
- [x] D [x] M  `DSC-003-Empty` Discussions · no conversations
- [x] D [x] M  `DSC-004-Closed` Discussions · closed case
- [x] D [x] M  `DSC-005-Search` Discussions · search results

#### Calendar (8)

- [x] D [x] M  `CAL-001-Week` Calendar · week
- [x] D [x] M  `CAL-001b-Month` Calendar · month
- [x] D [x] M  `CAL-002-Availability` Calendar · my availability
- [x] D [x] M  `CAL-002b-Saved` Calendar · availability saved
- [x] D [x] M  `CAL-003-Connect` Calendar · connected calendars
- [x] D [x] M  `CAL-003b-Google` Calendar · connect Google
- [x] D [x] M  `CAL-003c-SyncError` Calendar · sync error
- [x] D [x] M  `CAL-007-Empty` Calendar · not connected

#### Meetings (9)

- [x] D [x] M  `CAL-004-Schedule` Schedule a meeting · with the creator
- [x] D [x] M  `CAL-004b-Sent` Invitation sent
- [x] D [x] M  `CAL-004c-CoValidators` Schedule a meeting · with co-validators
- [x] D [x] M  `CAL-004d-NoZoom` Schedule a meeting · Zoom not connected
- [x] D [x] M  `CAL-005-Detail` Meeting · confirmed
- [x] D [x] M  `CAL-005b-Pending` Meeting · awaiting reply
- [x] D [x] M  `CAL-005c-Declined` Meeting · creator declined
- [x] D [x] M  `CAL-006-Reschedule` Reschedule meeting
- [x] D [x] M  `CAL-006b-Cancel` Cancel meeting

#### Performance · overview and breakdown (4)

- [x] D [x] M  `PER-001-Overview` Performance · overview
- [x] D [x] M  `PER-002-Breakdown` Performance · breakdown
- [x] D [x] M  `PER-002b-Methodology` Scoring methodology
- [x] D [x] M  `PER-002c-Evidence` Supporting evidence drawer

#### Performance · score states (6)

- [x] D [x] M  `PER-002d-NoData` Breakdown · no data yet
- [x] D [x] M  `PER-002e-Provisional` Breakdown · provisional
- [x] D [x] M  `PER-002f-Partial` Breakdown · partially evaluated
- [x] D [x] M  `PER-002g-UnderDispute` Breakdown · under dispute
- [x] D [x] M  `PER-002h-Recalculating` Breakdown · recalculating
- [x] D [x] M  `PER-002i-Error` Breakdown · error

#### Performance · dimension and case evidence (6)

- [x] D [x] M  `PER-002A-ReviewAccuracy` Dimension · Review Accuracy & Quality
- [x] D [x] M  `PER-002A-b-CaseEvidence` Case evidence · upheld
- [x] D [x] M  `PER-002A-c-PartiallyUpheld` Case evidence · partially upheld
- [x] D [x] M  `PER-002A-d-AuditScoring` Audit scoring detail
- [x] D [x] M  `PER-002A-e-RequestCorrection` Request record correction
- [x] D [x] M  `PER-002A-f-CorrectionSent` Correction request submitted

#### Feedback and quality reviews (10)

- [x] D [x] M  `PER-003-Inbox` Feedback · inbox
- [x] D [x] M  `PER-003b-AuditDetail` Feedback · quality audit
- [x] D [x] M  `PER-003c-DevFeedback` Feedback · development
- [x] D [x] M  `PER-003d-Recognition` Feedback · recognition
- [x] D [x] M  `PER-003e-Acknowledged` Feedback · acknowledged
- [x] D [x] M  `PER-003f-Clarify` Feedback · request clarification
- [x] D [x] M  `PER-003g-ClarifyThread` Feedback · clarification answered
- [x] D [x] M  `PER-003h-CorrectiveAction` Feedback · corrective action
- [x] D [x] M  `PER-003i-Overturned` Feedback · audit overturned
- [x] D [x] M  `PER-003j-Empty` Feedback · empty

#### Performance history (6)

- [x] D [x] M  `PER-004-History` History · trend
- [x] D [x] M  `PER-004b-Snapshot` History · snapshot
- [x] D [x] M  `PER-004c-Compare` History · compare periods
- [x] D [x] M  `PER-004d-ChangeLog` History · score change log
- [x] D [x] M  `PER-004e-Corrected` History · corrected snapshot
- [x] D [x] M  `PER-004f-NoHistory` History · no history yet

#### Improvement and development (10)

- [x] D [x] M  `PER-005-Development` Development · activities
- [x] D [x] M  `PER-005b-Activity` Development · activity in progress
- [x] D [x] M  `PER-005c-Recommended` Development · recommended activity
- [x] D [x] M  `PER-005d-Dismiss` Development · dismiss
- [x] D [x] M  `PER-005e-SubmitEvidence` Development · submit practice
- [x] D [x] M  `PER-005f-Pending` Development · verification pending
- [x] D [x] M  `PER-005g-Corrective` Development · corrective action
- [x] D [x] M  `PER-005h-Progress` Development · progress
- [x] D [x] M  `PER-005i-NeedsRevision` Development · needs revision
- [x] D [x] M  `PER-005j-Empty` Development · empty

#### Reviews and disputes (9)

- [x] D [x] M  `PER-006-Requests` Reviews & disputes · my requests
- [x] D [x] M  `PER-006b-NewRequest` Reviews · request a review
- [x] D [x] M  `PER-006c-Submitted` Reviews · request received
- [x] D [x] M  `PER-006d-UnderReview` Reviews · under review
- [x] D [x] M  `PER-006e-ResponseNeeded` Reviews · your response needed
- [x] D [x] M  `PER-006f-DecisionAmended` Reviews · record amended
- [x] D [x] M  `PER-006g-Upheld` Reviews · original upheld
- [x] D [x] M  `PER-006h-Closed` Reviews · closed, outside scope
- [x] D [x] M  `PER-006i-PromotionHold` Reviews · advancement on hold

#### Career Progression (7)

- [x] D [x] M  `PRO-003-Overview` Career Progression · Principal
- [x] D [x] M  `PRO-003b-InProgress` Career Progression · in progress (Associate example)
- [x] D [x] M  `PRO-003c-VerificationPending` Career Progression · verification pending
- [x] D [x] M  `PRO-003d-Restricted` Career Progression · advancement on hold (Senior example)
- [x] D [x] M  `PRO-003e-DataUnavailable` Career Progression · data unavailable
- [x] D [x] M  `PRO-005-Advanced` You’ve advanced
- [x] D [x] M  `PRO-005b-RankHistory` Rank history

#### Requirements and qualifying cases (4)

- [x] D [x] M  `PRO-004-Requirements` Advancement requirements
- [x] D [x] M  `PRO-004b-PrincipalPath` Path to Principal (Senior example)
- [x] D [x] M  `PRO-004c-QualifyingCases` Qualifying cases
- [x] D [x] M  `PRO-004d-ReportRecord` Report an incorrect record

#### My Qualifications · expanding (7)

- [x] D [x] M  `QUAL-001-MyQualifications` My Qualifications
- [x] D [x] M  `QUAL-002-Expand` Expand qualifications
- [x] D [x] M  `QUAL-003-Requirements` Qualification requirements
- [x] D [x] M  `QUAL-004-Evidence` Professional evidence · certificate expired
- [x] D [x] M  `QUAL-004b-AddCertificate` Add a certificate
- [x] D [x] M  `QUAL-004c-Updated` Professional evidence · all areas covered
- [x] D [x] M  `QUAL-004d-Renew` Renew certificate

#### Competency assessment and verification (6)

- [x] D [x] M  `QUAL-005-AssessmentIntro` Competency assessment · intro
- [x] D [x] M  `QUAL-005b-Question` Competency assessment · question
- [x] D [x] M  `QUAL-005c-Result` Competency assessment · passed
- [x] D [x] M  `QUAL-005d-RetakeVariant` Competency assessment · not passed
- [x] D [x] M  `QUAL-006-Verification` Verification status
- [x] D [x] M  `QUAL-006b-MoreEvidence` Verification · more evidence needed

#### Decisions and history (5)

- [x] D [x] M  `QUAL-007-Approved` Authorization approved
- [x] D [x] M  `QUAL-007b-Limited` Approved with limited scope
- [x] D [x] M  `QUAL-007c-NotAuthorized` Not authorized
- [x] D [x] M  `QUAL-008-Details` Authorization details
- [x] D [x] M  `QUAL-009-History` Qualification history

#### Validator Profile (9)

- [x] D [x] M  `VP-01-Overview` Validator Profile · overview
- [x] D [x] M  `VP-02-PublicPreview` Validator Profile · public preview
- [x] D [x] M  `VP-03-EditBasics` Validator Profile · edit basics
- [x] D [x] M  `VP-04-Expertise` Validator Profile · expertise and areas
- [x] D [x] M  `VP-08-Qualifications` Validator Profile · qualifications and roles
- [x] D [x] M  `VP-08b-ExitRole` Validator Profile · exit a role
- [x] D [x] M  `VP-08c-RoleExited` Validator Profile · role exited
- [x] D [x] M  `VP-09-Saved` Validator Profile · saved, profile complete
- [x] D [x] M  `VP-10-Unsaved` Validator Profile · unsaved changes

#### Settings · account and security (8)

- [x] D [x] M  `SET-001-Account` Settings · account and Validator ID
- [x] D [x] M  `SET-001b-Copied` Settings · ID copied
- [x] D [x] M  `SET-001c-IDCard` Settings · Validator ID card
- [x] D [x] M  `SET-001d-Saved` Settings · details saved
- [x] D [x] M  `SET-001e-Suspended` Settings · ID suspended
- [x] D [x] M  `SET-002-Security` Settings · security
- [x] D [x] M  `SET-002b-2FA` Settings · set up two-step verification
- [x] D [x] M  `SET-002c-2FAOn` Settings · two-step verification on

#### Settings · notifications, availability, privacy (7)

- [x] D [x] M  `SET-003-Notifications` Settings · notifications
- [x] D [x] M  `SET-003b-Saved` Settings · notifications saved
- [x] D [x] M  `SET-004-Availability` Settings · availability and capacity
- [x] D [x] M  `SET-004b-Pause` Settings · pause new assignments
- [x] D [x] M  `SET-004c-Paused` Settings · assignments paused
- [x] D [x] M  `SET-005-Privacy` Settings · privacy and data
- [x] D [x] M  `SET-005b-Deactivate` Settings · deactivate blocked

#### Your Assistant · Creio (8)

- [x] D [x] M  `YA-01-Home` Your Assistant · home
- [x] D [x] M  `YA-02-History` Your Assistant · Creio history
- [x] D [x] M  `YA-03-UsageDetail` Your Assistant · usage detail
- [x] D [x] M  `YA-04-AllowanceDetail` Your Assistant · case allowance
- [x] D [x] M  `YA-09-RunningLow` Your Assistant · allowance running low
- [x] D [x] M  `YA-10-AllowanceUsed` Your Assistant · allowance used up
- [x] D [x] M  `YA-11-Consent` Your Assistant · consent for personal Creio
- [x] D [x] M  `YA-12-NewValidator` Your Assistant · new validator

#### Optional top-up, help, earnings, terms (12)

- [x] D [x] M  `YA-05-ChoosePack` Optional top-up · choose a pack
- [x] D [x] M  `YA-06-Review` Optional top-up · review
- [x] D [x] M  `YA-07-Complete` Optional top-up · complete
- [x] D [x] M  `YA-08-NotEnoughCredits` Optional top-up · not enough Credits
- [x] D [x] M  `HLP-001-HelpSupport` Help & Support
- [x] D [x] M  `HLP-001b-Sent` Help & Support · message sent
- [x] D [x] M  `EAR-001-Earnings` Earnings & Payout
- [x] D [x] M  `EAR-001c-PaidOut` Earnings · payout on its way
- [x] D [x] M  `EAR-001b-PayOut` Earnings · pay out now
- [x] D [x] M  `LEG-001-Terms` Terms & policies
- [x] D [x] M  `LEG-001c-Accepted` Terms · Privacy notice accepted
- [x] D [x] M  `LEG-001b-Privacy` Terms · what changed in the Privacy notice
<!-- /link5 -->
