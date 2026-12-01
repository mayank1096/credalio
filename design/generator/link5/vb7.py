"""Link 5 · Batch 7: validation workspace (WS-*), Link 5B canvas.

Workspace.dc.html  prop w (+ mp = mobile pane c|r|n|d) — the three-pane workspace: review items, the lesson, and the
                   My Review / Nova / Discuss panel. Video, reading, quiz, low score, capture dialog, finding attached,
                   Nova summary + answer, Team / Clarification / Case chat, EV + AV variants, re-review (+ compare),
                   course update, session expired, paused, marked reviewed, last question, reading page 2.
Case.dc.html       prop c — focus pages around the workspace: summary (+ blocked), submitted, report waiting, report,
                   Case Lead summary (+ release dialog), re-review summary, finalized, evidence vault (+ empty).
Client content: WS-* boards (Financial Management for Small Business Owners, VAL-2026-0084).
"""
import json, os, sys
os.environ['V5_CANVAS'] = '5b'
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.environ['V5_NOWRITE'] = '1'
import vb4
del os.environ['V5_NOWRITE']
from v5kit import *
import v5kit

BASE = vb4.BASE + open(os.path.join(HERE, 'vb5.css')).read() + open(os.path.join(HERE, 'vb6.css')).read() + open(os.path.join(HERE, 'vb7.css')).read()
BASE = BASE.replace('.vf-root:has(.vo-wrap) .vf-main,.vf-root:has(.vo-qwrap) .vf-main{max-width:1240px}', '').replace('.ds-opt.on:not(.ok) .vo-cbx', '.ds-opt.on .vo-cbx')
TICK, tagv = vb4.TICK, vb4.tagv
COURSE = 'Financial Management for Small Business Owners'
CAM = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 8h3l2-3h6l2 3h3v11H4z"></path><circle cx="12" cy="13" r="3.5"></circle></svg>'
EYE = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"></path><circle cx="12" cy="12" r="3"></circle></svg>'
def nofocusask(title, *a):
    h = focus(title, *a)
    return h.replace('<sc-if value="{{o_ask}}" hint-placeholder-val="{{ false }}"><div class="v-ov v-ov-ask">%s</div></sc-if>' % v5kit.ASK.replace('{{ctx}}', title), '')

# ================================================================ data
ROLEQ = {'smv': ('SMV', 'Subject quality', 'Subject quality review', 'Accuracy and relevance of the subject content',
                 [('Is the content accurate?', 'Factual and technical correctness'), ('Is the subject sufficiently covered?', 'Appropriate depth and completeness'),
                  ('Is the information relevant and current?', 'Up-to-date, relevant practice'), ('Are examples and applications correct?', 'Accuracy of demonstrations and practical examples'),
                  ('Does the content avoid serious subject errors?', 'Unsafe, misleading or materially incorrect content')]),
         'ev': ('EV', 'Educational quality', 'Educational quality review', 'How effectively the course supports learning',
                [('Are the learning outcomes clear?', 'Outcomes are specific and measurable'), ('Are the lessons well structured?', 'Logical order and pacing'),
                 ('Are explanations easy to follow?', 'Clear language and examples'), ('Are learning activities effective?', 'Learners can practise and apply knowledge'),
                 ('Can learners follow the progression?', 'Each step builds on the last')]),
         'av': ('AV', 'Assessment quality', 'Assessment quality review', 'Whether assessments measure the intended learning',
                [('Do assessments match learning outcomes?', 'Questions map to stated outcomes'), ('Are questions and answers correct?', 'Question accuracy and answer validity'),
                 ('Are questions clear and appropriate?', 'Wording, level and fairness'), ('Is the scoring or marking clear?', 'Marks, pass mark and rubric'),
                 ('Do assessments demonstrate learning?', 'Evidence of real competence')])}
SCALE = [('4', 'Excellent'), ('3', 'Meets standard'), ('2', 'Needs improvement'), ('1', 'Major issues'), ('0', 'Does not meet')]
ITEMS = {'smv': [('Chapter 1 · Understanding business costs', [('1.1 What is a business cost?', 'play', 'Video'), ('1.2 Fixed vs variable costs', 'file', 'Reading'), ('1.3 Tracking expenses', 'play', 'Video'), ('Quiz 1 · 5 questions', 'quiz', 'Quiz')]),
                 ('Chapter 2 · Cash-flow basics', [('2.1 Cash in vs cash out', 'file', 'Reading'), ('2.2 Forecasting three months', 'play', 'Video')])]}
OTHER = [('Practice task · cash-flow table', 'Task'), ('Final assessment · 10 questions', 'Assessment')]
FLAT = [x for _, xs in ITEMS['smv'] for x in xs]

# ---------------------------------------------------------------- left: review items
def tree(done, cur, scope=None, role='smv'):
    """done: set of item indexes reviewed; cur: current index; scope: dict index -> (tag, tone) for course-update mode."""
    n = len(FLAT)
    rows, k = '', 0
    for ch, xs in ITEMS['smv']:
        rows += '<li class="ws-ch"><span>%s</span></li>' % ch
        for t, icn, kind in xs:
            st = 'd' if k in done else ('c' if k == cur else '')
            mark = ck(10) if k in done else ''
            tagh = ('<span class="ws-sc %s">%s</span>' % (scope[k][1], scope[k][0])) if scope and k in scope else ''
            rows += '<li><a class="ws-it %s" href="%s"%s><i class="ws-st">%s</i><span class="ws-itx"><b>%s</b><small>%s%s%s</small></span></a></li>' % (
                st, '#', ' aria-current="true"' if k == cur else '', mark, t, ic(icn, 12), kind, tagh)
            k += 1
    other = ''.join('<li><span class="ws-it io"><i class="ws-st">%s</i><span class="ws-itx"><b>%s</b><small>%s · view only%s</small></span></span></li>' % (
        EYE, t, kind, ('<span class="ws-sc %s">%s</span>' % (scope[100 + i][1], scope[100 + i][0])) if scope and (100 + i) in scope else '') for i, (t, kind) in enumerate(OTHER))
    rl = {'smv': 'SMV', 'ev': 'EV', 'av': 'AV'}[role]
    return '''<aside class="ws-l" aria-label="Review items"><div class="ws-lh"><span class="vd-k">My review items · %s %s</span><div class="ws-lp"><b>%d of %d</b><small>reviewed</small><a class="ds-link sm ws-lm" href="#">All items</a></div><div class="ws-bar"><i style="width: %d%%"></i></div></div>
<ol class="ws-tree">%s<li class="ws-ch"><span>Other content · inspect only</span></li>%s</ol></aside>''' % (
        rl, tip('You can open anything in this course, but you only score your own role’s questions.'), len(done), n, round(len(done) * 100 / n), rows, other)

# ---------------------------------------------------------------- centre: the lesson
TRANS = [('05:58', 'Every business has costs that keep it running: rent, salaries, utilities, software subscriptions.'),
         ('06:15', 'We call these operating expenses, and we record them every month so we can see what it costs to stay open.'),
         ('06:32', 'Your monthly loan repayment is another operating expense, so you’ll record the full amount here too.'),
         ('06:51', 'Next, let’s split operating expenses into fixed costs and variable costs.'),
         ('07:08', 'Open the expense log template. You’ll see four columns: date, supplier, amount and category.'),
         ('07:26', 'Each time you pay a bill, add a row the same week. Waiting until month-end is how receipts go missing.')]

def chead(crumb, title, lo, tools=''):
    return '<div class="ws-ch2"><div><span class="vd-k">%s</span><h1 class="ws-h1">%s</h1></div>%s</div><p class="ws-lo"><span class="ds-tag line">%s</span>%s</p>' % (crumb, title, tools, lo[0], lo[1])

def tools(kind='video'):
    cap = {'video': 'Capture evidence', 'reading': 'Highlight &amp; capture', 'quiz': 'Capture question'}[kind]
    return '<div class="ws-tools"><a class="ws-tb pr" href="WS-05-Capture.dc.html">%s<span>%s</span></a><a class="ws-tb" href="WS-10-Creator.dc.html">%s<span>Ask creator</span></a><a class="ws-tb" href="WS-09-Team.dc.html">%s<span>Ask team</span></a></div>' % (CAM, cap, ic('chat', 15), ic('users', 15))

def gate(pct, ok=False, label=None, nxt='Next item'):
    ok = ok or pct >= 90
    lab = label or ('Watch at least 90%% to mark as reviewed · %d%% watched' % pct)
    btn_ = '<a class="ds-ghost sm ws-mr" href="WS-27-MarkedReviewed.dc.html">%sMark as reviewed</a>' % ck(12) if ok else '<span class="ds-ghost sm ws-mr dis" aria-disabled="true">%sMark as reviewed</span>' % ck(12)
    return '<div class="ws-gate"><a class="ws-nv" href="#">%s<span>Previous item</span></a><div class="ws-gm"><div class="ws-gb"><i style="width: %d%%"></i><b style="left: 90%%"></b></div><small>%s</small></div>%s<a class="ws-nv nx" href="#"><span>%s</span>%s</a></div>' % (
        ic('back', 14), pct, lab, btn_, nxt, ic('arrowr', 14))

