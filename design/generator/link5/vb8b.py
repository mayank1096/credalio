"""Link 5 · Batch 8b: practice case (PC-*), Link 5B canvas.

Practice.dc.html  prop p (+ mp) — the same workspace as WS-* in practice mode: untimed, doesn't count, no team,
                  Nova explains only. Built from vb7's pieces; links are remapped from WS-* to PC-* boards.
PracticeCase.dc.html prop c — intro, summary (+ blocked), submitted, feedback (close / differences).
"""
import json, os, re, sys
os.environ['V5_CANVAS'] = '5b'
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import v5kit
_write = v5kit.write
v5kit.write = lambda name, s: None          # build vb7's pieces without rewriting its files
import vb7
v5kit.write = _write
from v5kit import *
write = _write
W = vb7
tagv = W.tagv

BASE = W.BASE + open(os.path.join(HERE, 'vb8a.css')).read()
LINKS = {'WS-01-Video': 'PC-02-Video', 'WS-02-Reading': 'PC-03-Reading', 'WS-31-ReadingPage2': 'PC-18-ReadingPage2', 'WS-03-Assessment': 'PC-04-Assessment',
         'WS-04-ScoreLow': 'PC-07-ScoreLow', 'WS-05-Capture': 'PC-08-Capture', 'WS-06-FindingDone': 'PC-09-FindingDone', 'WS-07-Nova': 'PC-05-Nova', 'WS-08-NovaAnswer': 'PC-06-NovaAnswer',
         'WS-11-Summary': 'PC-10-Summary', 'WS-12-SummaryBlocked': 'PC-11-SummaryBlocked', 'WS-13-Submitted': 'PC-12-Submitted', 'WS-27-MarkedReviewed': 'PC-16-MarkedReviewed',
         'WS-30-LastQuestion': 'PC-17-LastQuestion', 'WS-09-Team': '#', 'WS-10-Creator': '#', 'WS-29-CaseChat': '#', 'WS-28-EvidenceVault': '#', 'WS-28b-EvidenceEmpty': '#'}
def relink(h):
    for a, b in LINKS.items():
        h = h.replace('"%s.dc.html"' % a, '"%s"' % (b + '.dc.html' if b != '#' else '#'))
    h = h.replace('VAL-2026-0084', 'PRACTICE-A').replace('creator&nbsp;+&nbsp;team', 'compared with the expert').replace('Blocks approval until resolved', 'Would block approval on a real case')
    h = re.sub(r'<span class="ws-fl">Who can see this evidence .*?<div class="ws-who".*?</div>', '<p class="ws-dn cr">%s<span>In practice, your evidence is only compared with the expert’s review.</span></p>' % ic('lock', 14), h, flags=re.S) if 'ws-who' in h else h
    return h
PCOURSE = 'Practice course · Business costs basics'

def pbar(saved='14:20'):
    return '''<header class="ws-top"><a class="ds-x sm" href="PC-01-Intro.dc.html" aria-label="Leave the practice test">%s</a><div class="ws-tt"><b>%s</b><small>Practice test · not a real course</small></div>
<span class="ws-rc">%s<span>SMV · Subject quality</span></span><span class="ds-tag blue">Practice</span><span class="ws-due">%sNo timer · saved %s</span><span style="flex-grow: 1"></span><span class="ws-tbn sec">%s<span>Doesn’t count</span></span></header>''' % (
        ic('x', 16), PCOURSE, chip_ic('target'), ic('clock', 13), saved, ic('quiz', 14))
BAN = '<div class="ws-ban cb"><span class="ra-bi">%s</span><span><b>Practice test.</b> The same workspace you’ll use on real cases. Score your five questions and submit: you’ll see the expert’s scores straight away.</span></div>' % ic('target', 16)

