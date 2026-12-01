"""Link 5 · Batch 6: Role Assessment (RA-*).

Assessment.dc.html  prop a — focus mode around the test: intro | failed (readiness) | begin (dialog) | resume | used |
                    submitted | passed | notpassed | history
Exam.dc.html        prop x — exam mode (timer, saved state, no leaving): q1…q9 (the nine formats), offline, ten,
                    leave (dialog), timeup (dialog), q29, review, submit (dialog), submitfail (dialog)
Client content: RA-* boards (SMV example). Question 29 (used for the 10-minutes / time-up states) is written here.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.environ['V5_NOWRITE'] = '1'
import vb4
del os.environ['V5_NOWRITE']
from v5kit import *
import v5kit
def xfocus(title, *a):
    # Nova is off during the assessment, so the Ask Nova overlay is left out
    h = focus(title, *a)
    blk = '<sc-if value="{{o_ask}}" hint-placeholder-val="{{ false }}"><div class="v-ov v-ov-ask">%s</div></sc-if>' % v5kit.ASK.replace('{{ctx}}', title)
    assert blk in h
    return h.replace(blk, '')

BASE = vb4.BASE + open(os.path.join(HERE, 'vb5.css')).read() + open(os.path.join(HERE, 'vb6.css')).read()
TICK, tagv = vb4.TICK, vb4.tagv
BASE = BASE.replace('.vf-root:has(.vo-wrap) .vf-main,.vf-root:has(.vo-qwrap) .vf-main{max-width:1240px}', '')
XBASE = (BASE.replace('.vf-main:has(.id-out){min-height:calc(100vh - 68px);box-sizing:border-box}', '').replace('.vf-root:has(.id-out) .vf-main{position:static}', '')
         .replace('.vl-opts .ds-opt > span:not(.vl-ya)', '.vl-opts .ds-opt > span').replace('.ds-opt.on:not(.ok) .vo-cbx', '.ds-opt.on .vo-cbx'))
FLAG = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M5 21V4"></path><path d="M5 4h12l-2.5 4.5L17 13H5"></path></svg>'
QF = {1: ('RA-Q1-Single', 'Single choice'), 2: ('RA-Q2-Multiple', 'Multiple choice'), 3: ('RA-Q3-BestResponse', 'Best response'), 4: ('RA-Q4-Ordering', 'Ordering'),
      5: ('RA-Q5-Matching', 'Matching'), 6: ('RA-Q6-Evidence', 'Evidence selection'), 7: ('RA-Q7-ScoreJudgement', 'Score judgement'), 8: ('RA-Q8-ShortAnswer', 'Short answer'), 9: ('RA-Q9-Artefact', 'Artefact review')}
def qf(n): return (QF[n][0] + '.dc.html') if n in QF else '#'

# ================================================================ question bodies
def opts(items, on=(), multi=False):
    h = ''
    for i, o in enumerate(items):
        sel = i in on
        mark = '<span class="vo-cbx">%s</span>' % ck(11) if multi else '<b class="vl-l">%s</b>' % 'ABCDEF'[i]
        h += '<span class="ds-opt%s" role="%s" aria-checked="%s" tabindex="0">%s<span>%s</span></span>' % (' on' if sel else '', 'checkbox' if multi else 'radio', 'true' if sel else 'false', mark, o)
    return '<div class="vl-opts" role="%s">%s</div>' % ('group' if multi else 'radiogroup', h)

SCEN = 'In Lesson 1.3 the presenter says: “Your monthly loan repayment is another operating expense, so you’ll record the full amount here too.” The worked example adds the full $1,250 repayment ($1,000 principal + $250 interest) to operating expenses.'
WORKED = [('Rent', '$900'), ('Salaries', '$2,400'), ('Loan repayment', '$1,250'), ('Total operating expenses', '$4,550')]
def body(n):
    if n == 1:
        return opts(['Fail the lesson straight away', 'Check the claim against a current, authoritative source before scoring', 'Rewrite the statistic yourself', 'Ignore it, because statistics are the Educational Validator’s area'])
    if n == 2:
        return opts(['Where the issue is (lesson and timestamp)', 'Evidence that shows it', 'Your 0–4 score for the question', 'The correction you recommend', 'The creator’s personal contact details', 'Your personal opinion of the creator'], (0, 1, 2, 3), True)
    if n == 3:
        return '<div class="ra-sc"><span class="vd-k">Scenario · Lesson 1.3</span><p>%s</p></div>' % SCEN + opts(['The video’s colour grading makes the table hard to read.', 'The lesson teaches an incorrect accounting treatment, so learners would understate profit.', 'The lesson should be split into two shorter videos.', 'The quiz should have more questions.'], (1,))
    if n == 4:
        rows = ['Check it against a current, authoritative source', 'Find the claim and note the lesson and timestamp', 'Score the question and write the correction', 'Capture the moment as evidence']
        return '<ol class="ra-ord" aria-label="Steps in order">%s</ol>' % ''.join(
            '<li><span class="ra-grip" aria-hidden="true">%s</span><i>%d</i><span class="ra-ot">%s</span><span class="ra-ar"><button type="button" class="ra-ab up" aria-label="Move up"%s>%s</button><button type="button" class="ra-ab" aria-label="Move down"%s>%s</button></span></li>' % (
                ic('grip', 16), i + 1, t, ' disabled' if i == 0 else '', ic('down', 16), ' disabled' if i == 3 else '', ic('down', 16)) for i, t in enumerate(rows))
    if n == 5:
        rows = [('Whether a worked example’s numbers are correct', 'Subject Matter Validator'), ('Whether Quiz 1 measures the stated outcome', 'Assessment Validator'), ('Whether learners get enough practice before the quiz', '')]
        return '<div class="ra-mt">%s</div>' % ''.join('<div class="ra-mr"><span class="ra-mi"><i>%d</i>%s</span><span class="ra-sel%s" role="combobox" tabindex="0" aria-label="Choose a role">%s%s</span></div>' % (
            i + 1, a, '' if b else ' em', b or 'Choose a role', ic('chev', 16)) for i, (a, b) in enumerate(rows))
    if n == 6:
        ev = [('Lesson 1.3 · 06:32', '“Your monthly loan repayment is another operating expense, so you’ll record the full amount here too.”'),
              ('Worked example', 'Loan repayment (principal $1,000 + interest $250) … $1,250 · Total operating expenses $4,550'),
              ('Course overview', '“A practical introduction to managing money in a small business.”'), ('Lesson 1.2', 'Table of fixed and variable costs with four examples.')]
        return '<div class="ra-evg" role="radiogroup">%s</div>' % ''.join('<span class="ra-ev%s" role="radio" aria-checked="%s" tabindex="0"><span class="ra-evh"><span class="vd-k">%s</span><i class="ra-rd"></i></span><span class="ra-evt">%s</span></span>' % (
            ' on' if i == 0 else '', 'true' if i == 0 else 'false', a, b) for i, (a, b) in enumerate(ev))
    if n == 7:
        sc = [('4', 'Excellent'), ('3', 'Meets standard'), ('2', 'Needs improvement'), ('1', 'Major issues'), ('0', 'Does not meet')]
        return '''<div class="ra-scale" role="radiogroup" aria-label="Score">%s</div>
<span class="ds-opt on ra-crit" role="checkbox" aria-checked="true" tabindex="0"><span class="vo-cbx">%s</span><span><b>This is a critical issue</b><small>It must be fixed before approval</small></span></span>
<label class="ra-why"><span>Why? <small>Optional</small></span><textarea class="ds-in" rows="2">Learners would apply the wrong treatment and understate profit.</textarea></label>''' % (
            ''.join('<span class="ra-s%s" role="radio" aria-checked="%s" tabindex="0"><b>%s</b><small>%s</small></span>' % (' on' if k == '1' else '', 'true' if k == '1' else 'false', k, t) for k, t in sc), ck(11))
    if n == 8:
        return '''<label class="ra-sa"><textarea class="ds-in" rows="5" aria-label="Your answer">“The content seems wrong” doesn’t say where the problem is or what’s wrong, so the creator can’t act on it. Naming the lesson, the timestamp and the correct treatment gives them something they can fix.</textarea>
<span class="ra-saf"><span>1–2 sentences</span><b>212 / 300</b></span></label>'''
    if n == 9:
        tabs = ['Overview', 'Lesson 1.3 transcript', 'Worked example', 'Sources']
        return '''<div class="ra-art"><div class="ra-tabs" role="tablist">%s</div><div class="ra-doc" role="tabpanel"><span class="vd-k">Lesson 1.3 · worked example · monthly operating expenses</span><ul class="rt-tab">%s</ul>
<span class="ds-opt on ra-pick" role="radio" aria-checked="true" tabindex="0"><span class="vo-cbx">%s</span><span>Chosen as your answer</span></span></div></div>''' % (''.join('<button type="button" role="tab" class="%s" aria-selected="%s">%s%s</button>' % ('on' if t == 'Worked example' else '', 'true' if t == 'Worked example' else 'false', t, '<i class="ra-tdot"></i>' if t == 'Worked example' else '') for t in tabs),
            ''.join('<li%s><span>%s</span><b>%s</b></li>' % (' class="t"' if a.startswith('Total') else '', a, b) for a, b in WORKED), ck(11))
    if n == 29:
        return opts(['Withdraw the finding to keep the relationship positive', 'Keep the finding, cite your source and explain the correct treatment', 'Lower your score to 2 as a compromise', 'Ask the Educational Validator to decide'])

STEM = {1: ('A lesson states that “80% of small businesses fail because of poor bookkeeping” but gives no source. What should a Subject Matter Validator do first?', 'Select one answer'),
        2: ('Select everything that belongs in a well-documented SMV finding.', 'Select all that apply'),
        3: ('Which issue is most directly within the Subject Matter Validator’s scope?', 'Select one answer'),
        4: ('Put the steps for reviewing a technical claim in the right order.', 'Drag to reorder, or use the arrows'),
        5: ('Match each concern to the validator role best placed to review it.', 'Choose a role for each row'),
        6: ('Select the evidence that best supports this finding: “The course teaches an incorrect treatment of loan repayments.”', 'Select one'),
        7: ('Using the scenario from Lesson 1.3, what score should “Is the content accurate?” receive?', 'Choose a score'),
        8: ('In one or two sentences, explain why “the content seems wrong” is weaker than a finding that names the lesson, the timestamp and the correct treatment.', 'Short answer'),
        9: ('Look at the course artefacts. Which one gives the strongest evidence that learners would calculate profit incorrectly?', 'Open each artefact, then choose the one that answers the question'),
        29: ('A creator replies to your accuracy finding: “This is how my accountant does it.” What should you do?', 'Select one answer')}
KIND = dict((k, v[1]) for k, v in QF.items()); KIND[29] = 'Single choice'

def navgrid(cur, answered, flagged):
    cells = ''
    for k in range(1, 31):
        c = ('c' if k == cur else '') + (' a' if k in answered else '') + (' f' if k in flagged else '') + (' h' if k < cur - 3 else '')
        cells += '<a class="ra-n %s" href="%s" aria-label="Question %d%s">%d%s</a>' % (c.strip(), qf(k), k, ', flagged' if k in flagged else (', answered' if k in answered else ''), k, '<i></i>' if k in flagged else '')
    return cells

def qpage(n, answered, flagged, banner=''):
    a, f = len(answered), len(flagged)
    isf = n in flagged
    sa = ' <span class="ds-tag line ra-pp">Reviewed by a person</span>' if n == 8 else ''
    foot = '<div class="ra-qf">%s<span class="ra-qt"><button type="button" class="ra-fl%s" aria-pressed="%s">%s<span>%s</span></button><button type="button" class="ra-cl">Clear response</button></span>%s</div>' % (
        ghost('Previous', qf(n - 1), 'sm') if n > 1 else '<span class="ra-sp"></span>', ' on' if isf else '', 'true' if isf else 'false', FLAG, 'Flagged' if isf else 'Flag for review', btn('Next question', qf(n + 1), 'sm2'))
    return '''%s<div class="ra-x"><section class="ds-card ra-q ob-in"><div class="ra-qh"><span class="vl-k">Question %d of 30 · %s</span>%s%s</div>
<p class="ra-stem">%s</p><p class="ra-hint">%s</p>%s%s</section>
<aside class="ds-card ra-nav ob-in2" aria-label="Questions"><div class="ra-nh"><b>Questions</b><small>%d of 30 answered · %d flagged</small><a class="ds-link sm ra-rvl" href="RA-10-Review.dc.html">Review</a></div><div class="ra-bar"><i style="width: %d%%"></i></div>
<div class="ra-grid">%s</div><div class="ra-lg"><span><i class="a"></i>Answered</span><span><i class="f"></i>Flagged</span><span><i></i>Not answered</span></div>%s<p class="ra-nova">%sNova is off during the assessment</p></aside></div>''' % (
        banner, n, KIND[n], sa, '', STEM[n][0], STEM[n][1], body(n), foot, a, f, round(a * 100 / 30.0), navgrid(n, answered, flagged), ghost('Review answers', 'RA-10-Review.dc.html', 'sm ra-rb'), nova_av('xs'))

def upto(n, skip=()): return set(k for k in range(1, n) if k not in skip)
FL = {3}
def qn(n): return qpage(n, upto(n), FL if n > 3 else (FL if n == 3 else set()))

OFF = '<div class="ra-ban am ob-in"><span class="ra-bi">%s</span><span><b>You’re offline.</b> Answers are saved on this device and will sync when you reconnect. The timer keeps running.</span></div>' % ic('globe', 18)
TEN = '<div class="ra-ban am ob-in"><span class="ra-bi">%s</span><span><b>10 minutes left.</b> Unanswered questions score zero. Your answers submit automatically at 00:00.</span></div>' % ic('clock', 18)
A29 = upto(29, (17, 26))

# ---------------------------------------------------------------- review + dialogs
def review():
    ans = upto(31, (17, 26))
    tiles = ''
    for k in range(1, 31):
        st = 'f' if k in FL else ('a' if k in ans else 'u')
        tiles += '<a class="ra-rt %s" href="%s"><b>Q%d</b><small>%s</small></a>' % (st, qf(k), k, {'a': 'Answered', 'f': 'Answered · flagged', 'u': 'Not answered'}[st])
    return '''<div class="ra-rv"><div class="ra-rvh ob-in"><h1 class="vd-h1">Review your answers</h1><p class="vd-sub">Check anything flagged or unanswered before you submit.</p></div>
<div class="ra-st ob-in2"><div><small>Answered</small><b>28</b></div><div class="u"><small>Not answered</small><b>2</b></div><div class="f"><small>Flagged</small><b>1</b></div><div><small>Time left</small><b>24:10</b></div></div>
<section class="ds-card vd-card ob-in3"><div class="vd-ch"><h3>All questions</h3><span class="ra-z">%sUnanswered questions score zero.</span></div><div class="ra-rg">%s</div></section>
<div class="vl-foot ra-rvf">%s%s</div></div>''' % (ic('help', 14), tiles, ghost('Go to first unanswered', '#', 'sm'), btn('Continue to submit', 'RA-11-SubmitConfirm.dc.html', 'sm2'))

def dlg(icon, tone, title, text, acts, extra='', back='#'):
    return '''<a class="ra-scrim" href="%s" aria-label="Close"></a><div class="ra-dlg" role="dialog" aria-modal="true" aria-label="%s"><span class="ra-di %s">%s</span><h2>%s</h2><p>%s</p>%s<div class="ra-da">%s</div></div>''' % (
        back, title, tone, icon, title, text, extra, acts)

SUBMIT = dlg(ic('send', 22), 'cb', 'Submit your assessment?', 'Once submitted, you can’t change your answers.',
             ghost('Back to review', 'RA-10-Review.dc.html', 'sm') + btn('Submit assessment', 'RA-12-Submitted.dc.html', 'sm2'),
             '<ul class="ra-ds"><li><b>28</b><small>Answered</small></li><li class="u"><b>2</b><small>Not answered · score zero</small></li><li class="f"><b>1</b><small>Flagged</small></li></ul>', 'RA-10-Review.dc.html')
SFAIL = dlg(ic('warn', 22), 'am', 'We couldn’t submit yet', 'Your connection dropped while submitting. Your answers are safe on this device, so try again. The timer is still running (23:52 left).',
            ghost('Back to review', 'RA-10-Review.dc.html', 'sm') + btn('Try again', 'RA-12-Submitted.dc.html', 'sm2'), '', 'RA-10-Review.dc.html')
LEAVE = dlg(ic('lock', 22), 'cb', 'You can’t leave the assessment', 'Your attempt has started and the timer can’t be paused. If you close this window, the timer keeps running and your saved answers are submitted when time runs out.',
            ghost('Review and submit', 'RA-10-Review.dc.html', 'sm') + btn('Back to question 5', 'RA-Q5-Matching.dc.html', 'sm2'), '', 'RA-Q5-Matching.dc.html')
TUP = dlg(ic('clock', 22), 'gy', 'Time’s up', 'Your 60 minutes have ended. Your saved answers have been submitted automatically.',
          btn('See submission', 'RA-12b-SubmittedTimeUp.dc.html', 'sm2'), '<div class="ra-tu"><b>27 of 30</b><small>answered and submitted</small></div>', 'RA-12b-SubmittedTimeUp.dc.html')

XS = [('q%d' % n, qn(n)) for n in range(1, 10)] + [
    ('offline', qpage(6, upto(6), FL, OFF)), ('ten', qpage(29, A29, FL, TEN)), ('leave', qn(5) + LEAVE),
    ('timeup', qpage(29, A29, FL) + TUP), ('review', review()), ('submit', review() + SUBMIT), ('submitfail', review() + SFAIL)]
XT = {'q1': '58:40', 'q2': '56:02', 'q3': '52:47', 'q4': '49:30', 'q5': '46:15', 'q6': '43:08', 'q7': '39:55', 'q8': '35:20', 'q9': '31:04',
      'offline': '43:08', 'ten': '09:58', 'leave': '46:15', 'timeup': '00:00', 'review': '24:10', 'submit': '24:10', 'submitfail': '23:52'}
XJS = SHELL_JS + '''var XS = %s, XT = %s;
class Component extends DCLogic {
  renderVals() {
    var x = this.props.x || 'q1', v = {};
    XS.forEach(function (k) { v['x_'.concat(k)] = k === x; });
    v.tm = XT[x]; v.tmc = x === 'ten' ? 'am' : (x === 'timeup' ? 'end' : '');
    v.svOn = x !== 'offline' && x !== 'submitfail'; v.svOff = !v.svOn;
    v.tone = x === 'ten' ? 'am' : 'cb'; v.rootCls = 'v-app ra-exam';
    shellVals(this, v);
    return v;
  }
}''' % (json.dumps([k for k, _ in XS]), json.dumps(XT))
XRIGHT = '''<div class="ra-br"><sc-if value="{{svOn}}" hint-placeholder-val="{{ true }}"><span class="ra-sv">%sSaved</span></sc-if><sc-if value="{{svOff}}" hint-placeholder-val="{{ false }}"><span class="ra-sv off">%sSaved on this device</span></sc-if>
<span class="ra-tm {{tmc}}" role="timer" aria-label="Time left">%s<b>{{tm}}</b><small>left</small></span></div>''' % (ck(12), ic('globe', 13), ic('clock', 15))
XPROG = '<span class="ra-lk">%sCan’t leave until you submit</span>' % ic('lock', 13)
write('Exam.dc.html', doc('Validator · Role Assessment · exam mode · shared source', XBASE, xfocus('Role Assessment', '<span class="ra-ld">Subject Matter Validator</span><span class="ra-sd">SMV</span> · attempt 1 of 2', XRIGHT, ''.join(
    '<sc-if value="{{x_%s}}" hint-placeholder-val="{{ %s }}">%s</sc-if>' % (k, 'true' if k == 'q1' else 'false', h) for k, h in XS), XPROG, 'RA-S3-LeaveBlocked.dc.html'), XJS, (1440, 1000)))

# ================================================================ around the test (focus)
TOPICS = ['Subject Matter Validator responsibilities and authority', 'Role boundaries and cross-role escalation', 'Technical accuracy review', 'Completeness and professional relevance', 'Evaluating examples and applied content',
          'Technical claims, sources and evidence', 'Currency of industry practice', 'Evidence selection', 'Scoring and finding structure', 'Creator clarification and collaboration boundaries']
RULES = [('clock', 'The timer starts only when you confirm Begin now, and can’t be paused.'), ('lock', 'Once you begin, you can’t leave until you submit. If you close the window, the timer keeps running.'),
         ('check', 'Answers save automatically.'), ('path', 'You can go back and forward, and flag questions to review.'), ('send', 'When time runs out, your answers are submitted automatically.'),
         ('user', 'Complete it on your own. Don’t copy, photograph, record or share the content.')]
BANNED = ['Personal notes', 'External websites', 'Calculators', 'AI tools, including Nova', 'Other people', 'Screenshots or copy and paste']
CHECKS = [('Internet connection', 'Stable'), ('Browser', 'Supported'), ('Auto-save', 'Working'), ('Assessment access', 'Confirmed'), ('Full screen', 'Available'), ('Device time', 'In sync')]
ACKS = ['I understand the instructions.', 'I understand the timer can’t be paused and I can’t leave once I begin.', 'I’ll complete this on my own and won’t share its content.']

def stages3():
    return '<ol class="wt-st ra-3">%s</ol>' % ''.join('<li class="%s"><i>%s</i><div><b>%s</b><small>%s</small></div></li>' % ('done' if i < 2 else 'now', ck(12) if i < 2 else 3, a, b) for i, (a, b) in enumerate(
        [('Workspace walkthrough', '5 short videos'), ('Practice test', 'Untimed · instant feedback'), ('Role Assessment', 'Timed · 60 min · counts')]))

def intro(failed=False):
    checks = ''.join('<li class="%s"><span>%s</span><b>%s%s</b></li>' % ('x' if (failed and i == 0) else '', a, ic('x', 12) if (failed and i == 0) else ck(11), 'Unstable · reconnect to begin' if (failed and i == 0) else b) for i, (a, b) in enumerate(CHECKS))
    fail = '<div class="ra-rf"><p>%sReconnect to a stable connection, then check again. Don’t begin while your connection is unstable.</p>%s</div>' % (ic('warn', 15), ghost('Check again', 'RA-01-Intro.dc.html', 'xs')) if failed else ''
    acks = ''.join('<span class="ds-opt on" role="checkbox" aria-checked="true" tabindex="0"><span class="vo-cbx">%s</span><span>%s</span></span>' % (ck(11), a) for a in ACKS)
    go = '<span class="ds-btn ev-dis" aria-disabled="true"><span>Begin assessment</span></span>' if failed else btn('Begin assessment', 'RA-02-BeginConfirm.dc.html')
    facts = [('30', 'questions', '9 formats'), ('60', 'minutes', 'Live timer'), ('80%', 'to pass', 'Pass mark'), ('1 of 2', 'attempts', 'This is your first')]
    return '''<div class="ra-in">%s<div class="ra-ig"><div class="ra-im">
<div class="ob-in ra-ih"><h1 class="vd-h1">Role Assessment · Subject Matter Validator</h1><p class="vd-sub">Test what you’ve learned about the role, scoring and findings: 30 questions in nine formats, in one timed sitting.</p></div>
<div class="ra-facts ob-in2">%s</div>
<section class="ds-card vd-card ob-in3"><div class="vd-ch"><h3>What’s assessed</h3><span class="vd-k">Results after marking %s</span></div><ul class="ra-tp">%s</ul>
<span class="vd-k ra-fh">Question formats</span><div class="ra-fm">%s</div></section>
<section class="ds-card vd-card ob-in3"><div class="vd-ch"><h3>Rules</h3><span class="vd-k">Available until 14 Nov 2026 · 11:59 PM WAT</span></div><ul class="ra-ru">%s</ul>
<div class="ra-no"><span class="vd-k">Closed resource · not allowed</span><div>%s</div></div></section></div>
<aside class="ds-card ra-ready ob-in2"><div class="vd-ch"><h3>Before you begin</h3>%s</div><ul class="ra-ck">%s</ul>%s<span class="vd-k ra-ah">Confirm</span><div class="ra-ack">%s</div>%s</aside></div></div>''' % (
        stages3(), ''.join('<div><b>%s</b><span>%s</span><small>%s</small></div>' % f for f in facts),
        tip('29 questions are marked automatically. Short answers are reviewed by a person, usually within 2 working days.'),
        ''.join('<li>%s</li>' % t for t in TOPICS), ''.join('<span class="ds-tag line">%s</span>' % k for k in ['Single choice', 'Multiple choice', 'Best response', 'Ordering', 'Matching', 'Evidence selection', 'Score judgement', 'Short answer', 'Artefact review']),
        ''.join('<li><span class="ra-ri">%s</span><span>%s</span></li>' % (ic(i, 16), t) for i, t in RULES), ''.join('<span class="ra-ban2">%s%s</span>' % (ic('x', 12), b) for b in BANNED),
        '<span class="ds-tag amber">1 check failed</span>' if failed else tagv('All checks passed', 'green'), checks, fail, acks, go)

BEGIN = dlg(ic('clock', 22), 'cb', 'Begin your assessment?', 'Your 60-minute timer starts as soon as you begin and can’t be paused. You can’t leave until you submit.',
            ghost('Not yet', 'RA-01-Intro.dc.html', 'sm') + btn('Begin now', 'RA-Q1-Single.dc.html', 'sm2'),
            '<ul class="ra-ds"><li><b>30</b><small>Questions</small></li><li><b>60 min</b><small>Time limit</small></li><li><b>80%</b><small>To pass</small></li></ul>', 'RA-01-Intro.dc.html')

def emb(tone, icon, conf=False):
    return '<div class="ko-emb ko-v%s" aria-hidden="true">%s<span class="ko-halo"></span><span class="ko-disc">%s</span></div>' % ((' ' + tone) if tone else '', kit.conf() if conf else '', icon)

def out(e, pill, h1, sub, card, cta, links):
    return '<div class="id-out ra-out ob-in">%s%s<h1 class="vd-h1">%s</h1><p class="vd-sub">%s</p><div class="id-oc">%s</div><div class="id-cta">%s</div><p class="id-links">%s</p></div>' % (e, pill, h1, sub, card, cta, links)

def kv(rows): return '<dl class="ra-kv">%s</dl>' % ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % r for r in rows)

def submitted(tu=False):
    return out(emb('gy', ic('send', 28)), '<span class="ds-tag line lg"><i class="vd-pul gy"></i>Awaiting result</span>', 'Time’s up, your answers are in' if tu else 'Assessment submitted',
    ('Your saved answers were submitted automatically when the timer ended. ' if tu else 'Your answers are recorded. ') + 'We’ll notify you and send an email when your result is ready, usually within 2 working days.',
    '<div class="ra-mk"><div><b>29</b><small>marked automatically</small></div><div><b>1</b><small>short answer reviewed by a person</small></div></div>' +
    kv([('Assessment', 'SMV Role Assessment · SMVS-ASM 1.0'), ('Attempt', '1 of 2'), ('Submitted', '3 Nov 2026 · %s WAT' % ('15:05' if tu else '14:47')), ('Answered', '27 of 30' if tu else '28 of 30'), ('Time used', '60 min · time limit reached' if tu else '35 min 50 s'), ('Receipt', 'RA-SMV-261103-0847')]),
    btn('Back to dashboard', 'D-10-AwaitingResult.dc.html'), '<a href="RA-15-History.dc.html">View attempt history</a>')

BANDS = [('Responsibilities and authority', 3, 3, 'RT-SMV-0-Intro'), ('Role boundaries and escalation', 2, 1, 'RT-SMV-0-Intro'), ('Technical accuracy and completeness', 3, 2, 'RT-SMV-L1'),
         ('Examples and applied content', 2, 2, 'RT-SMV-L2'), ('Sources and evidence', 3, 1, 'RT-SMV-L4'), ('Scoring and findings', 3, 2, 'RT-SMV-L4')]
BW = {3: 'Strong', 2: 'Meets requirement', 1: 'Review recommended'}
def bands(fail=False):
    rows = ''
    for t, p, f, h in BANDS:
        lv = f if fail else p
        link = ('<a class="ds-link sm" href="%s.dc.html">%s</a>' % (h, 'Revisit intro' if h.endswith('Intro') else 'Revisit lesson %s' % h[-1])) if (fail and lv == 1) else ''
        rows += '<li class="l%d"><span class="ra-bt">%s</span><span class="ra-mtr" aria-hidden="true"><i></i><i></i><i></i></span><span class="ra-bw">%s</span>%s</li>' % (lv, t, BW[lv], link)
    return '<section class="ra-bd"><div class="ra-bdh"><b>How you did by topic</b>%s</div><ul%s>%s</ul></section>' % (tip('Topic guidance only. It isn’t a question-by-question answer key.'), ' class="fx"' if fail else '', rows)

def score(p, ok):
    r = ring(p, '%d%%' % p, 'your score', 'ras%d' % p, 120, ok)
    if not ok: r = r.replace('#5C86FF', '#F2B44B').replace('#1652F0', '#D68C14')
    return '<div class="ra-sc2">%s<div class="ra-sci"><div><small>Pass mark</small><b>80%%</b></div><div><small>Time used</small><b>%s</b></div><div><small>%s</small><b>%s</b></div></div></div>' % (r, '41 min' if ok else '35 min 50 s', 'Attempt' if ok else 'Attempts left', '2 of 2' if ok else '1')

PASSED = out(emb('', TICK, True), '<span class="ds-tag green lg">%sPassed · Subject Matter Validator</span>' % ck(12), 'You passed, Ada',
    'You’re now live for Data &amp; Analytics as a Subject Matter Validator. Turn on assignment offers to start receiving cases.',
    score(86, True) + bands(),
    btn('Turn on assignment offers', 'D-05-Activated.dc.html'), '<a href="QU-05-LiveEnabled.dc.html">View qualification status</a><a href="RA-15-History.dc.html">Attempt history</a>')
NOTPASSED = out(emb('am', ic('quiz', 28)), '<span class="ds-tag amber lg">Not passed yet</span>', 'You scored 72%',
    'You need 80% to pass, and you have one attempt left. Revisit the topics below first. The next qualification steps stay locked until you pass.',
    score(72, False) + bands(fail=True), btn('Retake the assessment', 'RA-01-Intro.dc.html'), '<a href="RT-SMV-0-Intro.dc.html">Review role training</a><a href="RA-15-History.dc.html">Attempt history</a>')
RESUME = out(emb('cb', ic('clock', 28)), '<span class="ds-tag blue lg"><i class="vd-pul"></i>In progress</span>', 'Your attempt is still running',
    'You started at 14:05 and the timer kept running while you were away. Answers you’d saved are still there.',
    '<div class="ra-sc2">%s<div class="ra-sci"><div><small>Started</small><b>14:05</b></div><div><small>Answered</small><b>12 of 30</b></div><div><small>Attempt</small><b>1 of 2</b></div></div></div>' % ring(64, '38:12', 'left', 'rars', 120),
    btn('Resume assessment', 'RA-Q4-Ordering.dc.html'), '')
USED = out(emb('gy', ic('lock', 28)), '<span class="ds-tag line lg">Locked</span>', 'Both attempts used',
    'You haven’t met the 80% pass mark yet. Go back through role training, and contact support to ask when you can apply for another attempt.',
    kv([('Attempt 1', '72% · not passed'), ('Attempt 2', '76% · not passed'), ('Pass mark', '80%')]),
    btn('Review role training', 'RT-SMV-0-Intro.dc.html'), '<a href="#">Contact support</a><a href="RA-15-History.dc.html">Attempt history</a>')

def history():
    rows = [('Attempt 1', False, '3 Nov 2026 · 14:47 WAT', '72%', '35 min 50 s', 'RA-14-NotPassed.dc.html'), ('Attempt 2', True, '10 Nov 2026 · 10:12 WAT', '86%', '41 min', 'RA-13-Passed.dc.html')]
    return '''<div class="ra-hi"><div class="ra-hrow ob-in"><div><h1 class="vd-h1">Attempt history</h1><p class="vd-sub">Role Assessment · Subject Matter Validator</p></div>%s</div>
<div class="ra-st ob-in2"><div><small>Status</small><b class="ok">Passed</b></div><div><small>Attempts used</small><b>2 of 2</b></div><div><small>Highest score</small><b>86%%</b></div><div><small>Pass mark</small><b>80%%</b></div></div>
<section class="ds-card vd-card ob-in3"><table class="ra-tb"><thead><tr><th>Attempt</th><th>Result</th><th>Submitted</th><th>Score</th><th>Time used</th><th><span class="ra-sr">Actions</span></th></tr></thead><tbody>%s</tbody></table></section>
<div class="ob-in4">%s</div></div>''' % (
        ghost('Back to dashboard', 'D-05-Activated.dc.html', 'sm'),
        ''.join('<tr><th scope="row">%s</th><td>%s</td><td>%s</td><td><b>%s</b></td><td>%s</td><td>%s</td></tr>' % (a, tagv('Passed', 'green') if ok else '<span class="ds-tag amber">Not passed</span>', d, s, t, ghost('View result', h, 'xs')) for a, ok, d, s, t, h in rows),
        kv([('Standard version', 'SMVS-ASM 1.0'), ('Time allowed', '60 minutes'), ('Questions', '30 in nine formats'), ('Support reference', 'RA-SMV-261103-0847')]))

AS = [('intro', intro()), ('failed', intro(True)), ('begin', intro() + BEGIN), ('resume', RESUME), ('used', USED),
      ('submitted', submitted()), ('submittedtu', submitted(True)), ('passed', PASSED), ('notpassed', NOTPASSED), ('history', history())]
AJS = SHELL_JS + '''var AS = %s;
class Component extends DCLogic {
  renderVals() {
    var a = this.props.a || 'intro', v = {};
    AS.forEach(function (k) { v['a_'.concat(k)] = k === a; });
    v.tone = {passed: 'ok', notpassed: 'am', used: 'gy', submitted: 'gy', submittedtu: 'gy', failed: 'am'}[a] || 'cb'; v.rootCls = 'v-app';
    v.aSub = /intro|failed|begin/.test(a) ? 'Step 3 of 3 · Role Assessment' : (a === 'history' ? 'Role Assessment · attempts' : 'Role Assessment · Subject Matter Validator');
    shellVals(this, v);
    return v;
  }
}''' % json.dumps([k for k, _ in AS])
write('Assessment.dc.html', doc('Validator · Role Assessment · shared source', BASE, xfocus('Workspace assessment', '{{aSub}}', '', ''.join(
    '<sc-if value="{{a_%s}}" hint-placeholder-val="{{ %s }}">%s</sc-if>' % (k, 'true' if k == 'intro' else 'false', h) for k, h in AS), '', 'D-02-Qualifying.dc.html'), AJS, (1440, 1100)))

# ---------------------------------------------------------------- boards
B = [('RA-01-Intro', 'Role Assessment · introduction', 'Assessment', {'a': 'intro'}), ('RA-01b-ReadinessFailed', 'Role Assessment · readiness check failed', 'Assessment', {'a': 'failed'}),
     ('RA-02-BeginConfirm', 'Role Assessment · begin confirmation', 'Assessment', {'a': 'begin'})]
B += [(QF[n][0], 'Question %d · %s' % (n, QF[n][1].lower()), 'Exam', {'x': 'q%d' % n}) for n in range(1, 10)]
B += [('RA-S1-Offline', 'Exam · offline, saved on this device', 'Exam', {'x': 'offline'}), ('RA-S2-TenMinutes', 'Exam · 10 minutes left', 'Exam', {'x': 'ten'}),
      ('RA-S3-LeaveBlocked', 'Exam · trying to leave', 'Exam', {'x': 'leave'}), ('RA-S4-TimeUp', 'Exam · time up, submitted', 'Exam', {'x': 'timeup'}),
      ('RA-10-Review', 'Review answers', 'Exam', {'x': 'review'}), ('RA-11-SubmitConfirm', 'Submit confirmation', 'Exam', {'x': 'submit'}), ('RA-11b-SubmitFailed', 'Submit failed', 'Exam', {'x': 'submitfail'}),
      ('RA-12-Submitted', 'Submitted · awaiting result', 'Assessment', {'a': 'submitted'}), ('RA-12b-SubmittedTimeUp', 'Submitted when time ran out', 'Assessment', {'a': 'submittedtu'}), ('RA-13-Passed', 'Result · passed', 'Assessment', {'a': 'passed'}),
      ('RA-14-NotPassed', 'Result · not passed', 'Assessment', {'a': 'notpassed'}), ('RA-15-History', 'Attempt history', 'Assessment', {'a': 'history'}),
      ('RA-16-Resume', 'Attempt in progress · resume', 'Assessment', {'a': 'resume'}), ('RA-17-AttemptsUsed', 'Both attempts used', 'Assessment', {'a': 'used'})]
H = json.load(open(os.path.join(HERE, 'vb6_h.json'))) if os.path.exists(os.path.join(HERE, 'vb6_h.json')) else {}
for code_, title, target, props in B:
    write(code_ + '.dc.html', wrapper(title + ' · Desktop', target, props, 1440, H.get(code_ + '.dc.html', 1100)))
    write(code_ + '-Mobile.dc.html', wrapper(title + ' · Mobile', target, props, 390, H.get(code_ + '-Mobile.dc.html', 1600)))
json.dump([[c, t, p] for c, t, _, p in B], open(os.path.join(HERE, 'vb6_boards.json'), 'w'))
print('ok', len(B), 'boards')