SL_V10 = [('Rent', '$900', ''), ('Salaries', '$2,400', ''), ('Loan repayment', '$1,250', 'hl'), ('Total', '$4,550', 't')]
SL_V11 = [('Rent', '$900', ''), ('Salaries', '$2,400', ''), ('Loan interest', '$250', 'ok'), ('Total', '$3,550', 't')]
SL_22 = [('Cash in · January', '$7,800', ''), ('Cash out · January', '$6,450', ''), ('February and March', 'not shown', 'hl'), ('Closing balance', '?', 't')]
def video(at='04:10', pct=30, cur=1, captured=False, rows=None, stitle='Operating expenses · March', case='VAL-2026-0084', dur='14:20'):
    rows = rows or SL_V10
    slide = '<div class="ws-slide"><span>%s</span><ul>%s</ul></div>' % (stitle, ''.join('<li class="%s"><i>%s</i><b>%s</b></li>' % (c, a, b) for a, b, c in rows))
    return '''<div class="ws-vid"><div class="ws-frame"><span class="ws-wm" aria-hidden="true">%s · VR-2291 · Session 4F2 · watermarked</span>%s<span class="ws-prot">%sProtected</span>
<div class="ws-ctl"><button type="button" class="vl-play" aria-label="Play">%s</button><span class="vl-t">%s / %s</span><div class="vl-prog ws-pg"><i style="width: %d%%"></i><b style="left: %d%%"></b>%s</div><span class="vl-cc">CC</span><span class="vl-cc">1×</span></div></div></div>''' % (
        case, slide, ic('lock', 11), vb4.PLAY, at, dur, pct, pct, '<em class="ws-mk" style="left: 45.6%" title="Captured · 06:32"></em>' if captured else '')

def transcript(cur=2):
    return '<section class="ds-card ws-tr"><div class="vd-ch"><h3>Transcript</h3><span class="vd-k">Synced to the video · view only</span></div><div class="vo-trl">%s</div></section>' % ''.join(
        '<p class="%s"><span>%s</span>%s</p>' % ('n' if i == cur else '', a, b) for i, (a, b) in enumerate(TRANS))

TRANS22 = [('03:40', 'Now let’s put the three months side by side.'), ('04:05', 'Start with the cash you expect to come in each month.'),
           ('04:20', 'I’ll show January here. You can work out February and March the same way.'), ('04:52', 'Then subtract the cash going out to see your closing balance.')]
def c_video22():
    return chead('Chapter 2 · Lesson 2.2 · Video · 11:05', 'Forecasting three months', ('LO3', 'Build a simple three-month cash-flow forecast.'), tools('video')) + \
        video('10:12', 92, 2, False, SL_22, 'Cash-flow forecast · Q1', dur='11:05') + gate(92) + \
        '<section class="ds-card ws-tr"><div class="vd-ch"><h3>Transcript</h3><span class="vd-k">Synced to the video · view only</span></div><div class="vo-trl">%s</div></section>' % ''.join(
            '<p class="%s"><span>%s</span>%s</p>' % ('n' if i == 2 else '', a, b) for i, (a, b) in enumerate(TRANS22))

def c_video(at='04:10', pct=30, cur=1, captured=False, case='VAL-2026-0084'):
    return chead('Chapter 1 · Lesson 1.3 · Video · 14:20', 'Tracking business expenses', ('LO2', 'Record business expenses correctly and consistently.'), tools('video')) + video(at, pct, cur, captured, case=case) + gate(pct) + transcript(cur) + \
        '<section class="ds-card ws-res"><div class="vd-ch"><h3>Lesson resources</h3></div><ul><li>%s<div><b>Expense log template.xlsx</b><small>View only · 24 KB</small></div></li><li>%s<div><b>Worked example · March expenses</b><small>In the video at 08:30</small></div></li></ul></section>' % (chip_ic('file'), chip_ic('play'))

READ1 = '''<article class="ws-doc"><span class="vd-k">Reading · 1,050 words · page %s of 2</span>%s</article>'''
P1 = '''<h2>Fixed vs variable costs</h2><p>Every cost your business pays falls into one of two groups. <b>Fixed costs</b> stay the same from month to month, however much you sell. <b>Variable costs</b> rise and fall with your activity: the more you make or sell, the more you spend.</p>
<p>Knowing which is which matters for two reasons. Fixed costs are what you must cover even in a quiet month, so they set the minimum your business needs to earn. Variable costs tell you how much each extra sale really costs you, which affects your prices.</p>
<h3>Fixed costs</h3><p>Fixed costs are commitments. You agree to them in advance and they arrive whether or not you have customers that month: salaries for permanent staff, insurance premiums, software subscriptions and equipment leases.</p>
<p><mark%s>Rent is a variable cost because your landlord can raise it when the lease is renewed.</mark></p>
<h3>Variable costs</h3><p>Variable costs depend on what you produce or sell. A bakery that sells twice as many loaves buys twice as much flour. Raw materials, packaging, delivery charges, card-payment fees and sales commission are all variable.</p>
<table class="ws-tbl"><thead><tr><th>Cost</th><th>Type</th><th>Why</th></tr></thead><tbody><tr><td>Staff salaries</td><td>Fixed</td><td>Paid monthly regardless of sales</td></tr><tr><td>Flour and sugar</td><td>Variable</td><td>Rises with every batch baked</td></tr><tr><td>Card-payment fees</td><td>Variable</td><td>A percentage of each sale</td></tr><tr><td>Accounting software</td><td>Fixed</td><td>Same subscription each month</td></tr></tbody></table>
<div class="ws-key"><span class="vd-k">Key takeaway</span><p>Fixed costs set the floor your business must earn every month. Variable costs tell you what each extra sale costs.</p></div>'''
P2 = '''<h2>Why the split matters for your forecast</h2><p>In Chapter 2 you’ll build a three-month cash-flow forecast. Fixed costs go in every month at the same amount. Variable costs move with your sales estimate, so if you expect a busy month, your variable costs rise with it.</p>
<p>Getting the split wrong is one of the most common forecasting mistakes. If a variable cost is treated as fixed, your forecast will look too pessimistic in quiet months and too optimistic in busy ones.</p>
<div class="ws-key"><span class="vd-k">Check your understanding</span><p>Sort these into fixed or variable: shop insurance, packaging, a delivery van lease, sales commission and the website hosting fee.</p><p class="ws-ans"><b>Answers</b> Fixed: shop insurance, van lease, website hosting · Variable: packaging, sales commission</p></div>'''
def c_reading(page=1):
    pg = 'Page 1 of 2' if page == 1 else 'Page 2 of 2'
    g = gate(50 if page == 1 else 100, page == 2, 'Read both pages to mark as reviewed · page 1 of 2' if page == 1 else 'You’ve read every page')
    pager = '<div class="ws-pgr">%s<span>%s</span>%s</div>' % (ghost('Previous page', '#', 'xs') if page == 2 else '<span></span>', pg, ghost('Next page', 'WS-31-ReadingPage2.dc.html', 'xs') if page == 1 else '<span></span>')
    return chead('Chapter 1 · Lesson 1.2 · Reading · 7 min read', 'Fixed vs variable costs', ('LO1', 'Distinguish fixed and variable business costs.'), tools('reading')) + \
        (READ1 % (page, (P1 % ' class="ws-hl"') if page == 1 else P2)) + pager + g

