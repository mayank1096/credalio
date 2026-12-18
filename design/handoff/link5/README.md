# Credalio · Link 5 · Validator · design handoff for developers

The designs are reference mockups. Rebuild them in your own components; don't copy the markup wholesale.
Every value you need (colour, size, spacing, radius, shadow, motion) is in each screen's `<style>` block and inline styles.

## What's in this handoff

| File | What it is |
|---|---|
| `credalio-link5-developer-package.zip` | The code of every screen, all images, the fonts, design tokens, a screen index and this README. Runs offline. |
| `credalio-link5-screen-book.pdf` | Every screen on its own page, desktop and mobile side by side, in flow order, with a contents page. Long pages are split into parts. |
| `credalio-link5-screenshots.zip` | Every board as a full-length image, numbered in flow order |
| `credalio-link5-developer-guide.pdf` | A short introduction: what is built, how to find your way around, what to know before building |
| `assets/` · `tokens/` | The images and design tokens on their own |

Inside the developer package:

| Folder / file | What it is |
|---|---|
| `index.html` | Every screen in flow order, by part, section and group, with desktop and mobile links. Start here. |
| `screens/5a/` | Link 5A · Becoming a validator: one responsive `.dc.html` file per screen, plus the small runtime that renders them (`support.js`, `vendor/`) |
| `screens/5b/` | Link 5B · Validator work: the same, for the second part |
| `assets/` | Every image used: logo, Nova and the other Copilot characters, avatars, the sign-in illustration, the Nova card background |
| `fonts/` | Google Sans (variable, latin + latin-ext) and `google-sans.css` |
| `tokens/` | Colours, type, radius, shadows, sizes, breakpoints and motion (`design-tokens.css`, `design-tokens.json`) |
| `screens.csv` | Part, section, group, title, desktop / mobile board, source file, props, and the screens each one links to |

**To open it:** unzip, then in the folder run `python3 -m http.server 8000` and open http://localhost:8000.
Opening the files straight from disk with `file://` will not work: browsers block the scripts.

**Font licence:** Google Sans is served by Google Fonts (fonts.google.com). Check its licence before you ship it;
Google Sans Flex or Inter at the same weights are the closest swaps.

## What is covered

Link 5 is the **validator** experience, in two parts: **5A** takes someone from signing up to becoming a qualified
validator, and **5B** covers the validation work itself and everything around it.
**471 screens, each designed for desktop (1440) and mobile (390): 942 boards** (5A 239 screens, 5B 232), plus 41 shared sources.

| Part | Section | Screens |
|---|---|---|
| 5A | Validator shell and dashboard | Shell, menus, bell, Nova and Ask Nova; the dashboard while becoming a validator (applied, reviewed, training, assessment) and as an active validator; course updates |
| 5A | Sign-up and My Qualifications | Become a validator sign-up; My Qualifications by state (pending, action required, submitted, approved, live, multi-role, restricted, not approved) |
| 5A | Readiness, identity, evidence and agreements | Readiness hub; identity check; credentials and evidence; add a certificate; agreements and declarations; conflict of interest |
| 5A | Orientation | Hub and welcome; Modules 1–6 with lessons, knowledge checks, Nova help and completion |
| 5A | Role training, walkthrough and Validation Centre | Training pathway; Educational, Subject Matter and Assessment Validator training; workspace walkthrough; Validation Centre |
| 5A | Role Assessment | Before you begin; the nine question formats; timer and connection states; review and submit; results and history |
| 5B | Validation workspace and report | Reviewing lessons, readings and quizzes; scoring, evidence and findings; Nova and Discuss; other roles; submit and the validation report; Case Lead; re-review and final result; evidence vault |
| 5B | Assignments and practice test | New assignments, preview, decline and expiry, declaration before accepting, accepted and team; the practice test from intro to feedback |
| 5B | My Validations, discussions, calendar and meetings | Validation list and states; discussions; calendar, availability and connections; meetings |
| 5B | Performance and feedback | Overview and breakdown, score states, dimensions and case evidence, feedback and quality reviews, history, development, reviews and disputes |
| 5B | Career progression and qualifications | Career levels, requirements and qualifying cases, expanding qualifications, competency assessment and verification, decisions and history |
| 5B | Profile, settings, assistant and help | Validator Profile; settings (account, security, notifications, availability, privacy); Your Assistant and Creio; top-up, help and support, earnings, terms |

## How the files are organised

