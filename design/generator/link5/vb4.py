"""Link 5 · Batch 4: Validator orientation.

Orientation.dc.html  prop o: locked | welcome | back | restricted | overview | progress   — validator shell (Validation Centre)
Module.dc.html       props m (1–6) and t: overview | role | role2 | video | transcript | remember | commit | commitok | kcintro
                     | q (+ n 1–5, st '' | sel | wrong) | passed | retry | done      — focus mode, same anatomy as the lesson page
Client content kept (knowledge-check questions from vo_q.json); layouts designed from scratch.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from v5kit import *
from l4kit import field

QS = json.load(open(os.path.join(HERE, 'vo_q.json')))
BASE = (kit.KIT_CSS + '\n' + dash.DASH_CSS + l4kit.BASE_CSS + SHELL_CSS + FOCUS_CSS + open(os.path.join(HERE, 'vb1.css')).read() + open(os.path.join(HERE, 'vb1c.css')).read()
        + open(os.path.join(HERE, 'vb3.css')).read().replace('SCENE', SCENE).replace('.vf-main:has(.id-wrap){min-height:calc(100vh - 68px);box-sizing:border-box}', '').replace('.vf-root:has(.id-wrap) .vf-main{position:static}', '') + open(os.path.join(HERE, 'vb4.css')).read())
TICK = '<svg class="ko-tick" width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12.5 4.5 4.5L19 7.5" pathLength="1"></path></svg>'
def tagv(t, tone=''):
    return '<span class="ds-tag %s">%s%s</span>' % (tone, ck(11) if tone == 'green' else '', t)

MODS = [
 dict(k='Getting started', t='Welcome to Credalio Validation', s='Your role in building trusted learning.', d='5–8 min', ic='valid',
      lead='Understand the purpose of validation and the part you play in building trust in learning.',
      body=['Every course, certification and learning experience is a promise to the learner: that the knowledge is reliable, the learning is meaningful and the skills they gain can make a difference.',
            'As a Credalio Validator, you help keep that promise. You review learning against established standards, find what could be better and contribute to fair, evidence-based decisions.'],
      quote='You’re not here simply to approve or reject courses. You’re here to help establish the quality and credibility of learning.',
      learn=['Why Credalio validates learning experiences', 'What validators contribute to learning quality', 'Why fairness, evidence and independent judgment matter'],
      v=('Building Trust Through Validation', 'Your role in making learning more credible'), cap='An Educational Validator considers whether the lessons support the learning outcomes.',
      chap=[('00:00', 'Why trusted learning matters'), ('01:10', 'Independent quality review'), ('02:10', 'Three validator roles'), ('03:20', 'Evidence and standards'), ('04:20', 'What orientation covers')],
      rem=[('Trust begins with quality', 'Learners deserve accurate, meaningful and well-structured learning.'), ('Evidence guides decisions', 'Review what the content shows, not personal preferences.'), ('Independent judgment matters', 'Apply Credalio’s standards fairly and consistently.')]),
 dict(k='Your role', t='Understanding Your Validator Role', s='Your responsibilities and review boundaries.', d='7–10 min', ic='users',
      lead='Three areas of expertise. One shared commitment to trusted learning.',
      body=['Every course is reviewed through three perspectives: how it is taught, what it teaches and how learning is assessed.',
            'Each validator has a distinct responsibility, but all three work towards the same goal: learning that meets Credalio’s quality standards.'],
      v=('Three Roles. One Standard.', 'How validators work together'), cap='The Educational Validator focuses on how learning is designed.',
      chap=[('00:00', 'Introduction'), ('00:45', 'Educational Validator'), ('01:45', 'Subject Matter Validator'), ('02:45', 'Assessment Validator'), ('03:45', 'Lead Validator and teamwork')],
      rem=[('Different roles, shared purpose', 'Each validator brings a distinct perspective to learning quality.'), ('Review within your role', 'Use only the materials and tools assigned to your responsibilities.'), ('Your findings matter', 'Document clear, evidence-based findings that support the team’s decision.')]),
 dict(k='The validation process', t='How Course Validation Works', s='From assignment to final decision.', d='7–10 min', ic='path',
      lead='Follow a sample course through the validation process, from your first invitation to a completed review.',
      body=['Every validation begins with a course that is ready for independent review. When you’re selected, you get what you need to understand the work, check your availability and decide whether you can take part.',
            'Once you accept, you review the materials in a secure workspace, record your findings and work with the validation team when needed.'],
      v=('From Assignment to Decision', 'Your guide to the validation process'), cap='An invitation isn’t an accepted assignment until you accept it.',
      chap=[('00:00', 'Receiving an invitation'), ('01:00', 'Declaring conflicts'), ('01:50', 'The secure workspace'), ('03:00', 'Clarifying and collaborating'), ('04:10', 'Submitting and outcomes')],
      rem=[('Check before accepting', 'Confirm your expertise, availability and independence.'), ('Support findings with evidence', 'Review carefully and record what you observe.'), ('Follow the case workflow', 'Work within your role and contribute to the team’s decision.')]),
 dict(k='Quality standards', t='Validation Standards & Scoring', s='Evidence, CEI and quality tiers.', d='8–10 min', ic='badge',
      lead='Discover how Credalio evaluates learning quality, records evidence and reaches validation outcomes.',
      body=['Every learning experience is different, but the standards used to evaluate quality must stay consistent.',
            'Your job is to examine the evidence, apply the relevant criteria and explain your findings. Your assessment feeds the course’s overall quality evaluation.'],
      v=('Measuring What Matters', 'How evidence and scoring build trust'), cap='Every score should point back to evidence in the course.',
      chap=[('00:00', 'Why standards'), ('01:00', 'Recording evidence'), ('02:10', 'Scoring with criteria'), ('03:20', 'The CEI framework'), ('04:10', 'Gold, Silver and Bronze')],
      rem=[('Standards guide decisions', 'Apply the same relevant criteria consistently.'), ('Evidence supports scores', 'Every finding should be clear and justified.'), ('Quality is assessed together', 'Individual reviews contribute to the final course outcome.')]),
 dict(k='Collaboration', t='Collaboration & AI Assistance', s='Clarifications, meetings and responsible AI use.', d='7–10 min', ic='chat',
      lead='How validators communicate, resolve questions and use AI to support better reviews.',
      body=['Validation is a shared responsibility. Each validator reviews independently, and collaboration helps the team understand issues and reach well-supported decisions.',
            'You’ll use secure channels for team discussion, creator clarifications and coordinated meetings, and Nova to help you understand standards and write clearly.'],
      v=('Better Reviews, Together', 'How collaboration and AI support trusted validation'), cap='Clarifications go through the case, so everything stays documented.',
      chap=[('00:00', 'Why collaborate'), ('00:50', 'Team discussion'), ('01:40', 'Creator clarification'), ('02:40', 'Coordinated meetings'), ('03:40', 'AI assists, you decide')],
      rem=[('Collaborate with purpose', 'Keep discussions relevant to the validation case.'), ('Communicate professionally', 'Ask for clarification through approved channels.'), ('AI assists. You decide.', 'Always check AI suggestions before using them.')]),
 dict(k='Professional ethics', t='Ethics & Validator Readiness', s='Integrity, confidentiality and conduct.', d='8–10 min', ic='lock',
      lead='The ethical responsibilities that protect creators, learners and the credibility of every decision.',
      body=['Trust is built on more than knowledge. Your decisions can shape how learning is improved, recognised and offered to learners.',
            'That’s why every validator acts with honesty, independence and professional care, and handles creators’ original content responsibly.'],
      v=('The Responsibility Behind Trust', 'Integrity, independence and readiness'), cap='Judge the evidence, not the creator.',
      chap=[('00:00', 'Why ethics matter'), ('01:00', 'Impartiality'), ('02:00', 'Protecting content'), ('03:00', 'Conflicts of interest'), ('04:00', 'Getting ready for live work')],
      rem=[('Integrity comes first', 'Make fair, independent and evidence-based decisions.'), ('Protect what you review', 'Respect confidentiality and creators’ intellectual property.'), ('Readiness is earned', 'Finish the required training and assessment before live validation.')])]
FIRST_FB = {1: 'Validation checks a course against established learning-quality standards. Price, search ranking and enrolment are never part of it.',
            2: 'The Educational Validator reviews learning design: how lessons are organised and whether they support the stated outcomes.',
            3: 'Before accepting, check you have the right expertise, time and independence for the case.',
            4: 'Shared standards make reviews consistent and fair, whoever the validator is.',
            5: 'Raise it with the team through the case discussion. Accuracy belongs to the Subject Matter Validator.',
            6: 'Declare the relationship and decline. Independence comes before any single case.'}

# ================================================================ module page (focus mode)
TABS = ['Overview', 'Video lesson', 'What to remember', 'Knowledge check']
def tabs(m, on):
    st = lambda i: 'now' if i == on else ('done' if i < on else ('lock' if i == 3 else 'to'))
    return '<div class="vl-tabs vo-tabs" role="tablist">%s</div>' % ''.join(
        '<a role="tab" href="VO-M%d-%s.dc.html" class="%s" aria-selected="%s">%s%s</a>' % (m, ['1-Overview', '2-Video', '3-Remember', '4-KCIntro'][i], st(i), 'true' if i == on else 'false',
                                                                                   ck(11) if st(i) == 'done' else (ic('lock', 12) if st(i) == 'lock' else ''), t) for i, t in enumerate(TABS))

def mhead(m, status):
    M = MODS[m - 1]
    return '''<div class="vo-mh"><div class="vo-mn" aria-hidden="true">%02d</div><div><span class="vl-k">%s</span><h1 class="vd-h1">%s</h1><p class="vd-sub">%s</p>
<div class="vl-meta"><span class="ds-tag line">%s%s</span>%s</div></div></div>''' % (m, M['k'], M['t'], M['lead'], ic('clock', 12), M['d'], status)

def module_rail(m, on):
    steps = [('Overview', 'What you’ll learn'), ('Video lesson', 'About 5 minutes'), ('What to remember', '3 key points'), ('Knowledge check', '5 questions')]
    st = lambda i: 'done' if i < on else ('now' if i == on else 'to')
    return '<aside class="vo-rail"><span class="vd-k">In this module</span><ol>%s</ol><p class="vo-saved">%sProgress saved</p></aside>' % (
        ''.join('<li class="%s"><i>%s</i><div><b>%s</b><small>%s</small></div></li>' % (st(i), ck(11) if st(i) == 'done' else i + 1, a, b) for i, (a, b) in enumerate(steps)), ck(11))

def mpage(m, on, status, main, foot):
    return '<div class="vo-wrap">%s<div class="vo-main">%s%s%s<div class="vl-foot">%s</div></div></div>' % (module_rail(m, on), mhead(m, status), tabs(m, on), main, foot)

INPROG = '<span class="ds-tag blue"><i class="vd-pul"></i>In progress</span>'
def special(m, open_role='ev'):
    if m == 2:
        R = [('ev', 'Educational Validator', 'Learning design', 'Is the learning experience well designed?', 'Reviews learning outcomes, lesson structure, clarity and how activities support the intended skills.', 'Checks whether the budgeting lessons and activities help learners build the stated skills.', 'Educational findings, evidence and rubric scores', 'path'),
             ('sm', 'Subject Matter Validator', 'Content expertise', 'Is the content accurate and reliable?', 'Reviews the accuracy and depth of the subject: explanations, calculations, examples and level.', 'Checks that the financial explanations, calculations and examples are correct and current.', 'Subject findings, evidence and rubric scores', 'target'),
             ('av', 'Assessment Validator', 'Skills and assessment', 'Does the assessment measure the skill?', 'Reviews whether questions, practical tasks and scoring really measure the intended outcomes.', 'Checks that the final task shows whether learners can actually build a budget.', 'Assessment findings, evidence and rubric scores', 'quiz')]
        cards = ''.join('<details class="vo-role%s"%s><summary>%s<div><span class="vd-k">%s</span><b>%s</b></div>%s</summary><div class="vo-rb"><p class="vo-rq">%s</p><p>%s</p><div class="vo-ex"><span class="vd-k">Personal budgeting example</span><p>%s</p></div><p class="vo-out"><b>Review output</b> %s</p></div></details>' % (
            ' on' if k == open_role else '', ' open' if k == open_role else '', chip_ic(i), cat, t, ic('down', 16), q, d, ex, out) for k, t, cat, q, d, ex, out, i in R)
        return '''<section class="ds-card vd-card"><div class="vd-ch"><h3>Meet the three validator roles</h3><span class="vd-k">Tap a role to open it</span></div><div class="vo-roles">%s</div>
<p class="vo-who">%s<span>Your approved role: <b>Educational Validator</b></span>%s<span class="vo-wlead">Who leads a case?%s</span></p>
</section>''' % (cards, chip_ic('path', 'ok'), tagv('Approved', 'green'), tip('The highest-ranked eligible validator on the case becomes the Lead Validator. They coordinate the team and bring findings together.'))
    if m == 3:
        S = [('Receive assignment', 'An invitation appears in your workspace. It isn’t accepted until you accept it.'), ('Review and declare', 'Check your expertise and time, and declare any conflict of interest.'),
             ('Accept and open the workspace', 'Work in the secure workspace. Never download or share protected content.'), ('Review and record findings', 'Examine the materials, record evidence and apply the criteria.'),
             ('Clarify and collaborate', 'Ask through the case, discuss with your team, join meetings if needed.'), ('Submit your review', 'Submit your independent assessment once it’s complete.'), ('Final outcome', 'The Lead Validator brings the team’s findings together under Credalio’s rules.')]
        return '<section class="ds-card vd-card"><div class="vd-ch"><h3>The validation journey' + tip('Training example: Introduction to Personal Budgeting. These steps explain the process only; nothing here opens a live case.') + '</h3><span class="vd-k">7 stages, from invitation to outcome</span></div><ol class="vo-jr">%s</ol></section>' % (''.join('<li><i>%d</i><div><b>%s</b><small>%s</small></div></li>' % (n + 1, a, b) for n, (a, b) in enumerate(S)))
    if m == 4:
        return '''<section class="ds-card vd-card"><div class="vd-ch"><h3>From evidence to outcome</h3></div>
<div class="vo-flow3"><div><i>1</i><b>Review</b><small>Examine evidence</small></div><span class="vo-ar">%s</span><div><i>2</i><b>Score</b><small>Apply criteria</small></div><span class="vo-ar">%s</span><div><i>3</i><b>Outcome</b><small>Determine quality</small></div></div>
<span class="vd-k vo-tk">Quality tiers%s</span><div class="vo-tiers"><div class="t g"><span class="vo-med"></span><b>Gold</b><small>Excellent quality</small></div><div class="t s"><span class="vo-med"></span><b>Silver</b><small>Strong quality</small></div><div class="t b"><span class="vo-med"></span><b>Bronze</b><small>Meets standards</small></div></div>
<div class="vo-efr"><div><span class="vd-k">Evidence</span><p>The outcome “create a monthly budget” has no matching practice activity.</p></div><div><span class="vd-k">Finding</span><p>Learners have no chance to practise the intended skill.</p></div><div><span class="vd-k">Recommendation</span><p>Add an activity where learners prepare a monthly budget.</p></div></div></section>''' % (ic('arrowr', 18), ic('arrowr', 18), tip('Thresholds and mandatory criteria are set by the approved framework. You never choose a tier yourself.'))
    if m == 5:
        C = [('chat', 'Team discussion', 'Discuss findings with the assigned validators', 'Validators only · internal'), ('send', 'Creator clarification', 'Ask for missing information or evidence', 'Linked to the case · documented'), ('cal', 'Coordinated meetings', 'Resolve open issues in a scheduled meeting', 'Arranged by the Lead Validator')]
        return '''<section class="ds-card vd-card"><div class="vd-ch"><h3>How collaboration works</h3></div><div class="vo-ch3">%s</div></section>
<section class="ds-card nova-card vd-card vo-ai"><div class="vd-ch"><h3>Nova assists. You decide.</h3>%s</div>
<div class="vo-ba"><div class="vo-b"><span class="vd-k">Before</span><p>“The budgeting activity isn’t good enough.”</p></div><span class="vo-sp">%s<small>Nova suggests clearer wording</small></span><div class="vo-a"><span class="vd-k">After</span><p>“The course doesn’t give learners enough practical activities to show the stated budgeting outcome.”</p></div></div>
<ul class="vo-can"><li class="y">%s<span>Explain a scoring criterion</span></li><li class="y">%s<span>Structure a clarification request</span></li><li class="y">%s<span>Suggest clearer wording for findings</span></li><li class="n">%s<span>Make scoring or approval decisions for you</span></li></ul></section>''' % (
            ''.join('<div class="vo-c">%s<b>%s</b><small>%s</small><span class="ds-tag line">%s</span></div>' % (chip_ic(i), a, b, c) for i, a, b, c in C), nova_av('sm'), SPARK, ck(11), ck(11), ck(11), ic('x', 12))
    if m == 6:
        R = [('Be impartial', 'Judge the evidence, not the creator.'), ('Protect content', 'Keep learning materials secure.'), ('Disclose conflicts', 'Declare anything affecting independence.'), ('Act professionally', 'Communicate respectfully.')]
        return '<section class="ds-card vd-card"><div class="vd-ch"><h3>Your professional responsibilities</h3></div><div class="vo-r4">%s</div></section>' % ''.join('<div><i>%02d</i><b>%s</b><small>%s</small></div>' % (n + 1, a, b) for n, (a, b) in enumerate(R))
    return ''

def overview(m, role='ev'):
    M = MODS[m - 1]
    learn = ('<div class="vo-learn"><span class="vd-k">By the end, you’ll understand</span><ul>%s</ul></div>' % ''.join('<li>%s<span>%s</span></li>' % (ck(12), x) for x in M['learn'])) if M.get('learn') else ''
    quote = ('<blockquote class="vo-q">%s</blockquote>' % M['quote']) if M.get('quote') else ''
    main = '''<section class="ds-card vd-card vo-ov"><div class="vo-ovt">%s%s%s</div>
<a class="vo-vthumb" href="VO-M%d-2-Video.dc.html"><span class="vo-play">%s</span><b>%s</b><small>%s · 5:00 · captions</small></a></section>%s''' % (
        ''.join('<p>%s</p>' % p for p in M['body']), quote, learn, m, PLAY, M['v'][0], M['v'][1], special(m, role))
    return mpage(m, 0, INPROG, main, ghost('All modules', 'VO-05-OverviewProgress.dc.html', 'sm') + btn('Watch the video', 'VO-M%d-2-Video.dc.html' % m, 'sm2'))

PLAY = '<svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5.5v13a1 1 0 0 0 1.5.86l10.5-6.5a1 1 0 0 0 0-1.72L9.5 4.64A1 1 0 0 0 8 5.5z"></path></svg>'
PAUSE = '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><rect x="6" y="5" width="4" height="14" rx="1.2"></rect><rect x="14" y="5" width="4" height="14" rx="1.2"></rect></svg>'
def video(m, transcript=False):
    M = MODS[m - 1]
    frame = '''<div class="vl-frame"><div class="vl-scene" aria-hidden="true"><span class="vl-sc s1"><b>Personal Budgeting</b><small>Lesson 3 · Saving goals</small><i></i><i></i><i class="s"></i></span><span class="vl-sc s2">%s<b>Outcome met?</b><small>Lesson supports outcome 2</small></span><span class="vl-sc s3">%sModule %d</span></div>
<p class="vl-cap">%s</p><div class="vl-ctl"><button type="button" class="vl-play" aria-label="Pause">%s</button><span class="vl-t">2:10 / 5:00</span><div class="vl-prog"><i style="width: 43%%"></i><b style="left: 43%%"></b></div><span class="vl-cc">CC</span><span class="vl-cc">1×</span><span class="vl-cc">%s</span></div></div>''' % (
        ck(14), av(M1, 'EV', 26), m, M['cap'], PAUSE, ic('layers', 14))
    chap = '<ol class="vo-chap">%s</ol>' % ''.join('<li class="%s"><span>%s</span><b>%s</b></li>' % ('d' if n < 2 else ('n' if n == 2 else ''), t, c) for n, (t, c) in enumerate(M['chap']))
    side = ('<section class="ds-card vd-card vo-tr"><div class="vd-ch"><h3>Transcript</h3><a class="ds-link sm" href="VO-M%d-2-Video.dc.html">Hide</a></div><div class="vo-trl">%s</div></section>' % (
        m, ''.join('<p class="%s"><span>%s</span>%s</p>' % ('n' if n == 2 else '', t, x) for n, (t, x) in enumerate([(M['chap'][0][0], 'Welcome. In the next five minutes we’ll look at “%s”.' % M['t']), (M['chap'][1][0], M['body'][0]), (M['chap'][2][0], M['cap']), (M['chap'][3][0], M['rem'][1][1])])))) if transcript else (
        '<section class="ds-card vd-card"><div class="vd-ch"><h3>Chapters</h3><span class="vd-k">5 parts</span></div>%s</section>' % chap)
    main = '''<div class="vo-vid"><div>%s<div class="vl-vt"><div><b>%s</b><small>%s · about 5 minutes</small></div>%s</div>
<p class="vl-gate">%sWatched 43%%. The knowledge check opens when the video finishes.</p></div>%s</div>''' % (
        frame, M['v'][0], M['v'][1], ('<a class="ds-link sm" href="VO-M%d-2b-Transcript.dc.html">Show transcript</a>' % m) if not transcript else '', ic('lock', 14), side)
    return mpage(m, 1, INPROG, main, ghost('Back to overview', 'VO-M%d-1-Overview.dc.html' % m, 'sm') + btn('Next: What to remember', 'VO-M%d-3-Remember.dc.html' % m, 'sm2'))

COMMIT = T = None
def remember(m, commit=None):
    M = MODS[m - 1]
    cards = '<div class="vo-rem">%s</div>' % ''.join('<div class="vo-rc"><i>%02d</i><b>%s</b><p>%s</p></div>' % (n + 1, a, b) for n, (a, b) in enumerate(M['rem']))
    extra = ''
    if commit is not None:
        extra = '''<section class="ds-card vd-card vo-commit%s"><div class="vo-cm">%s<div><span class="vd-k">Your validator commitment</span><b>Trust begins with professional responsibility</b></div></div>
<div class="jn-agree%s"><span class="jn-cb" role="checkbox" aria-checked="%s">%s</span><span>I understand my responsibility to act fairly, protect confidential information, respect creators’ rights and follow Credalio’s validation standards.</span></div>
<small class="vo-cn">This is recorded with your orientation, with the date.</small></section>''' % (' on' if commit else '', chip_ic('valid'), ' on' if commit else '', 'true' if commit else 'false', ck(12))
    nxt = btn('Continue to the knowledge check', 'VO-M%d-4-KCIntro.dc.html' % m, 'sm2') if commit is not False else '<span class="ds-btn sm2 ev-dis" aria-disabled="true"><span>Continue to the knowledge check</span></span>'
    main = '%s<p class="vo-vd">%sVideo completed · 5:00 watched</p>%s' % (cards, ck(12), extra)
    return mpage(m, 2, '<span class="ds-tag blue"><i class="vd-pul"></i>Knowledge check next</span>', main, ghost('Back to the video', 'VO-M%d-2-Video.dc.html' % m, 'sm') + nxt)

def kcintro(m):
    M = MODS[m - 1]
    main = '''<section class="ds-card vo-kci"><div class="vo-kv" aria-hidden="true"><span class="vo-kb">%s</span><i></i><i></i><i></i><i></i><i></i></div>
<div><span class="vl-k">Module %d · Knowledge check</span><h2>Let’s check what you’ve learned</h2><p>Five short questions on this module. You’ll see an explanation after each answer.</p>
<ul class="vo-kf"><li><b>5</b><small>questions</small></li><li><b>3 min</b><small>about</small></li><li><b>4 of 5</b><small>to pass</small></li><li><b>Retry</b><small>any time</small></li></ul>
<p class="vo-kn">Your results don’t affect your score or earnings%s</p></div></section>''' % (ic('quiz', 30), m, tip('Nova pauses during the check, so your answers are your own.'))
    return mpage(m, 3, '<span class="ds-tag blue"><i class="vd-pul"></i>Knowledge check</span>', main, ghost('Back to the module', 'VO-M%d-1-Overview.dc.html' % m, 'sm') + btn('Start the check', 'VO-M%d-Q1.dc.html' % m, 'sm2'))

def question(m, n, st='', q=None, nxt=None, fb0=None):
    q = q or QS['VO-M%d-Q%d' % (m, n)]
    head = [h for h in q['head'] if h not in ('Select one answer.', 'Select all that apply.', 'True or false?')]
    hint = {'single': 'Select one answer', 'multi': 'Select all that apply', 'tf': 'True or false'}[q['kind']]
    if not st:
        st = 'wrong' if q['fb'] and q['fb'][0].startswith('Not quite') else 'right'
    sel = st == 'sel'
    picked = q['c'] if st in ('right', 'sel') else [i for i in range(len(q['o'])) if i not in q['c']][:1]
    opts = ''
    for i, o in enumerate(q['o']):
        cls = ''
        tag = ''
        if sel and i in picked: cls = ' on'; tag = '<span class="vl-ya">%sSelected</span>' % ck(11)
        elif st == 'right' and i in q['c']: cls = ' on ok'; tag = '<span class="vl-ya">%sYour answer</span>' % ck(11)
        elif st == 'wrong' and i in picked: cls = ' bad'; tag = '<span class="vl-ya bad">Your answer</span>'
        elif st == 'wrong' and i in q['c']: cls = ' ok'; tag = '<span class="vl-ya ok">%sCorrect answer</span>' % ck(11)
        mark = ('<span class="vo-cbx">%s</span>' % ck(11)) if q['kind'] == 'multi' else ('<b class="vl-l rd"></b>' if q['kind'] == 'tf' else '<b class="vl-l">%s</b>' % 'ABCD'[i])
        opts += '<span class="ds-opt%s" role="%s" aria-checked="%s">%s<span>%s</span>%s</span>' % (cls, 'checkbox' if q['kind'] == 'multi' else 'radio', 'true' if 'on' in cls else 'false', mark, o, tag)
    fbt = [x for x in q['fb'] if not x.startswith('[') and x not in ('Correct!', 'Not quite.')]
    expl = fbt[0] if fbt else (fb0 if fb0 else FIRST_FB.get(m, ''))
    fb = '' if sel else ('<div class="vl-fb%s"><span class="vl-fbi">%s</span><div><b>%s</b><p>%s</p></div></div>' % (
        ' no' if st == 'wrong' else '', ck(16, 3) if st != 'wrong' else ic('help', 16, 2.2), 'Correct' if st != 'wrong' else 'Not quite', expl))
    dots = ''.join('<i class="%s"></i>' % ('d' if k < n - 1 else ('n' if k == n - 1 else '')) for k in range(5))
    mt = ('Module %d · %s' % (m, MODS[m - 1]['t'])) if m else ''
    main = '''<section class="ds-card vl-sec kc vo-qs"><div><span class="vo-qm">%s</span><div class="vo-qh"><span class="vl-k">Question %d of 5</span><span class="vl-lp q">%s</span><span class="vl-pzc">%s<span>Nova paused</span></span></div><p class="vo-hint">%s</p>
<p class="vl-q">%s</p><div class="vl-opts" role="%s">%s</div>%s</div></section>''' % (mt, n, dots, nova_av('xs'), hint, ' '.join(head), 'group' if q['kind'] == 'multi' else 'radiogroup', opts, fb)
    nxt = nxt or (('VO-M%d-Q%d.dc.html' % (m, n + 1)) if n < 5 else ('VO-M%d-Passed.dc.html' % m))
    btxt = 'Check answer' if sel else ('Next question' if n < 5 else 'See my result')
    return '<div class="vo-qwrap">%s<div class="vl-foot">%s%s</div></div>' % (main, ghost('Previous question', '#', 'sm') if n > 1 else '<span></span>', btn(btxt, nxt, 'sm2'))

def result(m, ok):
    emb = '<div class="ko-emb ko-v%s" aria-hidden="true">%s<span class="ko-halo"></span><span class="ko-disc">%s</span></div>' % ('' if ok else ' am', kit.conf() if ok else '', TICK if ok else ic('quiz', 28))
    score = '5 / 5' if ok else '3 / 5'
    ring_ = ring(100 if ok else 60, score.replace(' ', ''), 'correct', 'vor%d%s' % (m, ok), 120, ok).replace('#5C86FF', '#F2B44B').replace('#1652F0', '#D68C14') if not ok else ring(100, '5/5', 'correct', 'vor%d%s' % (m, ok), 120, True)
    if m == 6 and ok:
        return '''<div class="id-out ob-in">%s<span class="ds-tag green lg">%sAll six modules done</span><h1 class="vd-h1">You’ve completed orientation</h1><p class="vd-sub">Next: training for your validator role, then the workspace assessment.</p>
<div class="id-oc"><div class="vo-six">%s<span class="cm">%s<small>Commitment</small></span></div><p class="vo-nxl">Next · role training%s</p></div>
<div class="id-cta">%s</div><p class="id-links"><a href="VO-05-OverviewProgress.dc.html">Back to orientation</a></p></div>''' % (
            emb, ck(12), ''.join('<span class="d">%s<small>Module %d</small></span>' % (ck(11), k + 1) for k in range(6)), ck(11), tip('Live validation stays locked until role training, the workspace assessment and final authorization are complete.'), btn('Continue to role training', 'RT-01-Pathways.dc.html'))
    nxt = MODS[m]['t'] if m < 6 else ''
    return '''<div class="id-out ob-in">%s%s<h1 class="vd-h1">%s</h1><p class="vd-sub">%s</p>
<div class="id-oc vo-res">%s<div><b>%s</b><small>4 correct answers needed to pass</small>%s</div></div>
<div class="id-cta">%s</div><p class="id-links">%s</p></div>''' % (
        emb, ('<span class="ds-tag green lg">%sModule %d complete</span>' % (ck(12), m)) if ok else '<span class="ds-tag amber lg">Retry needed</span>',
        'Well done, Ada' if ok else 'You’re nearly there', ('You’ve shown you understand “%s”.' % MODS[m - 1]['t']) if ok else 'You need 4 of 5. Review the two you missed, then try again. There’s no limit on attempts.',
        ring_, 'Passed' if ok else '3 of 5 correct', ('<span class="vo-nxt">Next · Module %d: %s</span>' % (m + 1, nxt)) if ok and m < 6 else '',
        btn('Continue to Module %d' % (m + 1), 'VO-M%d-1-Overview.dc.html' % (m + 1)) if ok else btn('Try again', 'VO-M%d-Q1.dc.html' % m),
        '<a href="VO-05-OverviewProgress.dc.html">Back to orientation</a>' if ok else '<a href="VO-M%d-Q2.dc.html">See the questions you missed</a><a href="VO-M%d-1-Overview.dc.html">Review Module %d</a>' % (m, m, m))

# ---------------------------------------------------------------- module board list
MSTATES = []
for m in range(1, 7):
    MSTATES += [('%d-ov' % m, overview(m)), ('%d-video' % m, video(m)), ('%d-tr' % m, video(m, True)), ('%d-kci' % m, kcintro(m)), ('%d-pass' % m, result(m, True)), ('%d-retry' % m, result(m, False))]
    MSTATES += [('%d-rem' % m, remember(m))] if m < 6 else [('6-rem', remember(6, False)), ('6-remok', remember(6, True))]
    for n in range(1, 6):
        MSTATES.append(('%d-q%d' % (m, n), question(m, n)))
MSTATES += [('2-ovsm', overview(2, 'sm')), ('2-ovav', overview(2, 'av')), ('1-q2sel', question(1, 2, 'sel')), ('1-q2wrong', question(1, 2, 'wrong'))]
MJS = SHELL_JS + '''var MS = %s;
class Component extends DCLogic {
  renderVals() {
    var s = this.props.s || '1-ov', v = {};
    MS.forEach(function (k) { v['s_'.concat(k.replace('-', '_'))] = k === s; });
    var m = s.split('-')[0];
    v.tone = /retry/.test(s) ? 'am' : (/pass/.test(s) ? 'ok' : 'cb'); v.rootCls = 'v-app';
    v.mTitle = 'Validator orientation'; v.mSub = 'Module '.concat(m, ' of 6');
    v.askOn = !/q[0-9]|pass|retry/.test(s);
    var mm = parseInt(m, 10), done = /pass/.test(s) ? mm : mm - 1;
    [1, 2, 3, 4, 5, 6].forEach(function (k) { v['b'.concat(k)] = k <= done ? 'd' : (k === mm ? 'n' : ''); });
    shellVals(this, v);
    return v;
  }
}''' % json.dumps([k for k, _ in MSTATES])
MBODY = ''.join('<sc-if value="{{s_%s}}" hint-placeholder-val="{{ %s }}">%s</sc-if>' % (k.replace('-', '_'), 'true' if k == '1-ov' else 'false', h) for k, h in MSTATES)
MPROG = '<span class="vo-bp">%s</span>' % ''.join('<i></i>' for _ in range(6))
MPROG = '<span class="vo-bp" aria-label="Orientation progress">%s</span>' % ''.join('<i class="{{b%d}}"></i>' % k for k in range(1, 7))
ASKB = '<sc-if value="{{askOn}}" hint-placeholder-val="{{ true }}"><button type="button" class="vl-ask">%s<span>Ask Nova</span></button></sc-if>' % SPARK
write('Module.dc.html', doc('Validator · orientation module · shared source', BASE, focus('{{mTitle}}', '{{mSub}}', ASKB, MBODY, MPROG, 'VO-05-OverviewProgress.dc.html'), MJS, (1440, 1100)))

# ================================================================ orientation hub (shell)
JOURNEY = [('Orientation', '6 modules · about 45 min', 'play'), ('Role training', 'Lessons for your approved role', 'path'), ('Workspace assessment', 'Practice, then the timed test', 'layers')]
def mlist(done):
    h = ''
    for i, M in enumerate(MODS):
        st = 'done' if i < done else ('now' if i == done else 'lock')
        act = ghost('Review', 'VO-M%d-1-Overview.dc.html' % (i + 1), 'xs') if st == 'done' else (ghost('Open', 'VO-M%d-1-Overview.dc.html' % (i + 1), 'xs') if st == 'now' else '<span class="vo-lk" title="Opens after Module %d">%s</span>' % (i, ic('lock', 15)))
        h += '<li class="vo-ml %s"><span class="vo-mi">%s</span><div class="vo-mb"><span class="vd-k">Module %d · %s</span><b>%s</b><small>%s</small></div>%s</li>' % (
            st, ck(14) if st == 'done' else '%02d' % (i + 1), i + 1, M['d'].split('–')[0] + ' min', M['t'], M['s'], act)
    return h
def hub(done):
    pct = int(round(100.0 * done / 6))
    nxt = MODS[done]
    return head('Validation Centre · Orientation', 'Learn to validate with confidence', 'Credalio’s standards, how a review works, and what to expect in your first case.', '') + '''
<section class="ds-card vd-focus vo-hub ob-in2"><div class="vo-hr">%s<div><b>%d of 6 modules</b><small>About %d minutes left · progress saved</small></div></div>
<div class="vo-up"><span class="vd-k">%s</span><b>Module %d · %s</b><small>%s · about %s</small>%s</div></section>
<div class="vo-hg ob-in3"><section class="ds-card vd-card"><div class="vd-ch"><h3>Your modules</h3><span class="vd-k">Each: overview, short video, key points, 5-question check</span></div><ol class="vo-mlist">%s</ol></section>
<aside class="vo-side"><section class="ds-card vd-card vo-next"><div class="vd-ch"><h3>After orientation</h3></div><ol class="rq-mini v">%s</ol></section>
<section class="ds-card vd-card vo-help">%s<div><b>Need help?</b><small>Our support team can help with anything in orientation.</small></div>%s</section></aside></div>''' % (
        ring(pct, '%d%%' % pct, 'done', 'voh%d' % done, 104), done, sum(int(M['d'].split('–')[0]) for M in MODS[done:]) + 5,
        'Start here' if done == 0 else 'Up next', done + 1, nxt['t'], nxt['s'], nxt['d'].split('–')[0] + ' min', btn('Begin Module 1' if done == 0 else 'Continue Module %d' % (done + 1), 'VO-M%d-1-Overview.dc.html' % (done + 1), 'sm2'),
        mlist(done), ''.join('<li><i>%d</i><b>%s</b><small>%s</small></li>' % (n + 1, a, b) for n, (a, b) in enumerate([('Role training', 'Your approved roles'), ('Workspace assessment', 'Walkthrough, practice, timed test'), ('Live', 'After final authorization')])),
        chip_ic('help'), ghost('Contact support', '#', 'xs'))

def welcome(back):
    return '''<section class="vo-wel ob-in"><div class="vo-wl"><span class="ds-tag %s">%s</span><h1 class="vd-h1">%s</h1><p class="vd-sub">%s</p>%s<div class="vd-fa">%s%s</div></div>
<div class="vo-wv" aria-hidden="true"><div class="vo-card c1"><span class="vd-k">Lesson 3 · Budgeting</span><b>Saving goals</b><i></i><i></i><i class="s"></i></div><div class="vo-chip k1">%sOutcome supported</div><div class="vo-chip k2"><i class="vd-pul am"></i>Evidence needed</div><span class="vo-nv">%s</span></div></section>
<div class="vo-j3 ob-in3">%s</div>''' % (
        'blue' if back else 'green', ('<i class="vd-pul"></i>Orientation in progress · 2 of 6') if back else ('%sApplication approved' % ck(12)),
        'Welcome back, Ada.' if back else 'Your expertise helps build trust in learning.',
        'You’re making good progress. Pick up where you left off: Module 3, How Course Validation Works.' if back else 'Before your first case, you’ll learn how validation works and practise on a sample course in a safe training workspace.',
        ('<div class="vo-wp"><div class="vd-bar"><i style="width: 33%"></i></div><small>2 of 6 modules · saved 18 Nov</small></div>') if back else '',
        btn('Continue orientation' if back else 'Start orientation', 'VO-M3-1-Overview.dc.html' if back else 'VO-M1-1-Overview.dc.html', 'sm2'), ghost('See all modules', 'VO-05-OverviewProgress.dc.html' if back else 'VO-04-Overview.dc.html', 'sm'),
        ck(13), nova_av('lg'), ''.join('<div class="vo-js%s">%s<div><span class="vd-k">Step %d</span><b>%s</b><small>%s</small></div>%s</div>' % (' now' if n == 0 else '', chip_ic(i, 'cb' if n == 0 else 'gy'), n + 1, a, b, ('<span class="ds-tag blue"><i class="vd-pul"></i>%s</span>' % ('2 of 6' if back else 'Start here')) if n == 0 else '<span class="vo-lk">%s</span>' % ic('lock', 15)) for n, (a, b, i) in enumerate(JOURNEY)))

LOCKED = '''<div class="id-out vo-lockd ob-in"><div class="ko-emb ko-v gy" aria-hidden="true"><span class="ko-halo"></span><span class="ko-disc">%s</span></div><span class="ds-tag"><i class="vd-pul gy"></i>Application in review</span>
<h1 class="vd-h1">Training opens once you’re approved</h1><p class="vd-sub">We’ll send a notification and an email, then orientation, role training and the workspace assessment open.</p>
<div class="id-oc">%s</div><div class="id-cta">%s</div><p class="id-links"><a href="D-03-UnderReview.dc.html">View my application</a></p></div>''' % (
    ic('lock', 28), '<section class="ds-card vd-card vd-pathc"><ol class="vp" style="--p: 20%%">%s</ol></section>' % ''.join(
        '<li class="vp-s %s"><span class="vp-n">%s</span><b>%s</b><small>%s</small></li>' % (st, ck(14) if st == 'done' else i + 1, t, d) for i, (t, st, d) in enumerate(
            [('Apply', 'done', 'Readiness done'), ('Review', 'now', 'Usually 3–5 days'), ('Training', 'to', 'Orientation, roles'), ('Assessment', 'to', 'Practice, then test'), ('Live', 'to', 'Your first case')])),
    btn('Back to dashboard', 'D-03-UnderReview.dc.html'))
RESTR = '''<div class="id-out ob-in"><div class="ko-emb ko-v gy" aria-hidden="true"><span class="ko-halo"></span><span class="ko-disc">%s</span></div><span class="ds-tag"><i class="vd-pul gy"></i>Paused</span>
<h1 class="vd-h1">Orientation is paused on your account</h1><p class="vd-sub">A review on your account is open, so training and assessments are unavailable for now. Your saved progress isn’t lost.</p>
<div class="id-oc"><div class="vq-dec"><span class="vd-k">Review <span class="nw">RV-0031</span> · from 18 Nov</span><p>A finding on a recent case is being double-checked.</p></div></div>
<div class="id-cta">%s</div><p class="id-links"><a href="D-09-Restricted.dc.html">Back to dashboard</a></p></div>''' % (ic('lock', 28), btn('Contact support', '#'))

OSTATES = [('locked', LOCKED), ('welcome', welcome(False)), ('back', welcome(True)), ('restricted', RESTR), ('overview', hub(0)), ('progress', hub(2))]
OJS = SHELL_JS + '''var OS = %s;
class Component extends DCLogic {
  renderVals() {
    var o = this.props.o || 'welcome', v = {};
    OS.forEach(function (k) { v['o_'.concat(k)] = k === o; });
    v.tone = {locked: 'gy', restricted: 'gy'}[o] || 'cb'; v.rootCls = 'v-app';
    shellVals(this, v);
    return v;
  }
}''' % json.dumps([k for k, _ in OSTATES])
write('Orientation.dc.html', doc('Validator · orientation · shared source', BASE, shell('Validation Centre', {}, ''.join(
    '<sc-if value="{{o_%s}}" hint-placeholder-val="{{ %s }}">%s</sc-if>' % (k, 'true' if k == 'welcome' else 'false', h) for k, h in OSTATES), 'Orientation'), OJS, (1440, 1100)))

# ---------------------------------------------------------------- boards
B = [('VO-00-Locked', 'Orientation · locked until approved', 'Orientation', {'o': 'locked'}),
     ('VO-01-Welcome', 'Orientation · welcome', 'Orientation', {'o': 'welcome'}),
     ('VO-02-WelcomeBack', 'Orientation · welcome back', 'Orientation', {'o': 'back'}),
     ('VO-03-Restricted', 'Orientation · paused', 'Orientation', {'o': 'restricted'}),
     ('VO-04-Overview', 'Orientation · modules, first visit', 'Orientation', {'o': 'overview'}),
     ('VO-05-OverviewProgress', 'Orientation · modules, 2 of 6', 'Orientation', {'o': 'progress'})]
for m in range(1, 7):
    B += [('VO-M%d-1-Overview' % m, 'Module %d · overview' % m, 'Module', {'s': '%d-ov' % m})]
    if m == 2:
        B += [('VO-M2-1b-RoleSMV', 'Module 2 · Subject Matter role open', 'Module', {'s': '2-ovsm'}), ('VO-M2-1c-RoleAV', 'Module 2 · Assessment role open', 'Module', {'s': '2-ovav'})]
    B += [('VO-M%d-2-Video' % m, 'Module %d · video' % m, 'Module', {'s': '%d-video' % m}), ('VO-M%d-2b-Transcript' % m, 'Module %d · video, transcript open' % m, 'Module', {'s': '%d-tr' % m})]
    if m < 6: B += [('VO-M%d-3-Remember' % m, 'Module %d · what to remember' % m, 'Module', {'s': '%d-rem' % m})]
    else: B += [('VO-M6-3-Remember', 'Module 6 · commitment, not ticked', 'Module', {'s': '6-rem'}), ('VO-M6-3b-RememberTicked', 'Module 6 · commitment ticked', 'Module', {'s': '6-remok'})]
    B += [('VO-M%d-4-KCIntro' % m, 'Module %d · knowledge check intro' % m, 'Module', {'s': '%d-kci' % m})]
    for n in range(1, 6):
        B += [('VO-M%d-Q%d' % (m, n), 'Module %d · question %d' % (m, n), 'Module', {'s': '%d-q%d' % (m, n)})]
        if m == 1 and n == 2:
            B += [('VO-M1-Q2a-Selected', 'Module 1 · question 2, answer selected', 'Module', {'s': '1-q2sel'}), ('VO-M1-Q2b-Incorrect', 'Module 1 · question 2, not quite', 'Module', {'s': '1-q2wrong'})]
    B += [('VO-M%d-Passed' % m, 'Module %d · passed' % m if m < 6 else 'Orientation · all six modules done', 'Module', {'s': '%d-pass' % m}), ('VO-M%d-Retry' % m, 'Module %d · retry needed' % m, 'Module', {'s': '%d-retry' % m})]
H = json.load(open(os.path.join(HERE, 'vb4_h.json'))) if os.path.exists(os.path.join(HERE, 'vb4_h.json')) else {}
for code, title, target, props in B:
    write(code + '.dc.html', wrapper(title + ' · Desktop', target, props, 1440, H.get(code + '.dc.html', 1100)))
    write(code + '-Mobile.dc.html', wrapper(title + ' · Mobile', target, props, 390, H.get(code + '-Mobile.dc.html', 1600)))
json.dump([[c, t, p] for c, t, _, p in B], open(os.path.join(HERE, 'vb4_boards.json'), 'w'))
print('ok', len(B), 'boards')