QZ = [('Define a fixed cost', 'MCQ'), ('Which of these is variable?', 'MCQ'), ('Rent is a fixed cost', 'True / false'), ('Loan repayment: which part is an expense?', 'MCQ'), ('Sort six costs into fixed or variable', 'Drag and drop')]
def c_quiz():
    opts = [('A', '$1,000', ''), ('B', '$250', ''), ('C', '$1,250', 'key'), ('D', '$0: repayments are never expenses', '')]
    return chead('Chapter 1 · Quiz 1 · Question 4 of 5 · measures LO2', 'Quiz 1 · Understanding business costs', ('Validator view', 'The creator’s answer key is visible to you, never to learners.'), tools('quiz')) + '''
<section class="ds-card ws-qz"><span class="vd-k">Question 4 · Multiple choice · 1 mark</span><p class="ws-qq">Your monthly loan repayment is $1,250: $1,000 principal and $250 interest. Which amount do you record as an expense?</p>
<ul class="ws-qo">%s</ul><div class="ws-fbk"><span class="vd-k">Feedback learners see</span><p>“The whole repayment is a cost of running the business, so all of it is an expense.”</p></div>
<div class="ws-qn">%s<span>Question 4 of 5</span>%s</div></section>
<div class="ws-two"><section class="ds-card vd-card"><div class="vd-ch"><h3>Questions in Quiz 1</h3></div><ol class="ws-ql">%s</ol></section>
<section class="ds-card vd-card"><div class="vd-ch"><h3>Marking</h3></div><dl class="ra-kv ws-kv"><div><dt>Marks</dt><dd>1 per question · 5 total</dd></div><div><dt>Pass mark</dt><dd>4 of 5</dd></div><div><dt>Attempts</dt><dd>2</dd></div><div><dt>Outcomes measured</dt><dd>LO1 · LO2</dd></div></dl></section></div>''' % (
        ''.join('<li class="%s"><b>%s</b><span>%s</span>%s</li>' % (k, a, t, '<span class="ws-key2">%sCreator’s answer key</span>' % ck(10) if k else '') for a, t, k in opts),
        ghost('Previous question', '#', 'xs'), ghost('Next question', '#', 'xs'),
        ''.join('<li class="%s"><i>%d</i><span>%s</span><small>%s</small></li>' % ('c' if i == 3 else '', i + 1, t, k) for i, (t, k) in enumerate(QZ))) + gate(60, True, 'Every question opened · ready to mark as reviewed')

def c_compare():
    return chead('Re-review · question 1 · Lesson 1.3 · 06:32', 'Compare v1.0 with v1.1', ('Changed', 'Segment 06:20–07:10 was re-recorded.'), '') + '''
<div class="ws-cmp"><section class="o"><span class="vd-k">v1.0 · your finding</span><p>“Your monthly loan repayment is another operating expense, so you’ll record the full amount here too.”</p><small>Scored 1 · critical</small></section>
<section class="n"><span class="vd-k">v1.1 · corrected</span><p>“Only the interest part of your loan repayment is an expense. The principal reduces what you owe, so it isn’t recorded here.”</p><small>Creator: re-recorded 06:20–07:10 and fixed the worked example</small></section></div>
<section class="ds-card vd-card ws-wx"><div class="vd-ch"><h3>Worked example · v1.1</h3><span class="ds-tag blue">Recalculated</span></div><ul class="rt-tab"><li><span>Rent</span><b>$900</b></li><li><span>Salaries</span><b>$2,400</b></li><li class="ch"><span>Loan interest</span><b>$250</b></li><li class="t"><span>Total operating expenses</span><b>$3,550 <s>$4,550</s></b></li></ul></section>''' + video('06:32', 46, 2, False, SL_V11, 'Operating expenses · March · v1.1')

# ---------------------------------------------------------------- right: My Review / Nova / Discuss
def qstrip(role, scores, cur):
    return '<ol class="ws-qs">%s</ol>' % ''.join('<li class="%s"><a href="#" aria-label="Question %d">%s</a></li>' % (
        ('c ' if i == cur else '') + ('s' if scores[i] is not None else ''), i + 1, ('%d' % scores[i]) if scores[i] is not None else 'Q%d' % (i + 1)) for i in range(5))

def review(role='smv', scores=(None,) * 5, cur=0, sel=None, ev=None, finding='', critical=False, last=False, ro=False, nxh='#'):
    C, short, title, sub, QS = ROLEQ[role]
    q, chk = QS[cur]
    done = sum(1 for s in scores if s is not None)
    total = sum(s for s in scores if s is not None)
    low = sel is not None and int(sel) <= 2
    scale = ''.join('<span class="ws-sv%s" role="radio" aria-checked="%s" tabindex="0" title="%s"><b>%s</b><span>%s</span></span>' % (' on' if sel == k else '', 'true' if sel == k else 'false', t, k, t) for k, t in SCALE)
    evh = ('<div class="ws-evc"><span class="ws-evt">%s</span><div><b>%s</b><small>%s</small></div><a class="ds-link sm" href="WS-05-Capture.dc.html">Change</a></div>' % (ev[0], ev[1], ev[2])) if ev else \
        '<a class="ws-add%s" href="WS-05-Capture.dc.html">%s<span>Capture &amp; attach evidence</span></a>' % (' req' if low else '', ic('plus', 14))
    lab = lambda t: '<span class="ws-fl">%s%s</span>' % (t, ' <em>Required</em>' if low else ' <small>Optional</small>')
    need = '<p class="ws-need">%sScores of <span class="ws-nw">0–2</span> need evidence and a correction.</p>' % ic('help', 14) if (low and not ev) else ''
    nxt = btn('Save &amp; view summary', 'WS-11-Summary.dc.html', 'sm2') if last else btn('Save &amp; next question', nxh, 'sm2')
    if ro or (low and not ev): nxt = '<span class="ds-btn sm2 ev-dis" aria-disabled="true"><span>Save &amp; next question</span></span>'
    return '''<div class="ws-rv"><div class="ws-rh"><div><b>%s</b><small>%s %s</small></div><span class="ws-cnt">%d/5 scored</span></div>%s
<section class="ws-q"><span class="vd-k">Question&nbsp;%d of&nbsp;5 · %s-0%d</span><h2>%s</h2><p class="ws-chk">Checks: %s</p>
<div class="ws-scale" role="radiogroup" aria-label="Score">%s</div>%s
%s%s
%s<textarea class="ds-in ws-fd" rows="3" placeholder="Describe the issue, where it is and the correction you recommend" aria-label="Finding">%s</textarea>
<span class="ds-opt ws-crit%s" role="checkbox" aria-checked="%s" tabindex="0"><span class="vo-cbx">%s</span><span>Critical issue <small>Blocks approval until resolved</small></span></span></section>
<div class="ws-rf"><div class="ws-ra">%s%s</div><p class="ws-rs"><span>Role score <b>%d / 20</b></span><span>Draft saved 14:20</span><a class="ds-link sm" href="WS-11-Summary.dc.html">View summary</a></p></div></div>''' % (
        title, sub, tip('Scores stay hidden from the other validators until coordination.'), done, qstrip(role, scores, cur), cur + 1, C, cur + 1, q, chk, scale, need,
        lab('Evidence'), evh, lab('Finding and recommended correction'), finding, ' on' if critical else '', 'true' if critical else 'false', ck(11),
        '<a class="ds-link sm ws-pq" href="#">Previous question</a>' if cur else '<span></span>', nxt, total)

def nova(answer=False):
    see = '<details class="ws-see"><summary>%sWhat Nova can see</summary><ul><li class="y">%sThis course (v1.0): lessons, transcripts, readings, quizzes and answer keys</li><li class="n">%sOther validators’ scores and notes, other cases, the creator’s private files</li></ul><small>Case-bound · never used to train general AI models</small></details>' % (ic('lock', 13), ck(10), ic('x', 10))
    head = '<div class="nova-card ws-nh">%s<div><b>Nova</b><small>Explains the content and points to where things are. Never scores: you decide.</small></div></div>' % nova_av('sm')
    if answer:
        body = '''<a class="ws-back" href="WS-07-Nova.dc.html">%s<span>Back to lesson summary</span></a>
<div class="ws-msg me"><small>You · 14:22</small><p>Is the whole loan repayment an operating expense?</p></div>
<div class="ws-msg nv">%s<div><small>Nova · 14:22</small><p>Under standard accounting treatment, no. Only the <b>interest</b> ($250) is an expense. The <b>principal</b> ($1,000) reduces the loan balance and isn’t recorded as an expense.</p><p>The lesson says the opposite at <a class="ws-ts" href="WS-04-ScoreLow.dc.html">06:32</a>. Whether that’s a finding, and how serious, is your call.</p></div></div>''' % (ic('back', 14), nova_av('xs'))
    else:
        body = '''<section class="ws-ns"><span class="vd-k">This lesson in brief</span><ul><li>Explains operating expenses and how to keep an expense log (date, supplier, amount, category).</li><li>Asks learners to record each bill the week it’s paid.</li><li>Introduces the fixed / variable split used in Chapter 2.</li></ul></section>
<section class="ws-ns"><span class="vd-k">Worth checking · 2</span>
<div class="ws-wc"><p><a class="ws-ts" href="WS-04-ScoreLow.dc.html">06:32</a> records the whole loan repayment as an expense. Check it against standard accounting treatment.</p><div>%s<button type="button" class="ws-dis">Dismiss</button></div></div>
<div class="ws-wc"><p>Lesson 1.2 says rent is a variable cost.</p><div>%s<button type="button" class="ws-dis">Dismiss</button></div></div></section>
<section class="ws-ns"><span class="vd-k">Ask about this course</span><div class="ws-sug"><a class="ds-chip" href="WS-08-NovaAnswer.dc.html">Is the whole loan repayment an expense?</a><a class="ds-chip" href="WS-08-NovaAnswer.dc.html">Which lessons cover LO2?</a></div></section>''' % (
            ghost('Use as draft finding', 'WS-06-FindingDone.dc.html', 'xs'), ghost('Use as draft finding', '#', 'xs'))
    return '''<div class="ws-nova">%s%s<div class="ws-nb">%s</div><div class="ws-comp"><label class="ws-in"><input placeholder="Ask Nova about this lesson" aria-label="Ask Nova"><button type="button" aria-label="Send">%s</button></label><span class="ws-creio">%s<span>Free case allowance · {{creioN}} Creio left</span></span></div></div>''' % (
        head, see, body, ic('send', 15), COIN('wsn', 16))