def nova_p(answer=False):
    see = '<details class="ws-see"><summary>%sWhat Nova can see</summary><ul><li class="y">%sThe practice course: lessons, the quiz and its answer key</li><li class="n">%sThe expert review and scores used to mark you</li></ul></details>' % (ic('lock', 13), ck(10), ic('x', 10))
    head = '<div class="nova-card ws-nh">%s<div><b>Nova</b><small>In practice, Nova explains the content only. Spotting issues is part of what’s being assessed.</small></div></div>' % nova_av('sm')
    if answer:
        body = '''<a class="ws-back" href="PC-05-Nova.dc.html">%s<span>Back to lesson summary</span></a>
<div class="ws-msg me"><small>You · 14:22</small><p>What’s the difference between a fixed and a variable cost?</p></div>
<div class="ws-msg nv">%s<div><small>Nova · 14:22</small><p>A <b>fixed</b> cost stays the same each month whatever you sell, for example salaries or a software subscription. A <b>variable</b> cost moves with activity, for example raw materials or card-payment fees. Some costs, like electricity, have both parts.</p><p>This course covers the split in Lesson 1.2 and uses it again in Chapter 2.</p></div></div>''' % (ic('back', 14), nova_av('xs'))
    else:
        body = '''<section class="ws-ns"><span class="vd-k">This lesson in brief</span><ul><li>Explains operating expenses and how to keep an expense log (date, supplier, amount, category).</li><li>Asks learners to record each bill the week it’s paid.</li><li>Introduces the fixed / variable split used in Chapter 2.</li></ul></section>
<section class="ws-ns"><span class="vd-k">Ask about this course</span><div class="ws-sug"><a class="ds-chip" href="PC-06-NovaAnswer.dc.html">What’s the difference between fixed and variable costs?</a><a class="ds-chip" href="PC-06-NovaAnswer.dc.html">Summarise Chapter 2</a></div></section>'''
    return '<div class="ws-nova">%s%s<div class="ws-nb">%s</div><div class="ws-comp"><label class="ws-in"><input placeholder="Ask Nova about this lesson" aria-label="Ask Nova"><button type="button" aria-label="Send">%s</button></label><span class="ws-creio">%s<span>Free during the workspace assessment</span></span></div></div>' % (
        head, see, body, ic('send', 15), COIN('pcn', 16))

def prp(tab, inner):
    tabs = ''.join('<a class="%s" href="%s">%s</a>' % ('on' if k == tab else '', h, t) for k, t, h in [('r', 'My Review', 'PC-02-Video.dc.html'), ('n', 'Nova', 'PC-05-Nova.dc.html')])
    return '<aside class="ws-r" aria-label="Review panel"><nav class="ws-tabs" role="tablist">%s</nav><div class="ws-rb">%s</div></aside>' % (tabs, inner)

def pg(left, centre, right, over='', banner=BAN):
    h = relink(W.page(left, centre, right, pbar(), banner, over))
    return re.sub(r'<a class="ws-tb" href="#">.*?</a>', '', h)

