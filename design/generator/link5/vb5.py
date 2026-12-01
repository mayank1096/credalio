"""Link 5 · Batch 5: role training, workspace walkthrough, Validation Centre.

Training.dc.html  prop s — focus mode: role intro (ev|sm|av), lessons 1–4 per role (+ EV-01 reflection unanswered),
                  role knowledge check Q1–Q5 per role, passed / retry per role.  Lesson anatomy = the Lesson page (NOVA-016).
Pathway.dc.html   prop p: one | two | done | partial  — validator shell (RT-01/02, RT-12/13)
Walkthrough.dc.html prop w: overview | l1…l5 | done  — focus mode (WT-01 … WT-07)
Centre.dc.html    prop c: centre | guide | thanks   — validator shell (VC-14, VC-13, VC-13b)
Client content from rt_l.json (lessons) and rt_q.json (knowledge checks).
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.environ['V5_NOWRITE'] = '1'
import vb4
import vb1
del os.environ['V5_NOWRITE']
from v5kit import *

LS = json.load(open(os.path.join(HERE, 'rt_l.json')))
QR = json.load(open(os.path.join(HERE, 'rt_q.json')))
BASE = vb4.BASE + open(os.path.join(HERE, 'vb5.css')).read()
TICK = vb4.TICK
tagv = vb4.tagv
ROLES = {'ev': ('EV', 'Educational Validator', 'Learn to review learning', 'path', ['Examine learning outcomes and how well content supports them', 'Evaluate structure, progression and clarity', 'Spot gaps in activities and practice', 'Record specific, evidence-based educational findings'],
                'Whether the learning experience is clear, well structured, supported by meaningful activities and aligned with Credalio’s standards. Not whether you like a teaching style.'),
         'sm': ('SMV', 'Subject Matter Validator', 'Review with subject expertise', 'target', ['Find factual errors and incorrect calculations', 'Judge subject depth against the declared level', 'Check claims are relevant and current', 'Document clear, evidence-based subject findings'],
                'Whether what the course teaches is correct, developed enough and right for its learners, within your approved areas.'),
         'av': ('AV', 'Assessment Validator', 'Review how learning is measured', 'quiz', ['Check assessments match the stated outcomes', 'Review question and task quality', 'Evaluate scoring and feedback', 'Judge whether evidence shows real competence'],
                'Whether questions, tasks and scoring really show that learners can do what the course promises.')}
LQ = {'ev': ['Does the course teach what it promises?', 'Can learners follow the learning journey?', 'Can learners practise what they learn?', 'Can you explain and support your observations?'],
      'sm': ['Can learners trust what is being taught?', 'Does the content match its declared level?', 'Is the subject knowledge appropriate and up to date?', 'Can you support your professional judgment?'],
      'av': ['Does the assessment measure the outcome?', 'Are questions clear, fair and appropriate?', 'Is scoring clear and consistent?', 'Does the evidence show real competence?']}
def lkey(r, n): return 'RT-%s-L%d' % (ROLES[r][0], n)
def code(r): return ROLES[r][0]

# ---------------------------------------------------------------- lesson rail (left)
def lrail(r, on):
    items = [('Introduction', '20–25 min in total')] + [(LS[lkey(r, n)]['title'], 'About %d min' % (5 if n == 4 else 4)) for n in range(1, 5)] + [('Role knowledge check', '5 questions · 80% to pass')]
    st = lambda i: 'done' if i < on else ('now' if i == on else 'to')
    return '<aside class="vo-rail rt-rail"><span class="vd-k">%s training</span><ol>%s</ol><p class="vo-saved">%sProgress saved</p></aside>' % (
        ROLES[r][1].replace(' Validator', ''), ''.join('<li class="%s"><i>%s</i><div><b>%s</b><small>%s</small></div></li>' % (st(i), ck(11) if st(i) == 'done' else i, a, b) for i, (a, b) in enumerate(items)), ck(11))

def intro(r):
    C, T, H, icn, can, focus_ = ROLES[r]
    lessons = ''.join('<li><span class="rt-n">%s%d</span><div><b>%s</b><small>%s</small></div><span class="ds-tag line">%d min</span></li>' % ('', n, LS[lkey(r, n)]['title'], LQ[r][n - 1], 5 if n == 4 else 4) for n in range(1, 5))
    main = '''<div class="vo-mh rt-mh"><div class="vo-mn">%s</div><div><span class="vl-k">Role training · %s</span><h1 class="vd-h1">%s</h1><p class="vd-sub">Four short lessons, then a 5-question check. Example course: Introduction to Personal Budgeting.</p>
<div class="vl-meta"><span class="ds-tag line">%s20–25 min</span><span class="ds-tag">0 of 4 lessons</span></div></div></div>
<section class="ds-card vd-card rt-focus"><span class="vd-k">What you’ll focus on</span><p>%s</p></section>
<div class="rt-two"><section class="ds-card vd-card"><div class="vd-ch"><h3>Lessons</h3><span class="vd-k">No video · read at your pace</span></div><ol class="rt-ls">%s<li class="kc"><span class="rt-n">%s</span><div><b>%s knowledge check</b><small>5 questions · 80%% to pass</small></div>%s</li></ol></section>
<section class="ds-card vd-card"><div class="vd-ch"><h3>By the end, you’ll be able to</h3></div><ul class="vo-learn rt-can">%s</ul></section></div>''' % (
        ic(icn, 28), T, H, ic('clock', 12), focus_, lessons, ic('quiz', 15), T.replace(' Validator', ''), ic('lock', 14), ''.join('<li>%s<span>%s</span></li>' % (ck(12), x) for x in can))
    return '<div class="vo-wrap">%s<div class="vo-main">%s<div class="vl-foot">%s%s</div></div></div>' % (lrail(r, 0), main, ghost('Training pathways', 'RT-01-Pathways.dc.html', 'sm'), btn('Start lesson 1', 'RT-%s-L1.dc.html' % C, 'sm2'))

def example(L):
    ex = L['ex']
    if not ex:
        return ''
    caps = [x for x in ex if x.isupper() and len(x) > 3]
    if caps:
        blocks, cur = [], None
        for x in ex:
            if x.isupper() and len(x) > 3:
                cur = [x, []]; blocks.append(cur)
            elif cur: cur[1].append(x)
            else: blocks.append(['', [x]]); cur = blocks[-1]
        h = ''
        for lab, items in blocks:
            sub = [y for y in items if y.startswith('What ')]
            if sub:
                k = items.index(sub[0]); pre, lst = items[:k], items[k + 1:]
                h += '<div class="rt-eb"><span class="vd-k">%s</span>%s<span class="vd-k rt-sl">%s</span><ul class="rt-pv">%s</ul></div>' % (lab.capitalize(), ''.join('<p>%s</p>' % y for y in pre), sub[0],
                    ''.join(('<li class="gap"><i>%s</i><span>%s</span><em>Gap</em></li>' % (ic('warn', 12), y)) if y.startswith('No ') else ('<li><i>%s</i><span>%s</span></li>' % (ck(11), y)) for y in lst))
            else:
                h += '<div class="rt-eb"><span class="vd-k">%s</span>%s</div>' % (lab.capitalize(), ''.join('<p>%s</p>' % y.lstrip('• ') for y in items))
    else:
        lead, rest = ex[0], ex[1:]
        cap = note = ''
        if rest and len(rest[-1]) > 40:
            note, rest = rest[-1], rest[:-1]
        if len(rest) % 2 == 1:
            cap, rest = rest[0], rest[1:]
        pairs = ''.join('<li><span>%s</span><b>%s</b></li>' % (rest[i], rest[i + 1]) for i in range(0, len(rest), 2))
        h = '<div class="rt-eb"><p class="rt-lead">%s</p>%s%s%s</div>' % (lead, ('<span class="vd-k">%s</span>' % cap) if cap else '', ('<ul class="rt-tab">%s</ul>' % pairs) if rest else '', ('<small class="rt-note">%s</small>' % note) if note else '')
    return '<div class="rt-ex">%s</div>' % h

def lesson(r, n, answered=True):
    L = LS[lkey(r, n)]
    C = code(r)
    opts = ''.join('<span class="ds-opt%s" role="radio" aria-checked="%s"><b class="vl-l">%s</b><span>%s</span>%s</span>' % (
        ' on ok' if (answered and i == L['rc']) else '', 'true' if answered and i == L['rc'] else 'false', 'ABCD'[i], o, ('<span class="vl-ya">%sYour answer</span>' % ck(11)) if answered and i == L['rc'] else '') for i, o in enumerate(L['ro']))
    fb = ('<div class="vl-fb"><span class="vl-fbi">%s</span><div><b>Correct</b><p>%s</p></div></div>' % (ck(16, 3), L['rfb'])) if answered else '<p class="rt-pick">%sPick an answer to finish the lesson.</p>' % ic('help', 14)
    main = '''<div class="vo-mh rt-mh"><div class="vo-mn">%s%d</div><div><span class="vl-k">Lesson %d of 4 · %s</span><h1 class="vd-h1">%s</h1><p class="vd-sub">%s</p>
<div class="vl-meta"><span class="ds-tag line">%sAbout %d min</span></div></div></div>
<section class="ds-card vl-sec"><span class="vl-n">01</span><div><h2>What you need to know</h2>%s</div></section>
<section class="ds-card vl-sec"><span class="vl-n">02</span><div><h2>See it in practice</h2><span class="vd-k">Worked example · %s</span>%s
<div class="vl-find"><span class="vd-k">%s</span><p>%s</p></div>
<div class="rt-do"><b>What the validator should do</b><p>%s</p></div></div></section>
<section class="ds-card vl-sec"><span class="vl-n">03</span><div><h2>What to remember</h2><p class="vl-big">%s</p></div></section>
<section class="ds-card vl-sec" id="refl"><span class="vl-n">04</span><div><h2>Quick reflection</h2><p class="vl-q">%s</p><div class="vl-opts" role="radiogroup">%s</div>%s</div></section>''' % (
        '', n, n, ROLES[r][1], L['title'], L['q'], ic('clock', 12), 5 if n == 4 else 4,
        ''.join('<p>%s</p>' % p for p in L['know']), L['exTitle'], example(L), L['findLabel'].capitalize(), L['finding'], L['do'], L['rem'], L['rq'], opts, fb)
    nxt = 'RT-%s-L%d.dc.html' % (C, n + 1) if n < 4 else 'RT-%s-Q1.dc.html' % C
    cta = btn('Complete lesson &amp; continue' if n < 4 else 'Go to the knowledge check', nxt, 'sm2') if answered else '<a class="rt-hint" href="#refl">%sAnswer the reflection to continue</a><span class="ds-btn sm2 ev-dis" aria-disabled="true"><span>Complete lesson &amp; continue</span></span>' % ic('help', 14)
    prev = 'RT-%s-0-Intro.dc.html' % C if n == 1 else 'RT-%s-L%d.dc.html' % (C, n - 1)
    return '<div class="vo-wrap">%s<div class="vo-main">%s<div class="vl-foot">%s%s</div></div></div>' % (lrail(r, n), main, ghost('Previous', prev, 'sm'), cta)

def rquestion(r, n):
    C = code(r)
    q = QR['RT-%s-Q%d' % (C, n)]
    nxt = 'RT-%s-Q%d.dc.html' % (C, n + 1) if n < 5 else 'RT-%s-Passed.dc.html' % C
    h = vb4.question(0, n, '', q, nxt, 'A clear finding names the gap, points to the evidence and suggests what would resolve it.')
    return h.replace('<span class="vl-k">Question %d of 5</span>' % n, '<span class="vl-k">%s check · question %d of 5</span>' % (ROLES[r][1].replace(' Validator', ''), n))

def rresult(r, ok):
    C, T = code(r), ROLES[r][1]
    emb = '<div class="ko-emb ko-v%s" aria-hidden="true">%s<span class="ko-halo"></span><span class="ko-disc">%s</span></div>' % ('' if ok else ' am', kit.conf() if ok else '', TICK if ok else ic('quiz', 28))
    return '''<div class="id-out ob-in">%s%s<h1 class="vd-h1">%s</h1><p class="vd-sub">%s</p>
<div class="id-oc vo-res">%s<div><b>%s</b><small>4 correct answers needed to pass</small>%s</div></div>
<div class="id-cta">%s</div><p class="id-links">%s</p></div>''' % (
        emb, ('<span class="ds-tag green lg">%s%s training complete</span>' % (ck(12), T.replace(' Validator', ''))) if ok else '<span class="ds-tag amber lg">Retry needed</span>',
        'Well done, Ada' if ok else 'You’re nearly there', ('You’re ready to practise %s validation in the workspace.' % T.replace(' Validator', '').lower()) if ok else 'Look again at the two you missed, then try again. The questions come in a new order each time.',
        ring(100, '5/5', 'correct', 'rtr%s%s' % (r, ok), 120, True) if ok else ring(60, '3/5', 'correct', 'rtr%s%s' % (r, ok), 120).replace('#5C86FF', '#F2B44B').replace('#1652F0', '#D68C14'), 'Passed' if ok else 'Not yet',
        '' if ok else '<ul class="rt-miss">%s</ul>' % ''.join('<li><span class="vd-k">Question %d</span><b>%s</b><a class="ds-link sm" href="RT-%s-L%d.dc.html">Lesson %d</a></li>' % (q, LQ[r][q - 1], C, q, q) for q in (2, 4)),
        btn('See your next step', 'RT-12-Complete.dc.html') if ok else btn('Try again', 'RT-%s-Q1.dc.html' % C),
        '<a href="RT-01-Pathways.dc.html">Back to training pathways</a>')

TS = []
for r in ['ev', 'sm', 'av']:
    TS += [('%s-intro' % r, intro(r))] + [('%s-l%d' % (r, n), lesson(r, n)) for n in range(1, 5)] + [('%s-q%d' % (r, n), rquestion(r, n)) for n in range(1, 6)] + [('%s-pass' % r, rresult(r, True)), ('%s-retry' % r, rresult(r, False))]
TS += [('ev-l1a', lesson('ev', 1, False))]
TJS = SHELL_JS + '''var TS = %s;
class Component extends DCLogic {
  renderVals() {
    var s = this.props.s || 'ev-intro', v = {};
    TS.forEach(function (k) { v['t_'.concat(k.replace('-', '_'))] = k === s; });
    var r = s.split('-')[0];
    v.tone = /retry/.test(s) ? 'am' : (/pass/.test(s) ? 'ok' : 'cb'); v.rootCls = 'v-app';
    v.tTitle = {ev: 'Educational Validator training', sm: 'Subject Matter Validator training', av: 'Assessment Validator training'}[r];
    v.tSub = /q\\d/.test(s) ? 'Role knowledge check' : 'Role training';
    v.askOn = !/q[0-9]/.test(s);
    var st = s.split('-')[1], at = st === 'intro' ? 0 : (/^l/.test(st) ? +st.charAt(1) : (st === 'pass' ? 6 : 5));
    for (var k = 1; k <= 6; k++) { v['b'.concat(k)] = k - 1 < at ? 'd' : (k - 1 === at ? 'n' : ''); }
    shellVals(this, v);
    return v;
  }
}''' % json.dumps([k for k, _ in TS])
ASK = vb4.ASKB
TPROG = '<span class="vo-bp" aria-label="Training progress">%s</span>' % ''.join('<i class="{{b%d}}"></i>' % k for k in range(1, 7))
write('Training.dc.html', doc('Validator · role training · shared source', BASE, focus('{{tTitle}}', '{{tSub}}', ASK, ''.join(
    '<sc-if value="{{t_%s}}" hint-placeholder-val="{{ %s }}">%s</sc-if>' % (k.replace('-', '_'), 'true' if k == 'ev-intro' else 'false', h) for k, h in TS), TPROG, 'RT-01-Pathways.dc.html'), TJS, (1440, 1400)))

# ================================================================ pathways + training complete (shell)
def pathcard(r, state, done=0, second=False):
    C, T, H, icn, can, _ = ROLES[r]
    steps = [LS[lkey(r, n)]['title'] for n in range(1, 5)] + ['Role knowledge check']
    lis = ''.join('<li class="%s"><i>%s</i><span>%s</span></li>' % ('done' if i < done else ('now' if i == done and state != 'to' else ''), ck(11) if i < done else i + 1, s) for i, s in enumerate(steps))
    tg = {'to': '<span class="ds-tag">Not started</span>', 'now': '<span class="ds-tag blue"><i class="vd-pul"></i>%d of 4 lessons</span>' % done, 'done': tagv('Completed', 'green')}[state]
    act = {'to': (ghost('Start', 'RT-%s-0-Intro.dc.html' % C, 'sm') if second else btn('Start', 'RT-%s-0-Intro.dc.html' % C, 'sm2')), 'now': btn('Continue', 'RT-%s-L%d.dc.html' % (C, done + 1), 'sm2'), 'done': ghost('Review lessons', 'RT-%s-0-Intro.dc.html' % C, 'sm')}[state]
    return '''<article class="rt-path %s">%s<div class="rt-ph"><b>%s training</b><small>%s</small></div>%s
<ol class="rt-steps">%s</ol><div class="rt-pf"><small>4 short lessons · about 20–25 min · 80%% to pass %s</small>%s</div></article>''' % (state, chip_ic(icn), T, can[0], tg, lis, tip('Lessons are short and practical, about 3–5 minutes each, with no video. Progress is saved for each role.'), act)

RPATH = vb1.J(('done', 'Sent 14 Nov'), ('done', 'Approved 21 Nov'), ('now', 'Orientation done · role lessons'), ('to', 'Walkthrough, practice, Role Assessment'), ('to', 'Your first case'))
def pathways(two):
    return head('Training', 'Your role. Your responsibility.', 'You’ve finished orientation. Now learn what your role examines, how to apply its standards and how to write clear, evidence-based findings.', tagv('Orientation complete', 'green')) + vb1.path_card(vb1.JT, 'Stage 3 of 5', RPATH) + '''
<div class="rt-plist ob-in3">%s</div>''' % ((pathcard('ev', 'now', 2) + pathcard('sm', 'to', second=True)) if two else pathcard('ev', 'to'))

def complete(partial):
    rows = [('Common orientation', '6 of 6 modules', 'done'), ('Educational Validator training', '4 of 4 lessons · check passed', 'done')]
    if partial: rows.append(('Subject Matter Validator training', '1 of 4 lessons · continue any time', 'target'))
    rows.append(('Validator commitment', 'Acknowledged', 'done'))
    return '''<div class="id-out rt-done ob-in"><div class="ko-emb ko-v%s" aria-hidden="true"><span class="ko-halo"></span><span class="ko-disc">%s</span></div>%s
<h1 class="vd-h1">%s</h1><p class="vd-sub">Next comes the workspace assessment: a short walkthrough, an untimed practice test, then the timed Role Assessment.</p>
<div class="id-oc"><ul class="rt-prog">%s</ul>
<div class="rt-nxt"><span class="vd-k">Your next step · workspace assessment</span><div class="rt-3">%s</div></div></div>
<div class="id-cta">%s</div><p class="id-links"><a href="RT-01-Pathways.dc.html">Back to training pathways</a></p></div>''' % (
        ' cb' if partial else '', ck(30, 2.6) if partial else TICK, '<span class="ds-tag blue lg">1 of 2 roles ready</span>' if partial else '<span class="ds-tag green lg">%sTraining complete</span>' % ck(12),
        'You’re ready to practise' if partial else 'Your training is complete',
        ''.join('<li>%s<div><b>%s</b><small>%s</small></div>%s</li>' % (chip_ic('check', 'ok') if st == 'done' else chip_ic(st), a, b, tagv('Completed', 'green') if st == 'done' else '<span class="ds-tag blue"><i class="vd-pul"></i>In progress</span>') for a, b, st in rows),
        ''.join('<div><i>%d</i><b>%s</b><small>%s</small></div>' % (i + 1, a, b) for i, (a, b) in enumerate([('Workspace walkthrough', '5 short videos'), ('Practice test', 'Untimed · instant feedback'), ('Role Assessment', 'Timed · 60 min · counts')])),
        btn('Start the walkthrough', 'WT-01-Overview.dc.html'))

PS = [('one', pathways(False)), ('two', pathways(True)), ('done', complete(False)), ('partial', complete(True))]
PJS = SHELL_JS + '''var PS = %s;
class Component extends DCLogic {
  renderVals() {
    var p = this.props.p || 'one', v = {};
    PS.forEach(function (k) { v['p_'.concat(k)] = k === p; });
    v.tone = p === 'done' ? 'ok' : 'cb'; v.rootCls = 'v-app';
    shellVals(this, v);
    return v;
  }
}''' % json.dumps([k for k, _ in PS])
write('Pathway.dc.html', doc('Validator · role training pathways · shared source', BASE, shell('Validation Centre', {}, ''.join(
    '<sc-if value="{{p_%s}}" hint-placeholder-val="{{ %s }}">%s</sc-if>' % (k, 'true' if k == 'one' else 'false', h) for k, h in PS), 'Role training'), PJS, (1440, 1100)))

# ================================================================ workspace walkthrough (focus)
WL = [('Your workspace at a glance', '4:10', 'Where everything lives: your review items on the left, the lesson in the middle, My Review and Nova on the right.',
       ['Left: your review items with progress; other content is inspect-only', 'Middle: the lesson, as video, reading or quiz', 'Right: My Review (five questions) and Nova', 'Header: Evidence, Discuss and the due date'],
       [('00:00', 'Welcome. This is the workspace you’ll use on every case.'), ('00:42', 'On the left are your review items, with a tick when you’ve finished one.'), ('01:30', 'In the middle, the lesson opens: a video, a reading or a quiz.'), ('02:40', 'On the right, My Review holds your five questions, and Nova sits beside it.')]),
      ('Reviewing videos, readings and quizzes', '5:20', 'How each lesson type opens, how to capture a moment, and why “Mark as reviewed” unlocks only after 90% watched or every page read.',
       ['Video: player and synced transcript; capture any moment', 'Reading: full document; highlight and capture a passage', 'Quiz: questions with the creator’s answer key and marking', '“Mark as reviewed” unlocks after 90% watched or all pages read'],
       [('00:00', 'Every lesson opens in the middle of the screen.'), ('00:55', 'Videos come with a transcript that follows along. Pause and capture the moment as evidence.'), ('02:10', 'Readings open as a full document you can highlight.'), ('03:40', 'Quizzes show the creator’s answer key next to each question.')]),
      ('Scoring, evidence and findings', '6:05', 'The 0–4 scale, when a finding is required, how to attach evidence and choose who sees it, and when to mark an issue as critical.',
       ['4 Excellent · 3 Meets standard · 2 Needs improvement · 1 Major issues · 0 Does not meet', 'Scores 0–2 need evidence and a recommended correction', 'A critical issue blocks approval until it’s fixed', 'Choose who sees evidence: creator and team, validators only, or Case Lead only'],
       [('00:00', 'Each of your five questions is scored from 0 to 4.'), ('01:20', 'If you score 0, 1 or 2, attach evidence and write the correction you recommend.'), ('03:05', 'Tick “Critical issue” when something must be fixed before approval.'), ('04:30', 'Choose who can see each piece of evidence.')]),
      ('Nova and the three Discuss channels', '4:45', 'What Nova can and can’t see, and which channel to use: Team, Clarification or Case chat.',
       ['Nova explains and points to evidence; it never scores', 'Team: validators only; never share scores before coordination', 'Clarification: formal questions to the creator', 'Case chat: informal updates with the creator and team'],
       [('00:00', 'Nova sits next to My Review. Ask it about the lesson you’re looking at.'), ('01:15', 'Nova can only see this course, never other validators’ scores or notes.'), ('02:30', 'Use Team to talk to your co-validators.'), ('03:40', 'Use Clarification for formal questions to the creator.')]),
      ('Summary, submit and what happens next', '3:50', 'Checking your review before you submit, why submit is blocked until all five questions are scored, and how the combined report is produced.',
       ['Submit unlocks when 5 of 5 are scored', 'Every 0–2 needs evidence and a correction', 'The report is generated after all three reviews', 'A critical issue always overrides a high average'],
       [('00:00', 'When you’ve scored all five questions, open View summary.'), ('01:05', 'The completion check shows anything still missing.'), ('02:10', 'Once you submit, your review is read-only.'), ('03:00', 'When all three reviews are in, the Case Lead releases one combined report.')])]
WSTAGE = [('Workspace walkthrough', '5 short videos'), ('Practice test', 'Untimed · instant feedback'), ('Role Assessment', 'Timed · 60 min · counts')]
def wstages(on, done0=False):
    return '<ol class="wt-st">%s</ol>' % ''.join('<li class="%s"><i>%s</i><div><b>%s</b><small>%s</small></div></li>' % (
        'done' if (i == 0 and done0) else ('now' if i == on else ''), ck(12) if (i == 0 and done0) else i + 1, a, b) for i, (a, b) in enumerate(WSTAGE))
def wt_overview():
    return '''<div class="wt-o">%s<div class="wt-oh"><h1 class="vd-h1">Learn the workspace</h1><p class="vd-sub">Five short videos walk you through the workspace you’ll use on every case. Then a practice test, and finally the timed Role Assessment.</p></div>
<section class="ds-card vd-card"><div class="vd-ch"><h3>Five short videos</h3><span class="vd-k">About 24 minutes · watch in order</span></div><ol class="wt-ls">%s</ol></section>
<div class="vl-foot">%s%s</div></div>''' % (wstages(0),
        ''.join('<li><span class="wt-th">%s<b>%s</b></span><div><span class="vd-k">Video %d</span><b>%s</b><small>%s</small></div></li>' % (vb4.PLAY, d, i + 1, t, a) for i, (t, d, a, _, _) in enumerate(WL)),
        ghost('Back to role training', 'RT-12-Complete.dc.html', 'sm'), btn('Start walkthrough', 'WT-02-Layout.dc.html', 'sm2'))
def wt_lesson(n):
    t, d, about, rem, tr = WL[n]
    side = ''.join('<li class="%s"><i>%s</i><div><b>%s</b><small>%s</small></div></li>' % ('done' if i < n else ('now' if i == n else ''), ck(11) if i < n else i + 1, a, b) for i, (a, b, _, _, _) in enumerate(WL))
    nx = ('WT-0%d-%s.dc.html' % (n + 3, ['Lessons', 'Scoring', 'NovaDiscuss', 'Submit', 'Complete'][n])) if n < 4 else 'WT-07-Complete.dc.html'
    return '''<div class="vo-wrap"><aside class="vo-rail"><span class="vd-k">Workspace walkthrough · %d of 5 watched</span><ol>%s</ol></aside><div class="vo-main">
<span class="vl-k">Lesson %d of 5 · video · %s</span><h1 class="vd-h1 wt-h">%s</h1>
<div class="vo-vid"><div><div class="vl-frame wt-f"><div class="wt-mock in" aria-hidden="true"><div class="wm-l"><i class="d"></i><i class="n"></i><i></i><i></i></div><div class="wm-m"><i></i><i class="s"></i><i></i></div><div class="wm-r"><b>My Review</b><span></span><span></span><span class="s"></span></div><span class="wm-hl h%d"></span></div><span class="wt-wm">VAL-2026-0084 · practice · watermarked</span>
<div class="vl-ctl"><button type="button" class="vl-play" aria-label="Pause">%s</button><span class="vl-t">01:30 / 0%s</span><div class="vl-prog"><i style="width: 36%%"></i><b style="left: 36%%"></b></div><span class="vl-cc">CC</span><span class="vl-cc">1×</span></div></div>
<section class="ds-card vd-card wt-ab"><div class="vd-ch"><h3>About this lesson</h3></div><p>%s</p><ul class="vo-learn">%s</ul></section></div>
<section class="ds-card vd-card vo-tr"><div class="vd-ch"><h3>Transcript</h3><span class="vd-k">Synced</span></div><div class="vo-trl">%s</div></section></div>
<div class="vl-foot">%s%s</div></div></div>''' % (
        n, side, n + 1, d, t, n + 1, vb4.PAUSE, d, about, ''.join(('<li class="sc">%s</li>' % ''.join('<span><b>%s</b>%s</span>' % (p.split(' ', 1)[0], p.split(' ', 1)[1]) for p in x.split(' · '))) if x.startswith('4 Excellent') else '<li>%s<span>%s</span></li>' % (ck(12), x) for x in rem),
        ''.join('<p class="%s"><span>%s</span>%s</p>' % ('n' if i == 1 else '', a, b) for i, (a, b) in enumerate(tr)),
        ghost('Previous', 'WT-01-Overview.dc.html' if n == 0 else 'WT-0%d-%s.dc.html' % (n + 1, ['Layout', 'Lessons', 'Scoring', 'NovaDiscuss'][n - 1]), 'sm'), btn('Finish walkthrough' if n == 4 else 'Next lesson', nx, 'sm2'))
def wt_done():
    return '''<div class="id-out ob-in"><div class="ko-emb ko-v" aria-hidden="true">%s<span class="ko-halo"></span><span class="ko-disc">%s</span></div><span class="ds-tag green lg">%sWalkthrough complete</span>
<h1 class="vd-h1">You’ve seen every part of the workspace</h1><p class="vd-sub">Next, try it yourself on a practice course. It isn’t timed and doesn’t count.</p>
<div class="id-oc wt-oc"><div class="vo-six wt-5">%s</div><p class="vo-nxl">Next · practice test, then the Role Assessment</p></div><div class="id-cta">%s</div><p class="id-links"><a href="WT-02-Layout.dc.html">Rewatch a lesson</a></p></div>''' % (
        kit.conf(), TICK, ck(12), ''.join('<span class="d">%s<small>%s</small></span>' % (ck(11), l) for l in ['Layout', 'Lessons', 'Scoring', 'Nova', 'Submit']), btn('Start practice test', '#'))
WS = [('overview', wt_overview())] + [('l%d' % (i + 1), wt_lesson(i)) for i in range(5)] + [('done', wt_done())]
WJS = SHELL_JS + '''var WS = %s;
class Component extends DCLogic {
  renderVals() {
    var w = this.props.w || 'overview', v = {};
    WS.forEach(function (k) { v['w_'.concat(k)] = k === w; });
    v.tone = w === 'done' ? 'ok' : 'cb'; v.rootCls = 'v-app'; v.askOn = true;
    var at = w === 'overview' ? 0 : (w === 'done' ? 6 : +w.charAt(1));
    for (var k = 1; k <= 5; k++) { v['b'.concat(k)] = k < at ? 'd' : (k === at ? 'n' : ''); }
    v.wSub = w === 'done' ? 'Step 1 of 3 · walkthrough complete' : 'Step 1 of 3 · walkthrough';
    shellVals(this, v);
    return v;
  }
}''' % json.dumps([k for k, _ in WS])
write('Walkthrough.dc.html', doc('Validator · workspace walkthrough · shared source', BASE.replace(',.vf-root:has(.vo-qwrap) .vf-main', ''), focus('Workspace assessment', '{{wSub}}', vb4.ASKB, ''.join(
    '<sc-if value="{{w_%s}}" hint-placeholder-val="{{ %s }}">%s</sc-if>' % (k, 'true' if k == 'overview' else 'false', h) for k, h in WS), '<span class="vo-bp" aria-label="Walkthrough progress">%s</span>' % ''.join('<i class="{{b%d}}"></i>' % k for k in range(1, 6)), 'RT-12-Complete.dc.html'), WJS, (1440, 1100)))

# ================================================================ Validation Centre (shell)
GUIDES = [('Basics', '6', 'How validation works', 'valid'), ('Findings', '2', 'What makes a good finding', 'badge'), ('Method', '7', 'Using rubrics and criteria', 'quiz'),
          ('Conduct', '4', 'Independence and conflicts', 'lock'), ('Earnings', '5', 'How you earn as a validator', 'earn'), ('AI', '4', 'Working with your Copilot', 'nova')]
CENTRE = head('Validator', 'Validation Centre', 'Keep your knowledge current, renew approvals and find guides.', '') + '''
<section class="ds-card vd-focus vc-up ob-in2">%s<div><span class="vd-k">Renewal due in 29 days</span><b>Renew Subject Matter · Data Analytics</b><small>Your approval ends on 30 Dec 2026. Renew to keep receiving Subject Matter assignments.</small></div>%s</section>
<section class="ds-card vd-card ob-in3"><div class="vd-ch"><h3>Your qualifications</h3><a class="ds-link sm" href="QU-06-MultiRole.dc.html">See all</a></div>
<ul class="vc-q"><li>%s<div><b>Subject Matter · Data Analytics</b><small>Valid to 30 Dec 2026</small></div><span class="ds-tag amber">Renewal due</span></li><li>%s<div><b>Educational · Data Analytics</b><small>Approved 2 Feb 2026</small></div>%s</li>
<li>%s<div><b>Orientation</b><small>Completed v1.0 · v1.1 adds “How inspections work” (10 min)</small></div>%s</li></ul><div class="vc-qa">%s</div></section>
<section class="ds-card vd-card ob-in3"><div class="vd-ch"><h3>Guides</h3><label class="vc-s">%s<input placeholder="Search guides" aria-label="Search guides"></label></div>
<div class="vc-gl">%s</div></section>
%s''' % (chip_ic('target', 'am'), btn('Renew Subject Matter', '#', 'sm2'),
         chip_ic('target'), chip_ic('path'), tagv('Approved', 'green'), chip_ic('play'), ghost('Catch up', 'VO-05-OverviewProgress.dc.html', 'xs'), '<a class="ds-link sm" href="#">Add a role or area</a>', ic('search', 16),
         ''.join('<a class="vc-gd" href="VC-13-Guide.dc.html"><span class="vc-gi">%s</span><span class="vd-k">%s · %s min</span><b>%s</b>%s</a>' % (ic(i, 20), c, m, t, ic('arrowr', 15)) for c, m, t, i in GUIDES),
         '<section class="ds-card nova-card vd-nova ob-in4">%s<div class="vd-nova-b"><span class="vd-k">Your Copilot</span><p><b>Nova</b> explains modules and rules. It never answers assessment questions for you.</p></div><div class="vd-nova-a">%s</div></section>' % (nova_av('lg'), ghost('Ask Nova', '#', 'sm')))

SECS = [('Be specific about where', 'Point to the exact place: lesson, timestamp, slide or paragraph. “Lesson 4 is confusing” gives the creator nothing to fix. “Lesson 4, 03:12–03:40: the example switches from monthly to yearly figures without saying so” can be fixed in minutes.',
         ('Lesson 4 is confusing', 'Lesson 4, 03:12–03:40: the example switches from monthly to yearly figures without saying so')),
        ('Link it to the rubric', 'Every finding should name the criterion it affects. This keeps validation consistent across validators and protects you if the creator appeals. If something bothers you but doesn’t match a criterion, raise it as a comment instead.', None),
        ('Describe the outcome, not the rewrite', 'Tell the creator what “resolved” looks like and let them choose how to get there. Writing their content for them blurs your independence and makes corrections harder to verify.', None)]
def guide(thanks):
    body = ''.join('<section id="g%d"><h2><span>%02d</span>%s</h2><p>%s</p>%s</section>' % (i, i + 1, t, p, ('<div class="vc-cmp"><div class="b"><span class="vd-k">Vague</span><p>“%s”</p></div><div class="g"><span class="vd-k">Specific</span><p>“%s”</p></div></div>' % ex) if ex else '') for i, (t, p, ex) in enumerate(SECS))
    fb = ('<div class="vc-fb ok">%s<span>Thanks, your feedback helps us improve this guide.</span><a class="ds-link sm" href="VC-13-Guide.dc.html">Undo</a></div>' % ck(13)) if thanks else (
        '<div class="vc-fb"><span>Was this helpful?</span>%s%s</div>' % (ghost('Yes', 'VC-13b-GuideThanks.dc.html', 'xs'), ghost('No', 'VC-13b-GuideThanks.dc.html', 'xs')))
    return '''<nav class="vu-crumb ob-in" aria-label="Breadcrumb"><a href="VC-14-CentreEstablished.dc.html">Validation Centre</a>%s<a href="VC-14-CentreEstablished.dc.html">Guides</a>%s<span aria-current="page">What makes a good finding</span></nav>
<div class="vc-art ob-in2"><article class="ds-card vc-a"><span class="vd-k">Findings · 2 min read · updated 2 Nov</span><h1 class="vd-h1">What makes a good finding</h1>
<p class="vc-lead">Creators rely on your findings to improve their courses. A good finding is specific, tied to a criterion and possible to resolve.</p>%s%s</article>
<aside class="vc-toc"><section class="ds-card vd-card"><span class="vd-k">On this page</span><ol>%s</ol></section>
<section class="ds-card vd-card"><div class="vd-ch"><h3>Related guides</h3></div><ul class="vd-guides">%s</ul></section>
<section class="ds-card nova-card vd-nmini">%s<div><span class="vd-k">Your Copilot</span><p><b>Nova</b> can turn one of your notes into a specific finding.</p><div class="vd-nmini-a">%s</div></div></section></aside></div>''' % (
        ic('chev', 14), ic('chev', 14), body, fb, ''.join('<li class="%s"><a href="#g%d">%s</a></li>' % ('on' if i == 0 else '', i, t) for i, (t, _, _) in enumerate(SECS)),
        ''.join('<li><a href="VC-13-Guide.dc.html">%s<span>%s</span>%s</a></li>' % (chip_ic(i), t, ic('chev', 16)) for t, i in [('Using rubrics and criteria', 'quiz'), ('Independence and conflicts', 'lock'), ('How you earn as a validator', 'earn')]),
        nova_av('lg'), ghost('Ask Nova', '#', 'sm'))
CS = [('centre', CENTRE), ('guide', guide(False)), ('thanks', guide(True))]
CJS = SHELL_JS + '''var CS = %s;
class Component extends DCLogic {
  renderVals() {
    var c = this.props.c || 'centre', v = {};
    CS.forEach(function (k) { v['c_'.concat(k)] = k === c; });
    v.tone = c === 'centre' ? 'am' : 'cb';
    shellVals(this, v);
    return v;
  }
}''' % json.dumps([k for k, _ in CS])
write('Centre.dc.html', doc('Validator · Validation Centre · shared source', BASE, shell('Validation Centre', {'Assignment Requests': '2', 'My Validations': '3', 'Discussions': '4'}, ''.join(
    '<sc-if value="{{c_%s}}" hint-placeholder-val="{{ %s }}">%s</sc-if>' % (k, 'true' if k == 'centre' else 'false', h) for k, h in CS), 'Validation Centre'), CJS, (1440, 1100)))

# ---------------------------------------------------------------- boards
B = [('RT-01-Pathways', 'Role training · pathway, one role', 'Pathway', {'p': 'one'}), ('RT-02-PathwaysMulti', 'Role training · pathways, two roles', 'Pathway', {'p': 'two'})]
for r, C in [('ev', 'EV'), ('sm', 'SMV'), ('av', 'AV')]:
    B += [('RT-%s-0-Intro' % C, '%s training · introduction' % C, 'Training', {'s': '%s-intro' % r})]
    for n in range(1, 5):
        B += [('RT-%s-L%d' % (C, n), '%s training · lesson %d' % (C, n), 'Training', {'s': '%s-l%d' % (r, n)})]
        if r == 'ev' and n == 1: B += [('RT-EV-L1a-Unanswered', 'EV training · lesson 1, reflection not answered', 'Training', {'s': 'ev-l1a'})]
    B += [('RT-%s-Q%d' % (C, n), '%s check · question %d' % (C, n), 'Training', {'s': '%s-q%d' % (r, n)}) for n in range(1, 6)]
    B += [('RT-%s-Passed' % C, '%s check · passed' % C, 'Training', {'s': '%s-pass' % r}), ('RT-%s-Retry' % C, '%s check · retry needed' % C, 'Training', {'s': '%s-retry' % r})]
B += [('RT-12-Complete', 'Training complete', 'Pathway', {'p': 'done'}), ('RT-13-CompletePartial', 'Training complete · one of two roles', 'Pathway', {'p': 'partial'}),
      ('WT-01-Overview', 'Workspace walkthrough · overview', 'Walkthrough', {'w': 'overview'}),
      ('WT-02-Layout', 'Walkthrough · lesson 1', 'Walkthrough', {'w': 'l1'}), ('WT-03-Lessons', 'Walkthrough · lesson 2', 'Walkthrough', {'w': 'l2'}),
      ('WT-04-Scoring', 'Walkthrough · lesson 3', 'Walkthrough', {'w': 'l3'}), ('WT-05-NovaDiscuss', 'Walkthrough · lesson 4', 'Walkthrough', {'w': 'l4'}),
      ('WT-06-Submit', 'Walkthrough · lesson 5', 'Walkthrough', {'w': 'l5'}), ('WT-07-Complete', 'Walkthrough complete', 'Walkthrough', {'w': 'done'}),
      ('VC-14-CentreEstablished', 'Validation Centre', 'Centre', {'c': 'centre'}), ('VC-13-Guide', 'Validation Centre · guide', 'Centre', {'c': 'guide'}), ('VC-13b-GuideThanks', 'Validation Centre · guide, feedback sent', 'Centre', {'c': 'thanks'})]
H = json.load(open(os.path.join(HERE, 'vb5_h.json'))) if os.path.exists(os.path.join(HERE, 'vb5_h.json')) else {}
for code_, title, target, props in B:
    write(code_ + '.dc.html', wrapper(title + ' · Desktop', target, props, 1440, H.get(code_ + '.dc.html', 1200)))
    write(code_ + '-Mobile.dc.html', wrapper(title + ' · Mobile', target, props, 390, H.get(code_ + '-Mobile.dc.html', 1800)))
json.dump([[c, t, p] for c, t, _, p in B], open(os.path.join(HERE, 'vb5_boards.json'), 'w'))
print('ok', len(B), 'boards')