TEAM = [('Femi Adeyemi', M1, 'AV', '09:15', 'Quiz 1 Q4’s key says C. Can the SMV confirm the correct treatment?', False),
        ('Ada Ononuju', ME, 'SMV · you', '09:40', 'Only the interest ($250) is an expense, so B is correct. Lesson 1.3 at 06:32 teaches it wrongly too.', True),
        ('Grace Bello', F1, 'EV · Case Lead', '09:52', 'Thanks. Shall we meet before we submit?', False)]
def discuss(ch='team'):
    seg = ''.join('<a class="%s" href="%s">%s</a>' % ('on' if k == ch else '', h, t) for k, t, h in [('team', 'Team', 'WS-09-Team.dc.html'), ('clar', 'Clarification', 'WS-10-Creator.dc.html'), ('chat', 'Case chat', 'WS-29-CaseChat.dc.html')])
    if ch == 'team':
        note = '<p class="ws-dn">%s<span><b>Validators only.</b> Never visible to the creator.</span>%s</p>' % (ic('lock', 14), tip('Discuss the content freely, but don’t share scores until coordination.'))
        extra = '<div class="ws-meet"><div><b>Need to talk it through?</b><small>A video link is created automatically</small></div>%s</div>' % ghost('Schedule meeting', '#', 'xs')
        msgs = ''.join('<div class="ws-m%s"><img class="ws-av" src="%s" alt=""><div><small><b>%s</b> · %s · %s</small><p>%s</p></div></div>' % (' me' if me else '', a, n, r, t, m) for n, a, r, t, m, me in TEAM)
        ph = 'Message the team, or link a lesson or question'
    elif ch == 'clar':
        note = '<p class="ws-dn cr">%s<span><b>Visible to the creator.</b> Formal questions linked to a lesson.</span>%s</p>' % (EYE, tip('The creator’s answer is kept with the case record.'))
        extra = ''
        msgs = '''<div class="ws-thr"><span class="ds-tag line">Re: Lesson 1.3 · 06:32</span>
<div class="ws-m me"><img class="ws-av" src="%s" alt=""><div><small><b>Ada Ononuju</b> · SMV · 20 Nov · 16:10</small><p>Could you confirm the loan in the worked example: is the $1,000 principal meant to be shown as an expense?</p></div></div>
<div class="ws-m"><span class="ws-av cr">MO</span><div><small><b>Musa Okoro</b> · Course creator · 21 Nov · 10:42</small><p>Good catch. I’ll correct it when you send the report.</p></div></div></div>''' % ME
        ph = 'Ask the creator a question about this lesson'
    else:
        note = '<p class="ws-dn cr">%s<span><b>Visible to the creator and the whole team.</b> For general updates, not findings or scores.</span></p>' % ic('chat', 14)
        extra = ''
        msgs = '''<div class="ws-m"><img class="ws-av" src="%s" alt=""><div><small><b>Grace Bello</b> · EV · Case Lead · 20 Nov · 09:05</small><p>Hi, all three reviews are under way. We’ll be in touch through Clarification if we need anything specific.</p></div></div>
<div class="ws-m"><span class="ws-av cr">MO</span><div><small><b>Musa Okoro</b> · Course creator · 20 Nov · 11:30</small><p>Thanks! I’m available this week if a call helps.</p></div></div>''' % F1
        ph = 'Message the creator and the team'
    return '<div class="ws-dsc"><div class="ws-seg" role="tablist">%s</div>%s%s<div class="ws-ms">%s</div><div class="ws-comp"><label class="ws-in"><input placeholder="%s" aria-label="Message"><button type="button" aria-label="Send">%s</button></label></div></div>' % (seg, note, extra, msgs, ph, ic('send', 15))

def rereview(compare=False):
    if compare:
        return '''<div class="ws-rv"><div class="ws-rh"><div><b>Re-review · question 1</b><small>Is the content accurate?</small></div><span class="ws-cnt">1 of 2</span></div>
<section class="ws-q"><span class="vd-k">Your v1.0 score: 1 · critical</span><h2>Is your finding resolved?</h2>
<div class="ws-res3" role="radiogroup"><span class="on" role="radio" aria-checked="true" tabindex="0">%sResolved</span><span role="radio" aria-checked="false" tabindex="0">Partly resolved</span><span role="radio" aria-checked="false" tabindex="0">Not resolved</span></div>
<span class="ws-fl">New score for v1.1</span><div class="ws-scale" role="radiogroup">%s</div>
<span class="ws-fl">Note <small>Optional</small></span><textarea class="ds-in ws-fd" rows="2" aria-label="Note">Correct treatment now taught and the example recalculated.</textarea></section>
<div class="ws-rf"><div class="ws-ra">%s%s</div></div></div>''' % (ck(11), ''.join('<span class="ws-sv%s" role="radio" aria-checked="%s" tabindex="0"><b>%s</b><span>%s</span></span>' % (' on' if k == '4' else '', 'true' if k == '4' else 'false', k, t) for k, t in SCALE),
            ghost('Back', 'WS-20-ReReview.dc.html', 'sm'), btn('Save &amp; next', 'WS-22-ReSubmit.dc.html', 'sm2'))
    rows = [('1', 'Is the content accurate?', 'Re-recorded 06:20–07:10 and fixed the worked example: interest $250 is the expense; principal reduces the loan.'),
            ('5', 'Does the content avoid serious subject errors?', 'Added a worked three-month example in Lesson 2.2.')]
    return '''<div class="ws-rv"><div class="ws-rh"><div><b>Re-review</b><small>Only questions with findings</small></div><span class="ws-cnt">0 of 2</span></div>
<p class="ws-rr">Questions 2, 3 and 4 stay as scored (3 / 4). Re-check 2 questions against v1.1.</p>%s
<div class="ws-rf"><div class="ws-ra"><span></span>%s</div></div></div>''' % (''.join('<section class="ws-rrq"><div><span class="vd-k">Question %s</span><span class="ds-tag amber">To re-check</span></div><b>%s</b><p><span>Creator · corrected</span>“%s”</p></section>' % r for r in rows),
        btn('Start with question 1', 'WS-21-ReReviewCompare.dc.html', 'sm2'))

def rpanel(tab, inner, badge='2'):
    tabs = ''.join('<a class="%s" href="%s">%s%s</a>' % ('on' if k == tab else '', h, t, ('<em>%s</em>' % badge) if k == 'd' else '') for k, t, h in [('r', 'My Review', 'WS-01-Video.dc.html'), ('n', 'Nova', 'WS-07-Nova.dc.html'), ('d', 'Discuss', 'WS-09-Team.dc.html')])
    return '<aside class="ws-r" aria-label="Review panel"><nav class="ws-tabs" role="tablist">%s</nav><div class="ws-rb">%s</div></aside>' % (tabs, inner)

# ---------------------------------------------------------------- the workspace page
def wsbar(role='smv', ver='v1.0 locked', status=('blue', 'In review'), case='VAL-2026-0084', evn=4, due='Due 28 Nov'):
    C, short = ROLEQ[role][0], ROLEQ[role][1]
    return '''<header class="ws-top"><a class="ds-x sm" href="#" aria-label="Back to My Validations">%s</a><div class="ws-tt"><b>%s</b><small>%s · Standard validation · %s</small></div>
<span class="ws-rc">%s<span>%s · %s</span></span><span class="ds-tag %s">%s</span><span class="ws-due">%s%s</span><span style="flex-grow: 1"></span>
<a class="ws-tbn" href="%s">%s<span>Evidence</span>%s</a><a class="ws-tbn sec" href="#" aria-label="Secure session">%s<span>Secure</span></a></header>''' % (
        ic('x', 16), COURSE, case, ver, chip_ic({'smv': 'target', 'ev': 'path', 'av': 'quiz'}[role]), C, short, status[0], status[1], ic('clock', 13), due,
        'WS-28-EvidenceVault.dc.html' if evn else 'WS-28b-EvidenceEmpty.dc.html', ic('image', 15), ('<em>%d</em>' % evn) if evn else '', ic('lock', 14))