S, Q1, D2 = W.S, W.Q1, W.D2
EVP = W.EV1
TOASTP = '<div class="vx-toast ws-toast">%s<span>Quiz 1 marked as reviewed · 4 of 6 reviewed</span><a class="ds-link sm" href="PC-04-Assessment.dc.html">Undo</a></div>' % ck(13)
PS = [
    ('video', pg(W.tree(D2, 2), W.c_video(), prp('r', W.review())), 'c'),
    ('reading', pg(W.tree({0}, 1), W.c_reading(1), prp('r', W.review())), 'c'),
    ('page2', pg(W.tree({0}, 1), W.c_reading(2), prp('r', W.review())), 'c'),
    ('quiz', pg(W.tree({0, 1, 2}, 3), W.c_quiz(), prp('r', W.review(scores=S(1, 3, 3, None, None), cur=3, sel='3', nxh='PC-17-LastQuestion.dc.html'))), 'c'),
    ('nova', pg(W.tree(D2, 2), W.c_video('06:32', 46, 2), prp('n', nova_p())), 'n'),
    ('novaa', pg(W.tree(D2, 2), W.c_video('06:32', 46, 2), prp('n', nova_p(True))), 'n'),
    ('low', pg(W.tree(D2, 2), W.c_video('06:32', 46, 2), prp('r', W.review(sel='1'))), 'r'),
    ('capture', pg(W.tree(D2, 2), W.c_video('06:32', 46, 2), prp('r', W.review(sel='1')), W.CAPTURE), 'r'),
    ('finding', pg(W.tree(D2, 2), W.c_video('06:32', 46, 2, True), prp('r', W.review(scores=Q1, sel='1', ev=EVP, finding=W.F1T, critical=True, nxh='PC-04-Assessment.dc.html'))), 'r'),
    ('marked', pg(W.tree({0, 1, 2, 3}, 3), W.c_quiz(), prp('r', W.review(scores=S(1, 3, 3, 3, None), cur=4)), TOASTP), 'c'),
    ('last', pg(W.tree({0, 1, 2, 3, 4}, 5), W.c_video22(), prp('r', W.review(scores=S(1, 3, 3, 3, 2), cur=4, sel='2', ev=W.EV22, finding=W.F5T, last=True))), 'r'),
]
PJS = SHELL_JS + '''var PK = %s, MP = %s;
class Component extends DCLogic {
  renderVals() {
    var p = this.props.p || 'video', v = {};
    PK.forEach(function (k) { v['p_'.concat(k)] = k === p; });
    var mp = this.props.mp || MP[p] || 'c';
    v.rootCls = 'ws-root ' + {c: 'mp-c', r: 'mp-r', n: 'mp-n', d: 'mp-d'}[mp]; v.tone = 'cb';
    ['c', 'r', 'n'].forEach(function (k) { v['m_'.concat(k)] = k === mp ? 'on' : ''; });
    shellVals(this, v);
    return v;
  }
}''' % (json.dumps([k for k, _, _ in PS]), json.dumps(dict((k, m) for k, _, m in PS)))
MTP = '<nav class="ws-mt pc" aria-label="Workspace">%s</nav>' % ''.join('<a class="{{m_%s}}" href="%s">%s<span>%s</span></a>' % (k, h, ic(i, 18), t) for k, t, i, h in [('c', 'Lesson', 'play', 'PC-02-Video.dc.html'), ('r', 'My Review', 'check', 'PC-09-FindingDone.dc.html'), ('n', 'Nova', 'nova', 'PC-05-Nova.dc.html')])
write('Practice.dc.html', doc('Validator · practice test workspace · shared source', BASE, '<div class="vf-root {{rootCls}}">%s%s</div>' % (''.join(
    '<sc-if value="{{p_%s}}" hint-placeholder-val="{{ %s }}">%s</sc-if>' % (k, 'true' if k == 'video' else 'false', h) for k, h, _ in PS), MTP), PJS, (1440, 900)))

# ================================================================ around the practice test
STAGES = [('Workspace walkthrough', '5 short videos · done', 'd'), ('Practice test', 'You are here · untimed', 'n'), ('Role Assessment', 'Timed · 60 min · counts', '')]
INTRO = '''<div class="ra-in pc-in"><ol class="wt-st ra-3">%s</ol>
<div class="pc-ih ob-in"><h1 class="vd-h1">Practise on a real-looking case</h1><p class="vd-sub">Review a short practice course in the real workspace. It isn’t timed and doesn’t count, and you’ll see how your review compares with an expert’s straight away.</p></div>
<div class="pc-g ob-in2"><div class="ra-facts">%s</div>
<section class="ds-card nova-card pc-nv">%s<div><b>Nova explains the content</b><small>Finding what’s wrong is what the practice test checks, so Nova won’t point issues out.</small></div></section></div>
<div class="ws-acts ob-in3">%s%s</div></div>''' % (
    ''.join('<li class="%s"><i>%s</i><div><b>%s</b><small>%s</small></div></li>' % ({'d': 'done', 'n': 'now', '': ''}[s], ck(12) if s == 'd' else (i + 1), a, b) for i, (a, b, s) in enumerate(STAGES)),
    ''.join('<div><b>%s</b><span>%s</span><small>%s</small></div>' % f for f in [('Subject', 'your role', 'Subject Matter Validator'), ('No timer', 'save and return', 'Come back any time'), ('No', 'it doesn’t count', 'Practice only'), ('Unlimited', 'retries', 'Try as often as you like')]),
    nova_av('lg'), ghost('Rewatch the walkthrough', '#', 'sm'), btn('Start practice test', 'PC-02-Video.dc.html'))

