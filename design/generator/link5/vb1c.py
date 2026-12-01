"""Link 5 · Batch 1: course updates (UPD-001, UPD-002) and the lesson page with Ask Nova (NOVA-015/016/017).

Revalidation.dc.html  UPD-001 · Appeals & Revalidation, course updates tab
Invite.dc.html        UPD-002 · assignment invitation (course update case); later reused for new-case offers
Lesson.dc.html        prop lesson: ori | rt | kc   (orientation video lesson, role-training lesson, knowledge check)
Client content kept; layouts designed from scratch.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from v5kit import *

BADGES = {'Assignment Requests': '2', 'My Validations': '3', 'Discussions': '4'}
BASE = kit.KIT_CSS + '\n' + dash.DASH_CSS + l4kit.BASE_CSS + SHELL_CSS + open(os.path.join(HERE, 'vb1.css')).read() + open(os.path.join(HERE, 'vb1c.css')).read()

def page(name, title, active, inner, js_body, ctx, size=(1440, 1400), T=None, fm=None):
    T = T or Toggles()
    js = T.js() + SHELL_JS + '''class Component extends DCLogic {
  renderVals() {
    var self = this, v = togVals(this);
%s
    shellVals(this, v);
    return v;
  }
}''' % js_body
    body = focus(fm[0], fm[1], fm[2], inner, fm[3], fm[4]) if fm else shell(active, BADGES, inner, ctx)
    write(name, doc(title, BASE + FOCUS_CSS, body, js, size))

def crumb(*parts):
    h = ''
    for i, (t, href) in enumerate(parts):
        h += ('<a href="%s">%s</a>' % (href, t)) if href else '<span aria-current="page">%s</span>' % t
        if i < len(parts) - 1: h += ic('chev', 14)
    return '<nav class="vu-crumb" aria-label="Breadcrumb">%s</nav>' % h

def medal(tier='Gold'):
    return '<span class="vu-medal">%s%s result</span>' % (ic('badge', 13), tier)

CH = [(1, 4, 0), (2, 6, 5), (3, 5, 0), (4, 4, 0), (5, 3, 0)]   # chapter, lessons, updated
def chmap(sm=False):
    h = ''
    for n, total, up in CH:
        h += '<div class="vu-ch%s"><span>Ch %d</span><div>%s</div></div>' % (' up' if up else '', n, ''.join('<i class="%s"></i>' % ('u' if i < up else '') for i in range(total)))
    return '<div class="vu-map%s" aria-label="5 lessons updated in Chapter 2">%s</div>' % (' sm' if sm else '', h)

# ================================================================ UPD-001 · Appeals & Revalidation
UPD1 = head('Work', 'Appeals &amp; Revalidation', 'Course updates and appeals come in as new validation cases, each with its own team and decision.', '<span class="ds-tag amber"><i class="vd-pul am"></i>1 needs your response</span>') + '''
<div class="vu-tabs ob-in" role="tablist"><a class="on" role="tab" aria-selected="true" href="#">Course updates<span>1</span></a><a role="tab" aria-selected="false" href="#">Appeals<span>0</span></a><a role="tab" aria-selected="false" href="#">All requests</a></div>
<section class="ds-card vu-case ob-in2">
<div class="vu-case-t"><div class="vu-case-h"><span class="ds-tag blue">Course update</span><span class="vu-id">VAL-2026-1058</span></div>
<h2>Financial Management for Small Business Owners</h2>
<p class="vd-meta">Subject Matter · Data &amp; Analytics · new team, new decision</p>
<div class="vu-ver"><div class="vu-v old"><span class="vd-k">Previous result</span><b>v1.0</b>%s</div><span class="vu-arr">%s</span><div class="vu-v new"><span class="vd-k">This submission</span><b>v1.1</b><span class="ds-tag line">5 lessons · Ch 2</span></div></div>
</div>
<div class="vu-case-m"><span class="vd-k">What changed</span>%s<small>Updated lessons are marked in the course. Other chapters are context only.</small></div>
<div class="vu-case-r"><div class="vu-clock" style="--p: 64%%"><svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="52"></circle><circle class="f" cx="60" cy="60" r="52"></circle></svg><span><b>46 h</b><small>to respond</small></span></div>
<span class="ds-tag amber"><i class="vd-pul am"></i>Awaiting your response</span>%s</div>
</section>
<section class="ds-card vd-next ob-in3"><div class="vd-ch"><h3>How course updates are validated%s</h3></div>
<ol class="vd-flow"><li>%s<b>The creator submits an update</b><small>A new version with the changed lessons marked</small></li>
<li>%s<b>A full new team reviews it</b><small>Educational, Subject Matter and Assessment validators</small></li>
<li>%s<b>A fresh decision is made</b><small>The previous result stays live until then</small></li></ol></section>
<div class="vd-two ob-in4">
<section class="ds-card vd-card vu-empty"><div class="vd-ch"><h3>Appeals</h3><span class="vd-k">None open</span></div>
<div class="vu-e"><span class="vd-ic gy">%s</span><p>When a creator appeals a decision you were part of, it appears here with what they’re asking for.</p></div></section>
%s
</div>''' % (medal(), ic('arrowr', 18), chmap(), btn('Review invitation', 'UPD-002-NewAssignment.dc.html', 'sm2'),
             tip('Every submitted update creates a new validation case with a full EV, SMV and AV team, using the same validation flow. The previous result stays live until the new decision.'),
             chip_ic('file'), chip_ic('users'), chip_ic('badge'), ic('valid', 19),
             '<section class="ds-card nova-card vd-nmini">%s<div><span class="vd-k">Your Copilot</span><p><b>Nova</b> can compare v1.0 and v1.1 and list exactly what changed, before you accept.</p><div class="vd-nmini-a">%s<span class="vd-cre">%s<span>%s Creio</span></span></div></div></section>' % (nova_av('lg'), ghost('Ask Nova', '#', 'sm'), COIN('vu1', 18), CREIO))

page('Revalidation.dc.html', 'Validator · Appeals & Revalidation · shared source', 'Appeals & Revalidation', UPD1, '', 'Appeals & Revalidation')

# ================================================================ UPD-002 · invitation for a course-update case
STEPS = ['Invitation', 'Preview', 'Accept', 'Team', 'Workspace']
TEAM = [('EV', 'Educational Validator', 'Learning structure, outcomes and teaching quality', False, M1),
        ('SMV', 'Subject Matter Validator', 'Content accuracy, depth and relevance', True, ME),
        ('AV', 'Assessment Validator', 'Assessment quality, scoring and evidence of learning', False, F1)]
UPD2 = '''<section class="ds-card vu-hero ob-in2"><span class="vu-mstep">Step 1 of 5 · <b>Invitation</b></span>
<div class="vu-hero-b"><div class="vu-case-h"><span class="ds-tag blue">Course update</span><span class="vu-id">VAL-2026-1058 · Version 1.1</span></div>
<h1 class="vd-h1">Financial Management for Small Business Owners</h1>
<p class="vd-sub">You’re invited as the Subject Matter Validator. Your decision is your own.%s</p>
<div class="vu-facts"><div><span class="vd-k">Respond within</span><b>46 hours</b></div><div><span class="vd-k">Review fee</span><b>₦45,000</b></div><div><span class="vd-k">Estimated effort</span><b>About 6 hours</b></div></div></div>
<div class="vu-cmp"><div class="vu-cv old"><span class="vd-k">Previous validation</span><b>Version 1.0</b>%s<small>Validated six months ago by a different team</small></div>
<div class="vu-cv new"><span class="vd-k">Current submission</span><b>Version 1.1</b><span class="ds-tag blue">5 lessons updated</span><small>All in Chapter 2</small>%s</div></div>
</section>
<div class="vu-grid ob-in3">
<section class="ds-card vd-card"><div class="vd-ch"><h3>Your formal review</h3><span class="vd-k">Subject Matter scope</span></div>
<ul class="vd-chk">%s</ul>
<p class="vd-note">%sOther chapters are context. You can open them without adding them to your workload.</p></section>
<section class="ds-card vd-card"><div class="vd-ch"><h3>Assigned validation team</h3><span class="vd-k">All three required</span></div>
<ul class="vu-team">%s</ul></section>
</div>
<section class="ds-card vu-access ob-in4">%s<div><b>Course access</b><p>All five chapters open for secure review once you accept. Updated lessons are clearly marked, and the v1.0 validation record is there as supporting context.</p></div><a class="ds-link sm" href="#">View course outline</a></section>
<div class="vu-bar ob-in4"><span class="vu-bar-n">%sOffer expires Sun 22 Nov, 09:00 WAT</span><span style="flex-grow: 1"></span>%s%s</div>''' % (
    tip('Previous findings and the Gold result are history. You don’t have to agree with them.'),
    medal(), chmap(True),
    ''.join('<li><span class="vd-dot"></span><div><b>%s</b><small>%s</small></div></li>' % (a, b) for a, b in [('Updated lessons in Chapter 2', '5 lessons · marked in the course'), ('Content affected by the changes', 'Anything that now depends on Chapter 2'), ('Course-wide consistency', 'Terms, examples and level still line up')]),
    ic('target', 15),
    ''.join('<li class="%s">%s<div><b>%s%s</b><small>%s</small></div>%s</li>' % ('me' if me else '', av(img, ab, 40) if me else '<span class="vu-slot">%s</span>' % ab, t, ' · you' if me else '', d, '<span class="ds-tag blue">You</span>' if me else '<span class="ds-tag"><i class="vd-pul gy"></i>Inviting</span>') for ab, t, d, me, img in TEAM),
    chip_ic('course'), ic('clock', 15), ghost('Decline', '#', 'sm'), btn('Continue to acceptance', '#', 'sm2'))
VSTEPS = '<ol class="vu-steps" aria-label="Step 1 of 5">%s</ol>' % ''.join('<li class="%s"><span>%s</span>%s</li>' % ('now' if i == 0 else '', i + 1, t) for i, t in enumerate(STEPS))
page('Invite.dc.html', 'Validator · assignment invitation · shared source', 'Appeals & Revalidation', UPD2, '', 'Assignment invitation',
     fm=('Assignment invitation', 'VAL-2026-1058 · course update', '', VSTEPS, 'UPD-001-Updates.dc.html'))

# ================================================================ NOVA-015/016/017 · lesson with Ask Nova
MODSTEPS = [('Overview', 'done'), ('Video lesson', 'now'), ('What to remember', 'to'), ('Knowledge check', 'lock')]
COVERS = ['What Credalio is building and why trusted learning matters', 'Why learning content needs independent quality review', 'How Educational, Subject Matter and Assessment validators contribute',
          'Why validators use evidence and established standards', 'How validation helps creators and learners', 'What you’ll learn throughout orientation']

def lesson_head(kicker, title, sub, meta, back):
    return '''<div class="vl-h"><span class="vl-k">%s</span><h1 class="vd-h1">%s</h1><p class="vd-sub">%s</p><div class="vl-meta">%s</div></div>''' % (kicker, title, sub, meta)

ORI = lesson_head('Module 1 of 6 · Getting started', 'Welcome to Credalio Validation', 'Understand the purpose of validation and the part you play in building trust in learning.',
                  '<span class="ds-tag line">%s5–8 min</span><span class="ds-tag blue"><i class="vd-pul"></i>In progress</span>' % ic('clock', 12), crumb(('Validation Centre', '#'), ('Validator Orientation', '#'), ('Module 1', None))) + '''
<div class="vl-tabs" role="tablist">%s</div>
<section class="vl-video" aria-label="Video lesson">
<div class="vl-frame"><div class="vl-scene" aria-hidden="true"><span class="vl-sc s1"><b>Personal Budgeting</b><small>Lesson 3 · Saving goals</small><i></i><i></i><i class="s"></i></span><span class="vl-sc s2">%s<b>Outcome met?</b><small>Lesson supports outcome 2</small></span><span class="vl-sc s3">%sEducational Validator</span></div>
<p class="vl-cap">An Educational Validator considers whether the lessons support the learning outcomes.</p>
<div class="vl-ctl"><button type="button" class="vl-play" aria-label="Pause">%s</button><span class="vl-t">2:10 / 5:00</span><div class="vl-prog"><i style="width: 43%%"></i><b style="left: 43%%"></b><s style="left: 68%%" title="03:20 · Nova’s answer"></s></div><span class="vl-cc">CC</span><span class="vl-cc">1×</span><span class="vl-cc">%s</span></div></div>
<div class="vl-vt"><div><b>Building Trust Through Validation</b><small>Your role in making learning more credible · about 5 minutes</small></div><a class="ds-link sm" href="#">Show transcript</a></div>
<p class="vl-gate">%sWatched 43%%. The knowledge check unlocks when the video finishes.</p>
</section>
<section class="ds-card vd-card vl-covers"><div class="vd-ch"><h3>This video covers</h3></div><ol>%s</ol></section>
<div class="vl-foot">%s%s</div>''' % (
    ''.join('<a role="tab" href="#" class="%s" aria-selected="%s">%s%s</a>' % (st, 'true' if st == 'now' else 'false', ck(11) if st == 'done' else (ic('lock', 12) if st == 'lock' else ''), t) for t, st in MODSTEPS),
    ck(14), av(M1, 'EV', 26), '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><rect x="6" y="5" width="4" height="14" rx="1.2"></rect><rect x="14" y="5" width="4" height="14" rx="1.2"></rect></svg>',
    ic('layers', 14), ic('lock', 14), ''.join('<li><span>%02d</span>%s</li>' % (i + 1, t) for i, t in enumerate(COVERS)),
    ghost('Back to Overview', '#', 'sm'), btn('Next: What to remember', '#', 'sm2'))

RT = lesson_head('Lesson 2 of 4 · Subject Matter Validator', 'Depth &amp; Difficulty', 'Does the content match its declared learning level?',
                 '<span class="ds-tag line">%sAbout 4 min</span><span class="vl-lp" aria-label="1 of 4 lessons completed"><i class="d"></i><i class="n"></i><i></i><i></i><span>1 of 4 done</span></span>' % ic('clock', 12), crumb(('Validation Centre', '#'), ('Role Training', '#'), ('Subject Matter · Lesson 2', None))) + '''
<section class="ds-card vl-sec"><span class="vl-n">01</span><div><h2>What you need to know</h2>
<p>Different learning levels need different amounts of explanation, complexity and practical depth. A beginner course should give enough foundations; an advanced course should go well beyond introductions.</p>
<p>Creators declare their course difficulty first. Your job is to check whether the actual subject content supports that declaration.</p>
<p class="vl-warn">%sDon’t judge difficulty by the number of lessons or the length of the videos.</p></div></section>
<section class="ds-card vl-sec"><span class="vl-n">02</span><div><h2>See it in practice</h2><span class="vd-k">Worked example · Introduction to Personal Budgeting</span>
<div class="vl-ex"><div class="vl-gap"><div class="vl-lvl"><span class="vd-k">Declared level</span><div class="vl-sc5">%s</div><b>Advanced</b></div><div class="vl-lvl"><span class="vd-k">Content shows</span><div class="vl-sc5 got">%s</div><b>Beginner</b></div><span class="vl-gapl">Gap</span></div>
<ul class="vl-tocx"><li>What is a budget?</li><li>Understanding income</li><li>Identifying expenses</li><li>Introduction to saving</li></ul></div>
<div class="vl-find"><span class="vd-k">Example validator finding</span><p>The course is declared Advanced, but the submitted lessons mainly introduce basic budgeting concepts. The content doesn’t yet show enough advanced subject depth for the selected difficulty.</p><small><b>Suggested improvement:</b> expand the content to meet the declared difficulty, or follow the approved process to reclassify the course level.</small></div></div></section>
<section class="ds-card vl-sec"><span class="vl-n">03</span><div><h2>What to remember</h2><p class="vl-big">Difficulty should reflect the knowledge and skills actually taught.</p></div></section>
<section class="ds-card vl-sec"><span class="vl-n">04</span><div><h2>Quick reflection</h2><p class="vl-q">An Advanced course only covers introductory concepts. What should the Subject Matter Validator do?</p>
<div class="vl-opts" role="radiogroup">%s</div>
<div class="vl-fb">%s<div><b>Correct</b><p>Subject depth must support the declared difficulty. Any mismatch is documented and handled through the approved validation process.</p></div></div></div></section>
<div class="vl-foot">%s%s</div>''' % (
    ic('warn', 15), ''.join('<i class="on"></i>' for _ in range(5)), '<i class="on"></i><i class="on"></i><i></i><i></i><i></i>',
    ''.join('<span class="ds-opt%s" role="radio" aria-checked="%s"><b class="vl-l">%s</b><span>%s</span>%s</span>' % (' on' if k == 'C' else '', 'true' if k == 'C' else 'false', k, t, ('<span class="vl-ya">%sYour answer</span>' % ck(11)) if k == 'C' else '') for k, t in [('A', 'Approve it, because advanced courses can be short'), ('B', 'Change the difficulty without documenting the reason'), ('C', 'Record the mismatch and apply the relevant difficulty standards')]),
    '<span class="vl-fbi">%s</span>' % ck(16, 3), ghost('Previous', '#', 'sm'), btn('Complete lesson &amp; continue', '#', 'sm2'))

KC = lesson_head('Module 1 · Knowledge check', 'Question 1 of 5', 'Select one answer.',
                 '<span class="vl-lp q" aria-label="Question 1 of 5"><i class="n"></i><i></i><i></i><i></i><i></i></span>', crumb(('Validation Centre', '#'), ('Validator Orientation', '#'), ('Module 1 · Knowledge check', None))) + '''
<section class="ds-card vl-sec kc"><div><p class="vl-q">What is the main purpose of validating a learning experience on Credalio?</p>
<div class="vl-opts" role="radiogroup">%s</div>
<div class="vl-fb">%s<div><b>Correct</b><p>Validation checks a course against established learning-quality standards. Price, search ranking and enrolment numbers are never part of it.</p></div></div></div></section>
<div class="vl-foot">%s%s</div>''' % (
    ''.join('<span class="ds-opt%s" role="radio" aria-checked="%s"><b class="vl-l">%s</b><span>%s</span>%s</span>' % (' on' if k == 'D' else '', 'true' if k == 'D' else 'false', k, t, ('<span class="vl-ya">%sYour answer</span>' % ck(11)) if k == 'D' else '') for k, t in [('A', 'To approve the creator’s preferred selling price'), ('B', 'To decide how prominently the course appears in search'), ('C', 'To decide how many learners should enrol'), ('D', 'To confirm the course meets established learning-quality standards')]),
    '<span class="vl-fbi">%s</span>' % ck(16, 3), ghost('Back', '#', 'sm'), btn('Next question', '#', 'sm2'))

def nova_panel(ctx, q, a, src):
    return '''<aside class="vl-nova {{panelCls}}" aria-label="Ask Nova about this lesson"><div class="vl-nh">%s<div><b>Ask Nova</b><small>%s</small></div><span class="vl-free">Free · no Creio used</span><button type="button" class="ds-icon-btn" onClick="{{tPanel}}" aria-label="Close">%s</button></div>
<div class="vl-nb"><div class="vl-qm"><p>%s</p></div>
<div class="vl-am">%s<div><p>%s</p><span class="vl-src">%sFrom: %s</span></div></div>
<div class="vl-sugs"><span class="vd-k">Ask next</span><button type="button" class="v-sug">%s<span>Explain this in simpler words</span></button><button type="button" class="v-sug">%s<span>Give me an example</span></button><button type="button" class="v-sug">%s<span>How does this apply to my role?</span></button></div></div>
<div class="vl-nf"><label class="v-in"><span class="sr-only">Ask about this lesson</span><input placeholder="Ask about this lesson…"></label><button type="button" class="v-send" aria-label="Ask Nova">%s</button></div>
<small class="vl-nn">Nova explains the lesson. It pauses during knowledge checks and assessments.</small></aside>''' % (
        nova_av(), ctx, ic('x', 18), q, nova_av('sm'), a, ic('play', 12), src, SPARK, SPARK, SPARK, ARROW)

PAUSED = '''<aside class="vl-nova paused {{panelCls}}" aria-label="Nova is paused"><div class="vl-nh">%s<div><b>Nova is paused</b><small>Knowledge check in progress</small></div><button type="button" class="ds-icon-btn" onClick="{{tPanel}}" aria-label="Close">%s</button></div>
<div class="vl-pz"><span class="vl-pzi"><span class="nv-av lg dim"><img src="%s" alt=""></span><i>%s</i></span><b>Your answers are your own</b><p>Nova isn’t available while you answer knowledge checks or the qualification assessment. It’s back as soon as you finish.</p>%s</div></aside>''' % (
    nova_av(), ic('x', 18), kit.NOVA, ic('lock', 14), ghost('Back to the question', '#', 'sm', 'onClick="{{tPanel}}"'))

LESSONS = [('ori', ORI, nova_panel('Module 1 · Video lesson', 'What’s the difference between Credalio’s validation decision and my recommendation?',
                                    'Your recommendation covers only your role’s scope. The lead brings the team’s reports together, and an authorised decision-maker makes the final call, including any Gold, Silver or Bronze result.', 'Module 1 · Video lesson · 03:20')),
           ('rt', RT, nova_panel('Subject Matter training · Lesson 2', 'Can you give me an example of a “technically accurate but too shallow” lesson?',
                                 'A lesson correctly defines cash flow but never shows a business working one out. Nothing is wrong, but an Intermediate learner can’t apply it. That’s a depth issue, not an accuracy issue.', 'SMV Lesson 2 · Depth and completeness')),
           ('kc', KC, '')]
LBODY = ''.join('<sc-if value="{{l_%s}}" hint-placeholder-val="{{ %s }}"><div class="vl-wrap%s">%s<div class="vl-main">%s</div></div></sc-if>' % (k, 'true' if k == 'ori' else 'false', ' solo' if not p else '', p, h) for k, h, p in LESSONS)
LRIGHT = '''<sc-if value="{{l_kc}}" hint-placeholder-val="{{ false }}"><span class="vl-pzc" tabindex="0">%s<span>Nova pauses during checks</span>%s</span></sc-if><sc-if value="{{l_kcn}}" hint-placeholder-val="{{ true }}"><button type="button" class="vl-ask {{askCls}}" onClick="{{tPanel}}">%s<span>Ask Nova</span></button></sc-if>%s''' % (
    nova_av('xs'), tip('Nova isn’t available while you answer knowledge checks or the qualification assessment, so your answers are your own. It’s back as soon as you finish.'), SPARK, ghost('Save &amp; exit', '#', 'sm'))
page('Lesson.dc.html', 'Validator · lesson with Ask Nova · shared source', 'Validation Centre', LBODY, '''    var l = this.props.lesson || 'ori';
    ['ori', 'rt', 'kc'].forEach(function (k) { v['l_'.concat(k)] = k === l; });
    var open = this.state.panel !== undefined ? this.state.panel : true;
    v.panelCls = open ? '' : 'shut'; v.askCls = open ? 'on' : '';
    v.l_kcn = l !== 'kc';
    v.lTitle = {ori: 'Validator Orientation', rt: 'Role training · Subject Matter', kc: 'Validator Orientation'}[l];
    v.lSub = {ori: 'Module 1 · Video lesson', rt: 'Lesson 2 of 4 · Depth & Difficulty', kc: 'Module 1 · Knowledge check'}[l];
    v.tPanel = function () { self.setState({ panel: !open }); };''', 'Lesson', fm=('{{lTitle}}', '{{lSub}}', LRIGHT, '', '#'))

H = json.load(open(os.path.join(HERE, 'vb1c_h.json'))) if os.path.exists(os.path.join(HERE, 'vb1c_h.json')) else {}
BOARDS = [('UPD-001-Updates', 'Appeals & Revalidation · course updates', 'Revalidation', {}),
          ('UPD-002-NewAssignment', 'Assignment invitation · course update case', 'Invite', {}),
          ('NOVA-015-Orientation', 'Orientation lesson · Ask Nova open', 'Lesson', {'lesson': 'ori'}),
          ('NOVA-016-RoleTraining', 'Role training lesson · Ask Nova open', 'Lesson', {'lesson': 'rt'}),
          ('NOVA-017-KCPaused', 'Knowledge check · Nova paused', 'Lesson', {'lesson': 'kc'})]
for code, title, target, props in BOARDS:
    write(code + '.dc.html', wrapper(title + ' · Desktop', target, props, 1440, H.get(code + '.dc.html', 1400)))
    write(code + '-Mobile.dc.html', wrapper(title + ' · Mobile', target, props, 390, H.get(code + '-Mobile.dc.html', 2600)))
json.dump([[c, t, p] for c, t, _, p in BOARDS], open(os.path.join(HERE, 'vb1c_boards.json'), 'w'))
print('ok', len(BOARDS) * 2 + 3, 'files')