def mtabs(mp):
    return '<nav class="ws-mt" aria-label="Workspace">%s</nav>' % ''.join('<a class="%s" href="#">%s<span>%s</span></a>' % ('on' if k == mp else '', ic(i, 18), t) for k, t, i in [('c', 'Lesson', 'play'), ('r', 'My Review', 'check'), ('n', 'Nova', 'nova'), ('d', 'Discuss', 'chat')])

def page(left, centre, right, top='', banner='', over=''):
    return '<div class="ws-app">%s%s<div class="ws-g">%s<main class="ws-c">%s</main>%s</div>%s</div>' % (top or wsbar(), banner, left, centre, right, over)

SC_RV = [None] * 5
D2 = {0, 1}
EV1 = ('<span class="ws-evf">%s</span>' % vb4.PLAY, 'Video frame 06:32 + transcript quote', 'Chapter 1 · Lesson 1.3 · 06:32 · creator&nbsp;+&nbsp;team')
F1T = 'At 06:32 the lesson records the full monthly loan repayment as an operating expense. Only the interest is an expense; the principal reduces the loan balance. Re-record the segment and correct the worked example so profit isn’t understated.'
CAPTURE = '''<div class="ra-scrim"></div><div class="ws-dlg" role="dialog" aria-modal="true" aria-label="Capture and attach evidence"><div class="ws-dh"><h2>Capture &amp; attach evidence</h2><a class="ds-x sm" href="WS-04-ScoreLow.dc.html" aria-label="Close">%s</a></div>
<div class="ws-seg ws-kind" role="tablist"><a class="on" href="#">Video moment</a><a href="#">Reading highlight</a><a href="#">Quiz question</a><a href="#">Screenshot</a></div>
<div class="ws-cap"><div class="ws-cf"><span class="ws-evf lg">%s</span><b>06:32</b></div><div><span class="vd-k">Frame + transcript</span><p>“Your monthly loan repayment is another operating expense, so you’ll record the full amount here too.”</p></div></div>
<dl class="ra-kv ws-kv"><div><dt>Reference</dt><dd>Chapter 1 · Lesson 1.3 · 06:32</dd></div><div><dt>Course version</dt><dd>v1.0</dd></div></dl>
<label class="ws-fl2"><span>Attach to</span><span class="ra-sel">Question 1 · Is the content accurate?%s</span></label>
<label class="ws-fl2"><span>Note <small>Optional</small></span><input class="ds-in" placeholder="What should reviewers look at?"></label>
<span class="ws-fl">Who can see this evidence %s</span><div class="ws-who" role="radiogroup">%s</div>
<div class="ws-da">%s%s</div></div>''' % (ic('x', 16), vb4.PLAY, ic('chev', 16), tip('Evidence stays inside Credalio, watermarked with your session. Creator-visible evidence appears in the report once it’s released.'),
    ''.join('<span class="ws-wo%s" role="radio" aria-checked="%s" tabindex="0">%s<span><b>%s</b><small>%s</small></span></span>' % (' on' if i == 0 else '', 'true' if i == 0 else 'false', ic(icn, 16), a, b) for i, (icn, a, b) in enumerate([('users', 'Creator + team', 'Shown in the report'), ('lock', 'Validators only', 'Never the creator'), ('badge', 'Case Lead only', 'For coordination')])),
    ghost('Cancel', 'WS-04-ScoreLow.dc.html', 'sm'), btn('Attach evidence', 'WS-06-FindingDone.dc.html', 'sm2'))
EXPIRED = '<div class="ra-scrim"></div><div class="ra-dlg" role="dialog" aria-modal="true" aria-label="Session ended"><span class="ra-di gy">%s</span><h2>Your secure session ended</h2><p>For security, sessions end after 30 minutes without activity. Your draft scores and findings are saved.</p><div class="ra-da">%s</div></div>' % (ic('lock', 22), btn('Sign back in', 'WS-01-Video.dc.html', 'sm2'))
PAUSED = '<div class="ws-ban gy"><span class="ra-bi">%s</span><span><b>This case is paused.</b> Credalio Operations paused it while the creator answers a compliance question. The deadline clock is stopped and your draft is saved.</span></div>' % ic('clock', 16)
REBAN = '<div class="ws-ban cb"><span class="ra-bi">%s</span><span><b>Re-review · course v1.1</b> was submitted with corrections on 26 Nov. Changed for your findings: Lesson 1.3 (06:20–07:10) and Lesson 2.2. Quiz 1 also changed for the Assessment Validator.</span></div>' % ic('path', 16)
UPBAN = '<div class="ws-ban cb"><span class="ra-bi">%s</span><span><b>Course update · VAL-2026-0161.</b> Score the changed lessons, the content they affect and course-wide consistency. You can open the whole course.</span>%s</div>' % (ic('layers', 16), ghost('Compare with approved v1.0', '#', 'xs'))
TOAST = '<div class="vx-toast ws-toast">%s<span>Quiz 1 marked as reviewed · 4 of 6 reviewed</span><a class="ds-link sm" href="WS-03-Assessment.dc.html">Undo</a></div>' % ck(13)
UPSCOPE = {0: ('Unchanged', 'gy'), 1: ('Unchanged', 'gy'), 2: ('Changed', 'cb'), 3: ('Affected', 'am'), 4: ('Unchanged', 'gy'), 5: ('Changed', 'cb'), 100: ('Unchanged', 'gy'), 101: ('Affected', 'am')}