def psummary(blocked=False):
    h = W.summary(blocked)
    h = h.replace('Submit review', 'Submit practice test').replace('I confirm this review reflects course version v1.0.', 'I confirm this is my own review of the practice course.')
    h = h.replace('Once submitted, your review is read-only unless it’s reopened for re-review.', 'Once submitted, you’ll see instant feedback against the expert review.').replace('Read-only after you submit', 'Instant feedback after you submit')
    h = h.replace('Course v1.0', 'Practice course').replace('role score', 'course rating')
    return relink(h)

SUBMITTED = relink(W.out(W.emb('', W.TICK, True), '<span class="ds-tag green lg">%sSubmitted</span>' % ck(12), 'Practice test submitted',
    'Your feedback is ready. See how your scores and findings compare with an expert’s review of the same course.',
    '<div class="ra-sc2">%s<div class="ra-sci"><div><small>Practice course</small><b>Business costs</b></div><div><small>Findings</small><b>2 submitted</b></div><div><small>Counts?</small><b>No</b></div></div></div>' % ring(60, '12/20', 'course rating', 'pcs', 112),
    btn('See my feedback', 'PC-13-Feedback.dc.html'), '<a href="PC-01-Intro.dc.html">Back to the practice intro</a>'))

QN = [q for q, _ in W.ROLEQ['smv'][4]]
def feedback(diff=False):
    you = [3, 3, 3, 3, 2] if diff else [1, 3, 3, 3, 2]
    exp = [1, 3, 3, 3, 2]
    rows = ''.join('<tr><th scope="row"><span class="vd-k">Q%d</span>%s</th><td>%s</td><td>%s</td><td>%s</td></tr>' % (
        i + 1, QN[i], W.sc(you[i]), W.sc(exp[i]), tagv('Match', 'green') if you[i] == exp[i] else '<span class="ds-tag amber">Off by %d</span>' % abs(you[i] - exp[i])) for i in range(5))
    stats = [('Critical issue · 06:32 loan repayment', 'Not found' if diff else 'Found', not diff), ('Findings matched', '1 of 2 documented issues' if diff else '2 of 2 documented issues', not diff), ('Evidence quality', 'Clear reference and correction', True)]
    work = '''<section class="ds-card vd-card pc-wk"><div class="vd-ch"><h3>What to work on</h3></div><ul class="ws-nx">%s</ul></section>''' % ''.join('<li>%s<span>%s</span></li>' % (ic('help', 11), t) for t in [
        'Check every worked example and number against standard practice. The 06:32 loan treatment was the critical issue.', 'A score of 3 means “meets the standard”. Use 0–2 when learners would be taught something wrong.']) if diff else ''
    nm = sum(1 for a, b in zip(you, exp) if a == b)
    verdict = '<section class="ds-card pc-vd ob-in2 %s"><b>%d of 5</b><div><span>questions match the expert</span><small>%s</small></div></section>' % ('am' if diff else 'ok', nm, 'You missed the critical issue at 06:32. See the expert’s finding below.' if diff else 'Your scores and findings line up with the expert review.')
    expert = '<details class="pc-ex" open><summary>The expert’s finding for question 1</summary><p>%s</p></details>' % W.F1T if diff else ''
    return '''<div class="ws-rep"><div class="ra-hrow ob-in"><div><h1 class="vd-h1">Practice feedback</h1><p class="vd-sub">Practice course · Subject Matter · doesn’t count toward qualification</p></div>%s</div>%s
<div class="pc-fg ob-in2"><section class="ds-card vd-card"><table class="ra-tb pc-tb"><thead><tr><th>Question</th><th>You</th><th>Expert</th><th>Result</th></tr></thead><tbody>%s</tbody></table>%s</section>
<section class="ds-card vd-card pc-st"><ul>%s</ul></section></div>%s
<section class="ds-card pc-next ob-in3">%s<div><b>Next: the Role Assessment</b><small>60 minutes, nine question formats. Once you begin, the timer can’t be paused and you can’t leave until you submit.</small></div></section>
<div class="ws-acts ob-in4">%s%s</div></div>''' % (
        '<span class="ds-tag amber lg">Some differences</span>' if diff else '<span class="ds-tag green lg">%sClose to the expert</span>' % ck(12), verdict, rows, expert,
        ''.join('<li class="%s"><small>%s</small><b>%s%s</b></li>' % ('' if ok else 'x', a, ck(10) if ok else ic('x', 10), b) for a, b, ok in stats), work, chip_ic('quiz'),
        ghost('Try the practice again', 'PC-01-Intro.dc.html', 'sm'), btn('Continue to Role Assessment', '#'))