- **Two parts, one package.** 5A and 5B were designed as two canvases. Their screens sit in `screens/5a/` and `screens/5b/`.
  Both use the same shell, kit and tokens.
- **One responsive file per screen.** The mobile board only previews the same file at 390 wide. Never treat it as a separate design.
- **States are props of one source.** A small board file like `QU-08-Decision.dc.html` contains only
  `<dc-import name="Qualifications" q="declined">`. The switch lives in the source's `renderVals()` / `<sc-if>` blocks.
  Build one component with a prop, not one component per board. `screens.csv` lists each board's props, and the shared
  sources are listed at the end of `index.html`.
- **Names:** `<AREA>-<NN>` plus a short name. Areas:
  - 5A: S shell, D dashboard, UPD course updates, NOVA Nova, OB sign-up, QU My Qualifications, R readiness,
    VO orientation, RT role training, WT workspace walkthrough, VC Validation Centre, RA Role Assessment
  - 5B: WS workspace, ASG assignments, PC practice test, MV My Validations, DSC discussions, CAL calendar and meetings,
    PER performance, PRO career progression, QUAL qualifications, VP Validator Profile, SET settings,
    YA Your Assistant, HLP help, EAR earnings, LEG terms
  A letter after the number is a state (for example `QU-07` restricted, `RA-S2` ten minutes left).
- **Copy:** the client's content, trimmed where it overloaded a screen.
- **Sample data:** names, scores, dates, fees and counts are realistic placeholders and are dynamic in the product.

## Links

- Buttons that lead to another screen are real links (file names) and work in the package.
- Some buttons are `href="#"` on purpose:
  - they act on the page (Save, Send, Upload, Download, Join Zoom), or are in-page controls (tabs, filters, question palette)
  - they lead to a section in the other part (for example Appeals & Revalidation from 5B); use `index.html` to find it
  - they lead outside this handoff: the Credit Wallet (Link 1), the creator and learner products, sign out

## Foundations

Same as Links 1, 2 and 4 (see `tokens/`). In short:

- **Type:** Google Sans 400 / 500 / 600. Headings and buttons 600; tags, chips and pills always 500.
- **Colour:** navy text `#0B1433`; one cobalt accent `#1652F0` (hover `#0E3BB8`); soft blues `#EAF0FF` / `#F5F8FF`;
  app background `#F7F9FD`; borders `#E6EAF3` / `#D6DDEE`; success `#0F6B45`; error `#B42318`.
- **Status:** green = complete, cobalt = in progress, amber = action needed, grey = not started / declined / in review.
- **Creio vs Credits:** Creio (AI usage) is always gold with the gold coin. Credits (wallet) always use the cobalt "C" coin.
- **Shape:** pill buttons; the primary is a cobalt pill with a white circle arrow. Cards radius 16–22 with 1.5px borders,
  separated inside by hairlines rather than nested boxes.
- **Breakpoints:** 1080, 960 (sidebar becomes a drawer), 760. Touch targets ≥ 44px. Motion turns off under `prefers-reduced-motion`.

## Patterns to build once

| Pattern | Where | Notes |
|---|---|---|
| Validator shell | dashboard, qualifications, performance, career, profile, settings | white sidebar (locked items while becoming a validator), sticky top bar with search, the gold Creio pill, help, bell and avatar; drawer under 960 |
| Focus flow | sign-up, identity check, certificate, conflict of interest, declaration, Role Assessment | slim bar with close, title and progress; sticky actions on mobile |
| Lesson player | orientation, role training, workspace lessons | lesson list, video / reading / knowledge check, transcript, resources; Previous / Next item |
| Validation workspace | real cases and the practice test | three panes: review items, the lesson, and the review panel (My Review, Nova, Discuss); tabs on mobile |
| Outcome page | submitted, passed, approved, accepted, sent | emblem → status pill → heading → sub → card / next step → button → small links |
| Drawer / dialog | confirms, decline, details | right drawer on desktop, bottom sheet on mobile |
| Nova | everywhere | Nova cards use the profile gradient; a thinking state runs before every reply |
| Info tooltip | everywhere | navy bubble behind an ⓘ; explanations live here, not in extra paragraphs |

Animations only run in the prototype's Play mode.

## Open items

- Fees, earnings, scores, durations and dates are samples for the client to confirm.
- Exam questions 10–16 and 18–27 aren't drawn: they reuse the nine question formats shown.