S = lambda *a: tuple(a)
RESCOPE = {0: ('Unchanged', 'gy'), 1: ('Unchanged', 'gy'), 2: ('Changed', 'cb'), 3: ('Changed', 'cb'), 4: ('Unchanged', 'gy'), 5: ('Changed', 'cb')}
Q1 = S(1, None, None, None, None)
EV22 = ('<span class="ws-evf">%s</span>' % vb4.PLAY, 'Video frame 04:20 · Lesson 2.2', 'Chapter 2 · Lesson 2.2 · 04:20 · creator&nbsp;+&nbsp;team')
F5T = 'Lesson 2.2 doesn’t show a worked three-month forecast, but the final assessment asks learners to build one. Add a worked example before the assessment.'
B0 = wsbar(evn=0)
B1 = wsbar(evn=1)
WSS = [
    ('reading', page(tree({0}, 1), c_reading(1), rpanel('r', review()), B0), 'c'),
    ('page2', page(tree({0}, 1), c_reading(2), rpanel('r', review()), B0), 'c'),
    ('video', page(tree(D2, 2), c_video(), rpanel('r', review()), B0), 'c'),
    ('low', page(tree(D2, 2), c_video('06:32', 46, 2), rpanel('r', review(sel='1')), B0), 'r'),
    ('capture', page(tree(D2, 2), c_video('06:32', 46, 2), rpanel('r', review(sel='1')), B0, over=CAPTURE), 'r'),
    ('finding', page(tree(D2, 2), c_video('06:32', 46, 2, True), rpanel('r', review(scores=Q1, sel='1', ev=EV1, finding=F1T, critical=True, nxh='WS-03-Assessment.dc.html')), B1), 'r'),
    ('nova', page(tree(D2, 2), c_video('06:32', 46, 2), rpanel('n', nova())), 'n'),
    ('novaa', page(tree(D2, 2), c_video('06:32', 46, 2), rpanel('n', nova(True))), 'n'),
    ('team', page(tree(D2, 2), c_video('06:32', 46, 2), rpanel('d', discuss('team'))), 'd'),
    ('clar', page(tree(D2, 2), c_video('06:32', 46, 2), rpanel('d', discuss('clar'))), 'd'),
    ('chat', page(tree(D2, 2), c_video('06:32', 46, 2), rpanel('d', discuss('chat'))), 'd'),
    ('quiz', page(tree({0, 1, 2}, 3), c_quiz(), rpanel('r', review(scores=S(1, 3, 3, None, None), cur=3, sel='3', nxh='WS-30-LastQuestion.dc.html')), wsbar(evn=3)), 'c'),
    ('marked', page(tree({0, 1, 2, 3}, 3), c_quiz(), rpanel('r', review(scores=S(1, 3, 3, 3, None), cur=4)), wsbar(evn=3), over=TOAST), 'c'),
    ('last', page(tree({0, 1, 2, 3, 4}, 5), c_video22(), rpanel('r', review(scores=S(1, 3, 3, 3, 2), cur=4, sel='2', ev=EV22, finding=F5T, last=True))), 'r'),
    ('ev', page(tree({0}, 1, role='ev'), c_reading(1), rpanel('r', review('ev', S(4, 4, 3, None, None), 3)), wsbar('ev', evn=2)), 'r'),
    ('av', page(tree({0, 1, 2}, 3, role='av'), c_quiz(), rpanel('r', review('av', S(3, None, None, None, None), 1, sel='2')), wsbar('av', evn=2)), 'r'),
    ('rereview', page(tree(set(range(6)), 2, RESCOPE), c_video('06:20', 44, 2), rpanel('r', rereview()), wsbar(ver='v1.1 · corrections', status=('amber', 'Re-review required'), due='Re-review due 3 Dec'), REBAN), 'r'),
    ('compare', page(tree(set(range(6)), 2, RESCOPE), c_compare(), rpanel('r', rereview(True)), wsbar(ver='v1.1 · corrections', status=('amber', 'Re-review'), due='Re-review due 3 Dec'), ''), 'c'),
    ('update', page(tree(set(), 2, UPSCOPE), c_video('00:00', 0, 0, case='VAL-2026-0161'), rpanel('r', review()), wsbar(ver='v1.1 update', status=('blue', 'Course update'), case='VAL-2026-0161', evn=0, due='Due 12 Dec'), UPBAN), 'c'),
    ('expired', page(tree(D2, 2), c_video('06:32', 46, 2), rpanel('r', review(scores=Q1, sel='1', ev=EV1, finding=F1T, critical=True)), B1, over=EXPIRED), 'c'),
    ('paused', page(tree(D2, 2), c_video('06:32', 46, 2), rpanel('r', review(scores=Q1, sel='1', ev=EV1, finding=F1T, critical=True, ro=True)), wsbar(status=('line', 'Paused'), evn=1, due='Clock stopped'), PAUSED), 'c'),
]
WKEYS = [k for k, _, _ in WSS]
WJS = SHELL_JS + '''var WK = %s, MP = %s;
class Component extends DCLogic {
  renderVals() {
    var w = this.props.w || 'video', v = {};
    WK.forEach(function (k) { v['w_'.concat(k)] = k === w; });
    var mp = this.props.mp || MP[w] || 'c';
    v.rootCls = 'ws-root ' + {c: 'mp-c', r: 'mp-r', n: 'mp-n', d: 'mp-d'}[mp]; v.tone = 'cb'; v.creioN = w === 'novaa' ? '118' : '120';
    ['c', 'r', 'n', 'd'].forEach(function (k) { v['m_'.concat(k)] = k === mp ? 'on' : ''; });
    shellVals(this, v);
    return v;
  }
}''' % (json.dumps(WKEYS), json.dumps(dict((k, m) for k, _, m in WSS)))
MT = '<nav class="ws-mt" aria-label="Workspace">%s</nav>' % ''.join('<a class="{{m_%s}}" href="%s">%s<span>%s</span></a>' % (k, h, ic(i, 18), t) for k, t, i, h in [('c', 'Lesson', 'play', 'WS-01-Video.dc.html'), ('r', 'My Review', 'check', 'WS-06-FindingDone.dc.html'), ('n', 'Nova', 'nova', 'WS-07-Nova.dc.html'), ('d', 'Discuss', 'chat', 'WS-09-Team.dc.html')])
write('Workspace.dc.html', doc('Validator · validation workspace · shared source', BASE, '<div class="vf-root {{rootCls}}">%s%s</div>' % (''.join(
    '<sc-if value="{{w_%s}}" hint-placeholder-val="{{ %s }}">%s</sc-if>' % (k, 'true' if k == 'video' else 'false', h) for k, h, _ in WSS), MT), WJS, (1440, 900)))

# ================================================================ case pages (focus mode)
SUMQ = [(1, 'Is the content accurate?', 1, True, 'Chapter 1 · Lesson 1.3 · 06:32', F1T), (2, 'Is the subject sufficiently covered?', 3, False, '', ''), (3, 'Is the information relevant and current?', 3, False, '', ''),
        (4, 'Are examples and applications correct?', 3, False, '', ''), (5, 'Does the content avoid serious subject errors?', 2, False, 'Chapter 2 · Lesson 2.2 · 04:20', 'Lesson 2.2 needs a worked three-month example before the final assessment asks for one.')]
def sc(v, crit=False):
    return '<span class="ws-scr%s">%s<b>%s</b>/4</span>' % (' lo' if v is not None and v <= 2 else '', ic('warn', 11) if crit else '', '–' if v is None else v)
def summary(blocked=False):
    rows = ''
    for n, q, s, crit, where, f in SUMQ:
        if blocked and n == 5: s, where, f = None, '', ''
        body = ('<p class="ws-sf"><span class="vd-k">%s</span>%s</p>' % (where, f)) if f else ('<p class="ws-sf none">%s</p>' % ('Not scored yet' if s is None else 'No finding · meets the standard'))
        if blocked and n == 1: body = '<p class="ws-sf miss">%sScored 1, so it needs a finding and evidence</p>' % ic('warn', 13)
        rows += '<li><div class="ws-sh"><span class="vd-k">Question %d</span><b>%s</b>%s%s<a class="ds-link sm" href="%s">Edit</a></div>%s</li>' % (n, q, '<span class="ds-tag amber">%sCritical</span>' % ic('warn', 11) if (crit and not blocked) else '', sc(s), {1: 'WS-06-FindingDone.dc.html', 5: 'WS-30-LastQuestion.dc.html'}.get(n, 'WS-03-Assessment.dc.html'), body)
    checks = [('All five questions scored', not blocked), ('Every score of <span class="ws-nw">0–2</span> has evidence and a correction', not blocked), ('Critical issues justified', not blocked)]
    tot = 10 if blocked else 12
    go = '<span class="ds-btn ev-dis" aria-disabled="true"><span>Submit review</span></span>' if blocked else btn('Submit review', 'WS-13-Submitted.dc.html')
    return '''<div class="ws-sum"><div class="ra-hrow ob-in"><div><h1 class="vd-h1">Review your findings</h1><p class="vd-sub">Check your scores and recommendations before you submit.</p></div>%s</div>
<div class="ws-sg"><section class="ds-card vd-card ob-in2"><div class="vd-ch"><h3>Subject quality review</h3><span class="vd-k">Course v1.0</span></div><ol class="ws-sl">%s</ol></section>
<aside class="ds-card ws-sa ob-in3">%s<div class="ws-sst"><div><small>Scored</small><b>%s of 5</b></div><div><small>Findings</small><b>%s</b></div><div><small>Critical</small><b>%s</b></div></div>
<ul class="ws-ck">%s</ul>%s<span class="ds-opt%s ws-conf" role="checkbox" aria-checked="%s" tabindex="0"><span class="vo-cbx">%s</span><span>I confirm this review reflects course version v1.0.</span></span>%s%s
<p class="ws-sn">%s %s</p></aside></div></div>''' % (
        '<span class="ds-tag amber lg">Incomplete</span>' if blocked else '<span class="ds-tag green lg">%sReady to submit</span>' % ck(12), rows,
        ring(tot * 5, '%d/20' % tot, 'role score', 'wsr%d' % tot, 112), '4' if blocked else '5', '0' if blocked else '2', '0' if blocked else '1',
        ''.join('<li class="%s">%s<span>%s</span></li>' % ('' if ok else 'x', ck(10) if ok else ic('x', 10), t) for t, ok in checks),
        ghost('Fix in review', 'WS-30-LastQuestion.dc.html', 'sm ws-fix') if blocked else '', '' if blocked else ' on', 'false' if blocked else 'true', ck(11), go,
        ghost('Back to review', 'WS-30-LastQuestion.dc.html', 'sm') if not blocked else '', tip('Once submitted, your review is read-only unless it’s reopened for re-review.'), 'Read-only after you submit')

def emb(tone, icon, conf=False):
    return '<div class="ko-emb ko-v%s" aria-hidden="true">%s<span class="ko-halo"></span><span class="ko-disc">%s</span></div>' % ((' ' + tone) if tone else '', kit.conf() if conf else '', icon)
def out(e, pill, h1, sub, card, cta, links):
    return '<div class="id-out ra-out ob-in">%s%s<h1 class="vd-h1">%s</h1><p class="vd-sub">%s</p><div class="id-oc">%s</div><div class="id-cta">%s</div><p class="id-links">%s</p></div>' % (e, pill, h1, sub, card, cta, links)

TEAM3 = '<ul class="ws-t3">%s</ul>'
def team3(states):
    return TEAM3 % ''.join('<li class="%s"><img class="ws-av" src="%s" alt=""><div><b>%s</b><small>%s</small></div>%s</li>' % (st, a, r, n, {'d': tagv('Submitted', 'green'), 'w': '<span class="ds-tag line">Not submitted</span>', 'y': '<span class="ds-tag blue">Your review</span>'}[st]) for (r, n, a), st in zip(
        [('Educational', 'Grace Bello · Case Lead', F1), ('Subject Matter', 'Ada Ononuju · you', ME), ('Assessment', 'Femi Adeyemi', M1)], states))