CS = [('intro', INTRO), ('summary', psummary()), ('blocked', psummary(True)), ('submitted', SUBMITTED), ('feedback', feedback()), ('diff', feedback(True))]
CJS = SHELL_JS + '''var CS = %s;
class Component extends DCLogic {
  renderVals() {
    var c = this.props.c || 'intro', v = {};
    CS.forEach(function (k) { v['c_'.concat(k)] = k === c; });
    v.tone = {submitted: 'ok', feedback: 'ok', diff: 'am', blocked: 'am'}[c] || 'cb'; v.rootCls = 'v-app';
    shellVals(this, v);
    return v;
  }
}''' % json.dumps([k for k, _ in CS])
PROG = '<span class="vo-bp" aria-label="Workspace assessment">%s</span>' % ''.join('<i class="%s"></i>' % c for c in ['d', 'n', ''])
write('PracticeCase.dc.html', doc('Validator · practice test pages · shared source', BASE.replace('.vf-main:has(.ra-scrim){isolation:auto}', ''), W.nofocusask('Workspace assessment', 'Step 2 of 3 · practice test', '', ''.join(
    '<sc-if value="{{c_%s}}" hint-placeholder-val="{{ %s }}">%s</sc-if>' % (k, 'true' if k == 'intro' else 'false', h) for k, h in CS), PROG, 'D-02-Qualifying.dc.html'), CJS, (1440, 1000)))

B = [('PC-01-Intro', 'Practice test · intro', {'c': 'intro'}), ('PC-02-Video', 'Practice · video lesson', {'p': 'video'}), ('PC-03-Reading', 'Practice · reading lesson', {'p': 'reading'}),
     ('PC-18-ReadingPage2', 'Practice · reading, page 2', {'p': 'page2'}), ('PC-04-Assessment', 'Practice · quiz with the answer key', {'p': 'quiz'}), ('PC-16-MarkedReviewed', 'Practice · item marked as reviewed', {'p': 'marked'}),
     ('PC-05-Nova', 'Practice · Nova explains only', {'p': 'nova'}), ('PC-06-NovaAnswer', 'Practice · Nova answer', {'p': 'novaa'}),
     ('PC-07-ScoreLow', 'Practice · low score, evidence required', {'p': 'low'}), ('PC-08-Capture', 'Practice · capture evidence', {'p': 'capture'}),
     ('PC-09-FindingDone', 'Practice · finding attached', {'p': 'finding'}), ('PC-17-LastQuestion', 'Practice · last question scored', {'p': 'last'}),
     ('PC-10-Summary', 'Practice · review summary', {'c': 'summary'}), ('PC-11-SummaryBlocked', 'Practice · summary, items missing', {'c': 'blocked'}),
     ('PC-12-Submitted', 'Practice test submitted', {'c': 'submitted'}), ('PC-13-Feedback', 'Practice feedback · close to the expert', {'c': 'feedback'}),
     ('PC-14-FeedbackDifferences', 'Practice feedback · some differences', {'c': 'diff'})]
H = json.load(open(os.path.join(HERE, 'vb8b_h.json'))) if os.path.exists(os.path.join(HERE, 'vb8b_h.json')) else {}
for code_, title, props in B:
    target = 'Practice' if 'p' in props else 'PracticeCase'
    write(code_ + '.dc.html', wrapper(title + ' · Desktop', target, props, 1440, H.get(code_ + '.dc.html', 900 if 'p' in props else 1000)))
    write(code_ + '-Mobile.dc.html', wrapper(title + ' · Mobile', target, props, 390, H.get(code_ + '-Mobile.dc.html', 1400)))
json.dump([[c, t, p] for c, t, p in B], open(os.path.join(HERE, 'vb8b_boards.json'), 'w'))
print('ok', len(B), 'boards')