SUBMITTED = out(emb('', TICK, True), '<span class="ds-tag green lg">%sSubmitted</span>' % ck(12), 'Review submitted',
    'Thank you. We’ll notify you when the next step is ready, so you don’t need to wait here.',
    '<div class="ra-sc2">%s<div class="ra-sci"><div><small>Role</small><b>Subject Matter</b></div><div><small>Findings</small><b>2 · 1 critical</b></div><div><small>Team</small><b>2 of 3 in</b></div></div></div>' % ring(60, '12/20', 'your score', 'wss', 112) + team3('ddw'),
    btn('Back to My Validations', '#'), '<a href="WS-16-ReportWaiting.dc.html">See report status</a>')

def waiting():
    return out(emb('gy', ic('clock', 28)), '<span class="ds-tag line lg"><i class="vd-pul gy"></i>Waiting for 1 review</span>', 'Validation report',
               'The report is generated when all three reviews are in. We’ll notify you when it’s ready.',
               team3('ddw') + '<p class="as-fn ws-wn">%sOther validators’ scores stay hidden until every review is in. The Assessment review is due 28 Nov.</p>' % ic('lock', 13),
               btn('Back to My Validations', '#'), '<a href="WS-28-EvidenceVault.dc.html">Your evidence</a>')

FIND = [('Chapter 1 · Lesson 1.3 · Tracking expenses', [('Subject', 'Loan principal recorded as an expense at 06:32; re-record and fix the worked example.', True), ('Learning', 'Add a sorting exercise so learners practise categorising expenses (LO2).', False)]),
        ('Chapter 1 · Quiz 1 · Question 4', [('Assessment', 'Answer key marks C ($1,250); the correct answer is B ($250).', True)]),
        ('Chapter 2 · Practice task · cash-flow table', [('Assessment', 'Add a marking rubric covering income, outflows, timing and balance.', False)]),
        ('Chapter 2 · Lesson 2.2 · Forecasting three months', [('Subject', 'Add a worked three-month example before the final assessment asks for one.', False)])]
def scores3(vals, final=False):
    return '<div class="ws-s3">%s<div class="cmb"><small>Combined %s</small><b>%s</b></div></div>' % (''.join('<div><small>%s</small><b>%d<span>/20</span></b><i class="ws-sb"><i style="width: %d%%"></i></i></div>' % (r, v, v * 5) for r, v in vals),
        tip('Equal weight for the three roles. The badge is decided after approval under the CEI rules.'), '%.1f%%' % (sum(v for _, v in vals) * 100 / 60.0))
def report():
    return '''<div class="ws-rep"><div class="ra-hrow ob-in"><div><h1 class="vd-h1">Validation report</h1><p class="vd-sub">%s · v1.0 · released to the creator on 23 Nov</p></div><span class="ds-tag green lg">%sReport released</span></div>
<section class="ds-card ws-out am ob-in2">%s<div><span class="vd-k">Consolidated outcome</span><b>Corrections required</b><small>2 critical issues must be resolved. A high average never overrides a critical issue.</small></div><span class="ws-dd">%s<span>Corrections due<b>7 Dec 2026</b></span></span></section>
<section class="ds-card vd-card ob-in3">%s</section>
<section class="ds-card vd-card ob-in3"><div class="vd-ch"><h3>Findings by lesson&nbsp;·&nbsp;5</h3><span class="vd-k">One list for the creator %s</span></div><ol class="ws-fbl">%s</ol></section>
<div class="ws-acts ob-in4">%s%s</div></div>''' % (
        COURSE, ck(12), chip_ic('warn', 'am'), ic('clock', 14), scores3([('Educational', 17), ('Subject Matter', 12), ('Assessment', 13)]), tip('Creators see one list grouped by lesson, not three separate reports.'),
        ''.join('<li><span class="vd-k">%s</span><ul>%s</ul></li>' % (l, ''.join('<li><span class="ws-rt">%s</span><p>%s</p>%s</li>' % (r, t, '<span class="ds-tag amber">%sCritical</span>' % ic('warn', 11) if c else '') for r, t, c in fs)) for l, fs in FIND), ghost('Your evidence', 'WS-28-EvidenceVault.dc.html', 'sm'), btn('Back to My Validations', '#'))

def lead(release=False):
    h = '''<div class="ws-rep"><div class="ra-hrow ob-in"><div><h1 class="vd-h1">Coordination summary</h1><p class="vd-sub">You’re the Case Lead: you coordinate readiness, you don’t change other validators’ scores.</p></div><span class="ds-tag green lg">%sReady to release</span></div>
<div class="ws-l3 ob-in2"><section class="ds-card vd-card"><div class="vd-ch"><h3>Reviews complete</h3><b class="ws-big">3 of 3</b></div><ul class="ws-tl"><li>%s<span>Educational · submitted 22 Nov</span></li><li>%s<span>Subject Matter · submitted 22 Nov</span></li><li>%s<span>Assessment · submitted 23 Nov</span></li></ul></section>
<section class="ds-card vd-card"><div class="vd-ch"><h3>Conflicting findings</h3><b class="ws-big ok">0 open</b></div><p class="ws-cf2">Quiz 1 question 4 was discussed in the team chat and agreed (Subject Matter and Assessment).</p><span class="ds-tag line">SMV-01 · Lesson 1.3 ↔ AV-02 · Quiz 1 Q4</span></section>
<section class="ds-card vd-card"><div class="vd-ch"><h3>Report ready?</h3><b class="ws-big ok">Yes</b></div><p class="ws-cf2">Outcome: <b>Corrections required</b>, with 2 critical issues and 5 findings grouped by lesson.</p></section></div>
<div class="ws-acts ob-in3">%s%s</div></div>''' % (ck(12), ck(11), ck(11), ck(11), ghost('Preview the report', 'WS-17-Report.dc.html', 'sm'), btn('Release report to creator', 'WS-19-ReleaseConfirm.dc.html'))
    if release:
        h += '<a class="ra-scrim" href="WS-18-LeadSummary.dc.html" aria-label="Close"></a><div class="ra-dlg" role="dialog" aria-modal="true" aria-label="Release report"><span class="ra-di cb">%s</span><h2>Release the report to the creator?</h2><p>The creator will see the outcome, Corrections required, and 5 findings grouped by lesson. Individual validators aren’t named.</p><div class="ra-tu"><b>14 days</b><small>correction window</small></div><div class="ra-da">%s%s</div></div>' % (
            ic('send', 22), ghost('Cancel', 'WS-18-LeadSummary.dc.html', 'sm'), btn('Release report', 'WS-17-Report.dc.html', 'sm2'))
    return h

def resubmit():
    rows = [(i + 1, q, a, b, a != b) for i, ((q, _), a, b) in enumerate(zip(ROLEQ['smv'][4], ['1', '3', '3', '3', '2'], ['4', '3', '3', '3', '4']))]
    return '''<div class="ws-sum sm"><div class="ra-hrow ob-in"><div><h1 class="vd-h1">Re-review summary</h1><p class="vd-sub">Confirm your updated scores for course v1.1.</p></div><span class="ds-tag green lg">%sReady to resubmit</span></div>
<section class="ds-card vd-card ob-in2"><ol class="ws-rs2">%s</ol><div class="ws-tot"><span>Role score</span><b>12 <i>→</i> 17 <small>/ 20</small></b></div></section>
<div class="ws-acts ob-in3"><span class="ds-opt on ws-conf" role="checkbox" aria-checked="true" tabindex="0"><span class="vo-cbx">%s</span><span>I confirm this re-review reflects course version v1.1.</span></span><div class="ws-a2">%s%s</div></div></div>''' % (
        ck(12), ''.join('<li><span class="vd-k">Question %d</span><b>%s</b>%s</li>' % (n, q, ('<span class="ws-chg">%s<i>→</i>%s<em>Resolved</em></span>' % (sc(int(a)), sc(int(b)))) if ch else '<span class="ws-chg same">%s<em>Unchanged</em></span>' % sc(int(a))) for n, q, a, b, ch in rows),
        ck(11), ghost('Back', 'WS-21-ReReviewCompare.dc.html', 'sm'), btn('Submit re-review', 'WS-23-Final.dc.html'))

FINAL = out(emb('', TICK, True), '<span class="ds-tag green lg">%sApproved · Credalio Verified</span>' % ck(12), 'Validation complete',
    COURSE + ' · v1.1 · finalised 29 Nov. All critical issues were resolved.',
    '<div class="ws-fcard">' + scores3([('Educational', 18), ('Subject Matter', 17), ('Assessment', 19)]) + '<ul class="ws-nx"><li>%s<span>This case counts toward your career progression.</span></li><li>%s<span>A sample of reviews may be quality-audited.</span></li><li>%s<span>The badge level is set by Credalio’s quality framework %s</span></li></ul></div>' % (ck(11), ck(11), ck(11), tip('The Course Excellence Index (CEI) sets Gold, Silver or Bronze after approval.')),
    btn('View report', 'WS-17-Report.dc.html'), '<a href="#">Back to My Validations</a>')

VAULT = [('EV-001', 'play', 'Video moment', 'Lesson 1.3 · 06:32', 'Frame + transcript: loan repayment recorded as an expense', 'Question 1', 'Creator + team', '20 Nov · 14:20'),
         ('EV-002', 'file', 'Reading highlight', 'Lesson 1.2 · page 1', '“Rent is a variable cost because your landlord can raise it…”', None, 'Validators only', '20 Nov · 15:02'),
         ('EV-003', 'quiz', 'Quiz question', 'Quiz 1 · question 4', 'Question, options and the creator’s answer key (C), shared with the team', None, 'Validators only', '21 Nov · 09:44'),
         ('EV-004', 'play', 'Video moment', 'Lesson 1.3 · 08:30', 'Worked example table: total operating expenses $4,550', 'Question 1', 'Creator + team', '21 Nov · 10:05')]
def vault(empty=False):
    head = '<div class="ra-hrow ob-in"><div><h1 class="vd-h1">Evidence vault</h1><p class="vd-sub">Everything you’ve captured on this case, in one place. Only your own evidence.</p></div>%s</div>' % ('' if empty else ghost('Back to review', 'WS-01-Video.dc.html', 'sm'))
    if empty:
        return '<div class="ws-vlt">%s<section class="ds-card ws-empty ob-in2"><span class="ws-ei">%s</span><b>No evidence yet</b><p>Capture a video moment, highlight a reading or capture a quiz question while you review. It will appear here.</p>%s</section></div>' % (head, ic('image', 26), btn('Go to review', 'WS-01-Video.dc.html', 'sm2'))
    return '''<div class="ws-vlt">%s<div class="ws-vf ob-in2"><div class="ws-chips">%s</div><span class="ws-vc"><b>4</b> items · <b class="am">2</b> not linked to a question %s</span></div>
<section class="ds-card ob-in3 ws-vt"><table class="ra-tb"><thead><tr><th>Evidence</th><th>Where · what</th><th>Question</th><th>Who can see it</th><th>Added</th><th><span class="ra-sr">Actions</span></th></tr></thead><tbody>%s</tbody></table></section></div>''' % (
        head, ''.join('<a class="ds-chip%s" href="#">%s</a>' % (' on' if i == 0 else '', t) for i, t in enumerate(['All', 'Video', 'Reading', 'Quiz', 'Not linked'])),
        tip('Creator-visible evidence is shown to the creator only after the report is released. Evidence can’t be downloaded or shared outside Credalio.'),
        ''.join('<tr><th scope="row"><span class="ws-vi">%s</span><span><b>%s</b><small>%s</small></span></th><td><b>%s</b><small>%s</small></td><td>%s</td><td><span class="ws-who2">%s</span></td><td>%s</td><td>%s</td></tr>' % (
            ic(i, 15), e, k, w, d, q if q else '<span class="ds-tag amber">Not linked</span>', v, a, ghost('Open', '#', 'xs') if q else ghost('Link', '#', 'xs')) for e, i, k, w, d, q, v, a in VAULT))

CS = [('summary', summary()), ('blocked', summary(True)), ('submitted', SUBMITTED), ('waiting', waiting()), ('report', report()), ('lead', lead()), ('release', lead(True)),
      ('resubmit', resubmit()), ('final', FINAL), ('vault', vault()), ('vaultempty', vault(True))]
CJS = SHELL_JS + '''var CS = %s;
class Component extends DCLogic {
  renderVals() {
    var c = this.props.c || 'summary', v = {};
    CS.forEach(function (k) { v['c_'.concat(k)] = k === c; });
    v.tone = {submitted: 'ok', final: 'ok', report: 'am', blocked: 'am', waiting: 'gy'}[c] || 'cb'; v.rootCls = '';
    v.cSub = {summary: 'Subject quality review · course v1.0', blocked: 'Subject quality review · course v1.0', resubmit: 'Re-review · course v1.1', lead: 'Case Lead', release: 'Case Lead', vault: 'Evidence vault', vaultempty: 'Evidence vault'}[c] || 'VAL-2026-0084 · Standard validation';
    shellVals(this, v);
    return v;
  }
}''' % json.dumps([k for k, _ in CS])
write('Case.dc.html', doc('Validator · validation case pages · shared source', BASE, nofocusask(COURSE, '{{cSub}}', '', ''.join(
    '<sc-if value="{{c_%s}}" hint-placeholder-val="{{ %s }}">%s</sc-if>' % (k, 'true' if k == 'summary' else 'false', h) for k, h in CS), '', '#'), CJS, (1440, 1000)))

# ---------------------------------------------------------------- boards
B = [('WS-01-Video', 'Workspace · video lesson + My Review', {'w': 'video'}), ('WS-02-Reading', 'Workspace · reading lesson', {'w': 'reading'}), ('WS-31-ReadingPage2', 'Workspace · reading, page 2 (ready to mark reviewed)', {'w': 'page2'}),
     ('WS-03-Assessment', 'Workspace · quiz with the answer key', {'w': 'quiz'}), ('WS-27-MarkedReviewed', 'Workspace · item marked as reviewed', {'w': 'marked'}),
     ('WS-04-ScoreLow', 'Workspace · low score, evidence required', {'w': 'low'}), ('WS-05-Capture', 'Workspace · capture and attach evidence', {'w': 'capture'}),
     ('WS-06-FindingDone', 'Workspace · finding and evidence attached', {'w': 'finding'}), ('WS-30-LastQuestion', 'Workspace · last question scored', {'w': 'last'}),
     ('WS-07-Nova', 'Workspace · Nova, lesson summary', {'w': 'nova'}), ('WS-08-NovaAnswer', 'Workspace · Nova answer', {'w': 'novaa'}),
     ('WS-09-Team', 'Workspace · Discuss, team', {'w': 'team'}), ('WS-10-Creator', 'Workspace · Discuss, clarification', {'w': 'clar'}), ('WS-29-CaseChat', 'Workspace · Discuss, case chat', {'w': 'chat'}),
     ('WS-14-EVVariant', 'Workspace · Educational Validator', {'w': 'ev'}), ('WS-15-AVVariant', 'Workspace · Assessment Validator', {'w': 'av'}),
     ('WS-25-SessionExpired', 'Workspace · secure session ended', {'w': 'expired'}), ('WS-26-Paused', 'Workspace · case paused', {'w': 'paused'}),
     ('WS-11-Summary', 'Review summary', {'c': 'summary'}), ('WS-12-SummaryBlocked', 'Review summary · items missing', {'c': 'blocked'}), ('WS-13-Submitted', 'Review submitted', {'c': 'submitted'}),
     ('WS-16-ReportWaiting', 'Report · waiting for reviews', {'c': 'waiting'}), ('WS-17-Report', 'Validation report', {'c': 'report'}),
     ('WS-18-LeadSummary', 'Case Lead · coordination summary', {'c': 'lead'}), ('WS-19-ReleaseConfirm', 'Case Lead · release report', {'c': 'release'}),
     ('WS-20-ReReview', 'Re-review required', {'w': 'rereview'}), ('WS-21-ReReviewCompare', 'Re-review · compare and rescore', {'w': 'compare'}), ('WS-22-ReSubmit', 'Re-review summary', {'c': 'resubmit'}),
     ('WS-23-Final', 'Validation complete', {'c': 'final'}), ('WS-24-Update', 'Course update review', {'w': 'update'}),
     ('WS-28-EvidenceVault', 'Evidence vault', {'c': 'vault'}), ('WS-28b-EvidenceEmpty', 'Evidence vault · empty', {'c': 'vaultempty'})]
H = json.load(open(os.path.join(HERE, 'vb7_h.json'))) if os.path.exists(os.path.join(HERE, 'vb7_h.json')) else {}
for code_, title, props in B:
    target = 'Workspace' if 'w' in props else 'Case'
    write(code_ + '.dc.html', wrapper(title + ' · Desktop', target, props, 1440, H.get(code_ + '.dc.html', 900)))
    write(code_ + '-Mobile.dc.html', wrapper(title + ' · Mobile', target, props, 390, H.get(code_ + '-Mobile.dc.html', 1400)))
json.dump([[c, t, p] for c, t, p in B], open(os.path.join(HERE, 'vb7_boards.json'), 'w'))
print('ok', len(B), 'boards')
