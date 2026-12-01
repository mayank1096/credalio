"""Link 5 · Batch 1: validator shell, patterns and every dashboard state.

Validator.dc.html  shared source
  prop state: layout | new | approved | active | nowork | returning | review | info | declined | approvedapp
              | qualifying | marking | passed | paused | restricted | pstates | pdialogs
  prop ov:    '' | bell | me | cop | ask   (top-bar overlays; also toggle in Play)
Boards: S0-Layout, S0-Bell, S0-Account, S0-Copilot, S0-AskCopilot, D-01, D-05, D-06, D-07, D-08b (+ -Mobile each).
Client content kept; layouts designed from scratch.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from v5kit import *

T = Toggles()

def ring(pct, big, small, uid, size=132, green=False):
    r = 52; c = 2 * 3.14159 * r
    c1, c2 = ('#2BB673', '#0F6B45') if green else ('#5C86FF', '#1652F0')
    return (('<div class="vd-ring" style="width: %dpx; height: %dpx"><svg viewBox="0 0 120 120" aria-hidden="true"><defs><linearGradient id="%s" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="C1"></stop><stop offset="1" stop-color="C2"></stop></linearGradient></defs>'
            '<circle cx="60" cy="60" r="%d" class="vd-ring-t"></circle><circle cx="60" cy="60" r="%d" class="vd-ring-f" stroke="url(#%s)" style="stroke-dasharray: %.1f; --off: %.1f"></circle></svg>'
            '<span class="vd-ring-c"><b>%s</b><small>%s</small></span></div>') % (size, size, uid, r, r, uid, c, c * (1 - pct / 100.0), big, small)).replace('C1', c1).replace('C2', c2)

def nova_band(text, actions):
    return ('<section class="ds-card nova-card vd-nova ob-in4">%s<div class="vd-nova-b"><span class="vd-k">Your Copilot</span><p><b>Nova</b> %s</p></div>'
            '<div class="vd-nova-a">%s<span class="vd-cre">%s<span>%s Creio available</span></span></div></section>') % (nova_av('lg'), text, actions, COIN('vnb%d' % len(text), 18), CREIO)

LIVE = '<span class="ds-tag green"><i class="lv-d"></i>%s</span>'
STRIP_ACTIVE = (LIVE % 'Active validator') + '<span class="ds-tag blue"><i class="vd-pul"></i>Offers on</span><span class="ds-tag line">Subject Matter · Data Analytics</span>'

# ================================================================ D-01 · just joined
PATH1 = [('Apply', 'done', 'Sent 14 Nov'), ('Readiness', 'now', '2 of 4 done'), ('Application review', 'to', 'About 3 days'), ('Orientation & training', 'to', 'After approval'), ('Validating', 'to', 'Your first case')]
def vpath(steps):
    h = ''
    for i, (t, st, d) in enumerate(steps):
        h += '<li class="vp-s %s"><span class="vp-n">%s</span><b>%s</b><small>%s</small></li>' % (st, ck(14) if st == 'done' else str(i + 1), t, d)
    return '<ol class="vp" aria-label="Your path to validating">%s</ol>' % h

def lpath(steps, label='Your path to live validation'):
    """Horizontal path. steps: (title, state, detail); state done | now | am | x | to | lock."""
    now = next((i for i, s in enumerate(steps) if s[1] in ('now', 'am', 'x')), len(steps) - 1)
    allDone = all(s[1] == 'done' for s in steps)
    h = ''
    for i, (t, st, d) in enumerate(steps):
        st = 'to' if st == 'lock' else st
        mark = ck(14) if st == 'done' else (ic('x', 14) if st == 'x' else ('<i class="vp-pz"></i>' if st == 'am' else str(i + 1)))
        h += '<li class="vp-s %s"><span class="vp-n">%s</span><b>%s</b><small>%s</small></li>' % (st, mark, t, d)
    return '<ol class="vp%s" style="--p: %d%%" aria-label="%s">%s</ol>' % (' all' if allDone else '', 80 if allDone else now * 20, label, h)

JT = 'Your path to live validation'
def J(apply, review, training, assess, live):
    return [('Apply',) + apply, ('Review',) + review, ('Training',) + training, ('Assessment',) + assess, ('Live',) + live]

def task(icon, t, d, status, action, tone='cb', lock=False, href='#'):
    return ('<li class="vd-task%s">%s<div class="vd-task-b"><b>%s</b><small>%s</small></div><span class="ds-tag%s">%s</span>%s</li>') % (
        ' lock' if lock else '', chip_ic(icon, 'gy' if lock else tone), t, d, ' line' if lock else '', status,
        ('<span class="vd-lk">%s</span>' % ic('lock', 16)) if lock else ghost(action, href, 'sm'))

def row_link(icon, t, d):
    return '<li><a class="vd-task vd-tlink" href="#">%s<div class="vd-task-b"><b>%s</b><small>%s</small></div><span class="ds-tag">Not started</span>%s</a></li>' % (chip_ic(icon), t, d, ic('chev', 16))

D01 = head('Wednesday, 18 November', 'Welcome, Ada.', 'Finish your Readiness list so we can review your application. Take it at your own pace. Your progress is saved.',
           '<span class="ds-tag blue"><i class="vd-pul"></i>Applicant</span><span class="ds-tag line">Subject Matter · Educational</span>') + '''
<section class="ds-card vd-focus ob-in2">
<div class="vd-fh"><h2>Your path to live validation</h2><span class="vd-k">Step 1 of 5 · 2 Readiness items to go</span></div>
%s
<div class="vd-ready">
<div class="vd-ready-l">%s<div class="vd-ready-t"><b>Readiness</b><span>2 of 4 done. Your identity check and evidence are next.</span>%s</div></div>
<div class="vd-ready-r"><div class="vd-lh"><span>Still to do</span><span>2 of 4</span></div>
<ul class="vd-tasks">%s%s</ul></div>
</div>
</section>
%s
<div class="vd-two ob-in4">
<section class="ds-card vd-card"><div class="vd-ch"><h3>Your requested roles%s</h3></div>
<ul class="vd-roles"><li>%s<div><b>Subject Matter</b><small>Data &amp; Analytics</small></div><span class="ds-tag">In application</span></li>
<li>%s<div><b>Educational</b><small>Data &amp; Analytics</small></div><span class="ds-tag">In application</span></li></ul></section>
<section class="ds-card vd-card"><div class="vd-ch"><h3>While you get set up</h3><a class="ds-link sm" href="#">Validation Centre</a></div>
<ul class="vd-guides"><li><a href="#">%s<span>How validation works</span>%s</a></li><li><a href="#">%s<span>What makes a good finding</span>%s</a></li><li><a href="#">%s<span>How you earn as a validator</span>%s</a></li></ul></section>
</div>''' % (lpath(J(('now', 'Readiness 2 of 4'), ('to', 'About 3 working days'), ('to', 'Orientation and role training'), ('to', 'Practice, then the Role Assessment'), ('to', 'Your first case'))), ring(50, '50%', 'ready', 'vr1'), btn('Open Readiness', '#', 'sm2'),
            row_link('user', 'Verify your identity', 'Government ID and a quick selfie · about 5 min'),
            row_link('file', 'Credentials &amp; evidence', 'Degrees, certificates and work examples'),
            nova_band('suggests starting with your identity check. It takes about 5 minutes, then add evidence for each role.', ghost('Ask Nova', '#', 'sm')),
            tip('Each role is qualified separately.'), chip_ic('target'), chip_ic('quiz'),
            chip_ic('valid'), ic('chev', 16), chip_ic('badge'), ic('chev', 16), chip_ic('earn'), ic('chev', 16))

# ================================================================ D-05 · newly approved
OFF = T.new(False)
D05 = head('Monday, 30 November', 'Good morning, Ada.', 'You’re approved for Subject Matter · Data Analytics. Two quick steps and offers can start.',
           '<span class="ds-tag green">%sApproved · Junior</span><span class="ds-tag"><i class="vd-pul gy"></i>Educational · under review</span>' % ck(12)) + '''
<section class="ds-card vd-focus ob-in2">
<div class="vd-fh"><h2>Before your first assignment</h2><span class="vd-k">1 of 3 done</span></div>
<div class="vd-bar"><i style="width: 33%%"></i></div>
<ul class="vd-steps3">
<li class="done">%s<div><b>Set your availability</b><small>Weekly hours and time away · in Calendar</small></div><span class="ds-tag green">%sComplete</span></li>
<li>%s<div><b>Set up payouts</b><small>Only needed when you start earning</small></div><span class="ds-tag">Not started</span>%s</li>
<li class="vd-offers {{c%s}}">%s<div><b>Turn on assignment offers</b><small>You choose when to receive offers</small></div>
<button type="button" class="vd-sw" role="switch" aria-checked="{{a%s}}" onClick="{{x%s}}" aria-label="Assignment offers"><i></i></button><span class="vd-swl"><span class="vd-off">Off</span><span class="vd-on">On</span></span></li>
</ul>
</section>
<section class="ds-card vd-next ob-in3"><div class="vd-ch"><h3>What happens next</h3></div>
<ol class="vd-flow"><li>%s<b>Offers arrive in Assignment Requests</b><small>Matched to your approved scope and availability</small></li>
<li>%s<b>You accept the ones that fit</b><small>Each offer shows the role, scope and deadline</small></li>
<li>%s<b>Accepted work appears in My Validations</b><small>Your workspace opens from there</small></li></ol></section>
<div class="vd-two ob-in4">
<section class="ds-card vd-card"><div class="vd-ch"><h3>Approved scope</h3><a class="ds-link sm" href="#">View qualification status</a></div>
<ul class="vd-roles"><li>%s<div><b>Subject Matter</b><small>Data Analytics · valid to 30 Nov 2027</small></div><span class="ds-tag green">Approved</span></li>
<li>%s<div><b>Educational</b><small>Data Analytics</small></div><span class="ds-tag">Under review</span></li></ul>
<p class="vd-note">%sMy Qualifications: approved as Junior. Turn on offers to go live.</p></section>
%s
</div>''' % (chip_ic('cal', 'ok'), ck(12), chip_ic('earn'), ghost('Set up', '#', 'xs'), OFF, chip_ic('send'), OFF, OFF,
            chip_ic('send'), chip_ic('check'), chip_ic('assigned'), chip_ic('target', 'ok'), chip_ic('quiz', 'gy'), ic('badge', 15),
            '<section class="ds-card nova-card vd-nmini">%s<div><span class="vd-k">Your Copilot</span><p><b>Nova</b> can walk you through your first assignment, step by step.</p><div class="vd-nmini-a">%s<span class="vd-cre">%s<span>%s Creio</span></span></div></div></section>' % (nova_av('lg'), ghost('Ask Nova', '#', 'sm'), COIN('vn5', 18), CREIO))

# ================================================================ D-06 · active work
STAGES = ['Initial review', 'Clarification', 'Corrections', 'Final']
def stages(cur):
    return '<span class="vd-st" aria-label="Stage %d of 4: %s">%s</span>' % (cur + 1, STAGES[cur], ''.join('<i class="%s"></i>' % ('d' if i < cur else ('n' if i == cur else '')) for i in range(4)))
CASES = [('SQL', 'Data Analysis with SQL', 'Lead · Subject Matter', 1, 'Clarification · due Thu', 'Response received', 'amber', 'Review', True),
         ('XL', 'Excel for Analysts', 'Team member · Subject Matter', 0, 'Initial review · due 2 Dec', 'In progress', 'blue', 'Continue', False),
         ('PY', 'Python Foundations', 'Team member · Educational', 2, 'Corrections v2 · due 28 Nov', 'Verify corrections', 'amber', 'Verify', True)]
def cases(rows):
    h = ''
    for ini, t, role, st, due, status, tone, act, prim in rows:
        h += ('<li class="vd-case"><span class="vd-cv">%s</span><div class="vd-case-b"><b>%s</b><small>%s</small></div>'
              '<div class="vd-case-s">%s<small>%s</small></div><span class="ds-tag %s">%s</span>%s</li>') % (
            ini, t, role, stages(st), due, tone, status, ghost(act, '#', 'xs'))
    return '<ul class="vd-cases">%s</ul>' % h

def kpi(lbl, val, sub, icon, extra='', tone='cb'):
    return '<div class="vd-kpi">%s<span class="vd-kl">%s</span><b class="vd-kv">%s</b><small>%s</small>%s</div>' % (chip_ic(icon, tone), lbl, val, sub, extra)
D06 = head('Friday, 20 November', 'Good morning, Ada.', '2 things need you today.', STRIP_ACTIVE) + '''
<section class="ds-card vd-focus vd-first ob-in2">
<div class="vd-first-l"><span class="vd-flag"><i class="vd-pul am"></i>Needs you first</span>
<h2>The creator responded to Finding <span class="nw">F-012</span></h2>
<p class="vd-meta">Data Analysis with SQL · VC-0412 · due Thu, 17:00 WAT</p>
<div class="vd-fa">%s%s</div></div>
<div class="vd-thread" aria-hidden="true">
<div class="vd-msg me"><span class="vd-fid">F-012</span><p>Two quiz items test recall only. The outcome asks learners to <em>write</em> joins.</p></div>
<div class="vd-msg them">%s<p>Replaced both items with a hands-on join task and a worked example. Ready for your review.</p><small>Amara · creator · 34m ago</small></div>
<span class="vd-due">%sDue in 2 days</span>
</div>
</section>
<div class="vd-kpis ob-in3">%s%s%s%s</div>
<section class="ds-card vd-card ob-in3"><div class="vd-ch"><h3>Your work</h3><a class="ds-link sm" href="#">My Validations</a></div>%s</section>
<div class="vd-two ob-in4">
<section class="ds-card vd-card vd-cal"><div class="vd-ch"><h3>Coming up</h3><a class="ds-link sm" href="#">Open calendar</a></div>
<div class="vd-ev"><span class="vd-date"><b>26</b><small>THU</small></span><div><b>Rubric clarification</b><small>15:00 WAT · with the creator team</small><span class="vd-avs">%s%s%s</span></div></div><div class="vd-week" aria-label="This week"></div></section>
<section class="ds-card vd-card vd-offers2"><div class="vd-ch"><h3>New offers</h3><a class="ds-link sm" href="#">Assignment Requests</a></div>
<ul class="vd-orows"><li><span class="vd-cv">PB</span><div><b>Power BI Dashboards</b><small>Subject Matter · about 8 hrs</small></div><span class="ds-tag amber">%s2 days left</span></li>
<li><span class="vd-cv">SP</span><div><b>Statistics in Practice</b><small>Subject Matter · about 6 hrs</small></div><span class="ds-tag amber">%s2 days left</span></li></ul>%s</section>
</div>
%s''' % (btn('Review response', '#', 'sm2'), ghost('Open case', '#', 'sm'), av(F1, 'AM', 30), ic('clock', 14),
            kpi('Active assignments', '3', 'of 3 preferred', 'assigned'),
            kpi('Need your action', '2', 'Response · corrections', 'warn', '', 'am'),
            kpi('Due this week', '2', 'Next: Thu 17:00 WAT', 'clock'),
            kpi('Available earnings', NAIRA, '<a class="ds-link sm" href="#">Earnings &amp; Payout</a>', 'earn', '', 'ok'),
            cases(CASES), av(F1, 'AM', 26), av(M1, 'JA', 26), av(ME, 'AO', 26), ic('clock', 12), ic('clock', 12), '',
            nova_band('can summarise a creator’s response, find the rubric line you need or draft your notes. It never makes validation decisions.', ghost('Ask Nova', '#', 'sm')))

WEEK = '<div class="vd-week" aria-label="This week">%s</div>' % ''.join('<span class="%s"><b>%d</b>%s</span>' % ('td' if d == 20 else ('ev' if d == 26 else ''), d, w) for d, w in [(23, 'Mon'), (24, 'Tue'), (25, 'Wed'), (26, 'Thu'), (27, 'Fri'), (28, 'Sat'), (29, 'Sun')])
D06 = D06.replace('<div class="vd-week" aria-label="This week"></div>', WEEK)

# ================================================================ D-07 · no active work
DONE = [('ST', 'Statistics Refresher', 'Inspection · completed 12 Nov', 'Paid'), ('DV', 'Data Visualisation', 'Main validation · completed 4 Nov', 'Settled')]
D07 = head('Friday, 20 November', 'Good morning, Ada.', 'No assignments right now. Offers are on and we’ll let you know when one matches.', STRIP_ACTIVE) + '''
<section class="ds-card vd-focus vd-calm ob-in2">
<div class="vd-radar" aria-hidden="true"><span class="vd-rs"></span><i class="r1"></i><i class="r2"></i><i class="r3"></i><span class="vd-rme">%s</span>
<span class="vd-rt t1">Data Analytics</span><span class="vd-rt t2">Subject Matter</span><span class="vd-rt t3">Mon–Fri · 10 hrs</span></div>
<div class="vd-calm-b"><span class="vd-k">You’re all caught up</span><h2>Listening for offers that fit you</h2>
<p>Offers depend on your approved scope, your availability and each case’s needs. Widening your hours or adding a scope can bring more offers.</p>
<div class="vd-fa">%s%s</div></div>
</section>
<div class="vd-kpis ob-in3">%s%s%s%s</div>
<div class="vd-two ob-in4">
<section class="ds-card vd-card"><div class="vd-ch"><h3>Recently completed</h3><a class="ds-link sm" href="#">My Validations</a></div>
<ul class="vd-cases sm">%s</ul></section>
<section class="ds-card vd-card vd-grow"><div class="vd-ch"><h3>Grow</h3></div>
<div class="vd-tip-c">%s<p>Released feedback suggests strengthening <b>evidence linkage</b>: tie each finding to the rubric line and the exact lesson.</p></div>
<ul class="vd-guides"><li><a href="#">%s<span>Performance &amp; Feedback</span>%s</a></li><li><a href="#">%s<span>Career Progression</span>%s</a></li></ul></section>
</div>
%s''' % (av(ME, 'AO', 44), btn('Review availability', '#', 'sm2'), ghost('Add a qualification', '#', 'sm'),
            kpi('Active assignments', '0', 'Offers on', 'assigned'),
            kpi('Completed', '7', '<a class="ds-link sm" href="#">Last 90 days · view records</a>', 'check', '', 'ok'),
            kpi('On time', '9 of 10', 'Role submissions', 'clock', '<span class="vd-mini"><i style="width: 90%"></i></span>'),
            kpi('Available earnings', NAIRA, '<a class="ds-link sm" href="#">Earnings &amp; Payout</a>', 'earn', '', 'ok'),
            ''.join('<li class="vd-case"><span class="vd-cv gr">%s</span><div class="vd-case-b"><b>%s</b><small>%s · %s</small></div>%s</li>' % (a, b, c, d, ghost('View record', '#', 'xs')) for a, b, c, d in DONE),
            chip_ic('target'), chip_ic('analytics'), ic('chev', 16), chip_ic('path'), ic('chev', 16),
            nova_band('can explain your released feedback in plain words and suggest what to practise next.', ghost('Ask Nova', '#', 'sm')))

# ================================================================ D-08b · returning
AWAY = [('warn', 'am', 'Subject Matter renewal due 30 Dec', 'Keep your approval · about 40 minutes', 'Action needed', 'amber', 'Review'),
        ('play', 'cb', 'Orientation updated to v1.1', 'About 10 minutes to catch up', 'Recommended', 'blue', 'Open'),
        ('earn', 'ok', 'Payout sent · ' + NAIRA, 'Paid 15 Nov to your account ending 4821', 'Paid', 'green', 'View'),
        ('chat', 'cb', '6 new messages in Discussions', 'From case teams you’re part of', 'Unread', '', 'Open')]
DAYS = ''.join('<i class="%s"></i>' % ('aw' if 4 <= d <= 18 else ('td' if d == 20 else '')) for d in range(1, 31))
D08 = head('Friday, 20 November', 'Welcome back, Ada.', 'Your time away ended on 18 Nov and offers resumed. Here’s what changed while you were away.', STRIP_ACTIVE) + '''
<section class="ds-card vd-focus vd-back ob-in2">
<div class="vd-back-b"><span class="vd-k">You were away 4–18 Nov</span><h2>New offers can arrive again</h2><p>Check your hours if anything’s changed.</p><div class="vd-fa">%s%s</div></div>
<div class="vd-away" aria-hidden="true"><div class="vd-away-m"><span>November</span><span class="vd-away-l"><i class="aw"></i>Away<i class="td"></i>Today</span></div><div class="vd-days">%s</div><div class="vd-away-x"><span>1</span><span>4</span><span>18</span><span>20</span><span>30</span></div></div>
</section>
<section class="ds-card vd-card ob-in3"><div class="vd-ch"><h3>While you were away</h3><span class="vd-k">4 updates</span></div>
<ul class="vd-digest">%s</ul></section>
<section class="ds-card vd-card ob-in4"><div class="vd-ch"><h3>Still in progress</h3><a class="ds-link sm" href="#">My Validations</a></div>%s</section>
%s''' % (btn('See new offers', '#', 'sm2'), ghost('Review availability', '#', 'sm'), DAYS,
            ''.join('<li class="vd-dg">%s<div class="vd-case-b"><b>%s</b><small>%s</small></div><span class="ds-tag %s">%s</span>%s</li>' % (chip_ic(i, t), a, b, tn, st, ghost(act, '#', 'xs')) for i, t, a, b, st, tn, act in AWAY),
            cases([CASES[1]]),
            nova_band('can catch you up on what changed in Orientation v1.1 in two minutes.', ghost('Catch me up', '#', 'sm')))

# ================================================================ S0 · layout anatomy
LAYOUT = head('Layout', 'Page title', 'One-line description of the page.', '<span class="ds-tag line">Slim strip: status, filters or one action</span>') + '''
<section class="vd-anat ob-in2"><b>Page content</b><span>Max width 1180 px · 32 px top, 40 px sides · white r20 cards on #F7F9FD · one full-width focus card first</span></section>
<div class="vd-two"><section class="vd-anat sm"><b>Card</b><span>Equal halves, never small side cards</span></section><section class="vd-anat sm"><b>Card</b><span>Equal halves</span></section></div>
<div class="vd-legend"><span><b>Sidebar</b> Work · Coordination · Insight · Economy · Validator · Account</span><span><b>Header</b> Search · Nova + Creio · Help · Notifications · Account</span><span><b>Footer</b> Help &amp; Support · Privacy · Terms</span></div>'''

# ================================================================ application + qualification states (D-02 … D-10b, D-08, D-09)
def path_card(title, k, steps, extra=''):
    return '<section class="ds-card vd-card vd-pathc ob-in3"><div class="vd-ch"><h3>%s</h3><span class="vd-k">%s</span></div>%s%s</section>' % (title, k, lpath(steps), extra)

GUIDES2 = '''<section class="ds-card vd-card"><div class="vd-ch"><h3>Before your first case</h3><a class="ds-link sm" href="#">Validation Centre</a></div>
<ul class="vd-guides"><li><a href="#">%s<span>Tour the validation workspace</span>%s</a></li><li><a href="#">%s<span>Set your weekly hours</span>%s</a></li><li><a href="#">%s<span>Add payout details</span>%s</a></li></ul></section>''' % (
    chip_ic('layers'), ic('chev', 16), chip_ic('cal'), ic('chev', 16), chip_ic('earn'), ic('chev', 16))
GUIDES = '''<section class="ds-card vd-card"><div class="vd-ch"><h3>While you wait</h3><a class="ds-link sm" href="#">Validation Centre</a></div>
<ul class="vd-guides"><li><a href="#">%s<span>How validation works</span>%s</a></li><li><a href="#">%s<span>What makes a good finding</span>%s</a></li><li><a href="#">%s<span>How you earn as a validator</span>%s</a></li></ul></section>''' % (
    chip_ic('valid'), ic('chev', 16), chip_ic('badge'), ic('chev', 16), chip_ic('earn'), ic('chev', 16))
def nova_side(text, act):
    return '<section class="ds-card nova-card vd-nmini">%s<div><span class="vd-k">Your Copilot</span><p><b>Nova</b> %s</p><div class="vd-nmini-a">%s<span class="vd-cre">%s<span>%s Creio</span></span></div></div></section>' % (nova_av('lg'), text, ghost(act, '#', 'sm'), COIN('vns%d' % len(text), 18), CREIO)
def notes(rows):
    return '<ul class="vd-notes">%s</ul>' % ''.join('<li class="%s">%s<div><b>%s</b><small>%s</small></div></li>' % ('new' if n else '', chip_ic(i, t), a, b) for i, t, a, b, n in rows)

def checks(title, rows):
    return '<section class="ds-card vd-card"><div class="vd-ch"><h3>%s</h3></div><ul class="vd-chk">%s</ul></section>' % (title, ''.join('<li><span class="vd-dot"></span><div><b>%s</b><small>%s</small></div></li>' % (a, b) for a, b in rows))

APPLY_DONE = ('Apply', 'done', 'Readiness done · 19 Nov')


# ---- D-03 · under review
D03 = head('Friday, 20 November', 'Hi Ada, you’re all done for now.', 'Reviewers are checking your application. There’s nothing you need to do.',
           '<span class="ds-tag"><i class="vd-pul gy"></i>Under review</span><span class="ds-tag line">Subject Matter · Educational</span>') + '''
<section class="ds-card vd-focus vd-wait ob-in2">
<div class="vd-wait-v" aria-hidden="true"><div class="vd-doc"><span class="vd-doc-h">%s<b>Your application</b></span><i></i><i></i><i class="s"></i><span class="vd-doc-r">%s<span>ID verified</span></span><span class="vd-doc-r">%s<span>Evidence · 4 items</span></span><span class="vd-scan"></span></div>
<span class="vd-rv">%s</span></div>
<div class="vd-wait-b"><span class="vd-k">Application review · in progress</span><h2>Reviewers are reading your evidence</h2>
<p>This usually takes 3–5 working days. You’ll get a notification and an email with the decision.</p>
<ul class="vd-outc"><li><i class="ok"></i>Approved</li><li><i class="am"></i>More info needed</li><li><i class="gy"></i>Not approved</li></ul>
<div class="vd-fa">%s</div></div>
</section>
%s
<div class="vd-two ob-in4">%s%s</div>''' % (chip_ic('file'), ck(11), ck(11), av(M2, 'RV', 40), ghost('See what you sent', '#', 'sm'),
     path_card(JT, 'Step 2 of 5 · Review', J(('done', 'Readiness done · 19 Nov'), ('now', 'Usually 3–5 working days'), ('to', 'Opens once approved'), ('to', 'Practice, then the Role Assessment'), ('to', 'Your first case'))),
     GUIDES, nova_side('can explain what reviewers look for in your evidence, so nothing surprises you.', 'Ask Nova'))

# ---- D-04 · reviewer needs info
D04 = head('Friday, 20 November', 'Good morning, Ada.', 'A reviewer needs one thing from you.',
           '<span class="ds-tag">Under review</span><span class="ds-tag amber"><i class="vd-pul am"></i>Action needed</span>') + '''
<section class="ds-card vd-focus vd-first ob-in2">
<div class="vd-first-l"><span class="vd-flag"><i class="vd-pul am"></i>Needs you first</span>
<h2>A reviewer needs more information</h2>
<p class="vd-meta">Subject Matter · Data Analytics · respond by Tue 24 Nov, 17:00 WAT</p>
<div class="vd-fa">%s%s</div></div>
<div class="vd-thread" aria-hidden="true">
<div class="vd-msg them">%s<p>Please add a work sample that shows SQL analysis you led.</p><small>Application reviewer · today, 09:12</small></div>
<div class="vd-msg draft"><span class="vd-up">%s</span><p>Add a file or a link<small>PDF, image or URL · up to 20 MB</small></p></div>
<span class="vd-due">%sDue in 4 days</span>
</div>
</section>
%s''' % (btn('Respond to request', '#', 'sm2'), ghost('Ask Nova what to send', '#', 'sm'), av(M2, 'RV', 30), ic('upload', 18), ic('clock', 14),
     path_card(JT, 'Step 2 of 5 · paused until you reply', J(('done', 'Readiness done · 19 Nov'), ('am', 'Paused · waiting for you'), ('to', 'Opens once approved'), ('to', 'Practice, then the Role Assessment'), ('to', 'Your first case'))))
D04 += '<div class="vd-two ob-in4">%s%s</div>' % (checks('What makes a strong work sample', [('Shows your part', 'Say what you led, not just what the team did'), ('Recent', 'From the last 3 years where you can'), ('Safe to share', 'Remove client names and personal data')]),
     nova_side('can suggest which of your projects fits this request best, and how to describe it.', 'Ask Nova'))

# ---- D-03c · not approved
D03C = head('<span class="vd-seal gy">%s</span><span class="ds-tag vd-stp">Not approved</span>' % ic('x', 24, 2.6), 'Hi Ada, here’s our decision.', 'We’ve finished reviewing your application.', '', 'out') + '''
<section class="ds-card vd-focus vd-no ob-in2">
<div class="vd-no-b"><span class="vd-k">Decision · 23 Nov</span><h2>Your application wasn’t approved this time</h2>
<blockquote class="vd-why"><span>Reason from the reviewer</span>The evidence didn’t show enough recent hands-on work in Data &amp; Analytics.</blockquote>
<p>Training stays locked for now. You can apply again with updated evidence, or ask us about the decision.</p>
<div class="vd-fa">%s%s</div></div>
<div class="vd-again" aria-hidden="true"><span class="vd-k">You can reapply from</span><span class="vd-cald"><small>DEC</small><b>23</b></span><span class="vd-cnt"><b>30</b> days to go</span><div class="vd-cbar"><i style="width: 8%%"></i></div><small>Tip: recent work samples count most.</small></div>
</section>
%s''' % (btn('See the decision', '#', 'sm2'), ghost('Contact support', '#', 'sm'),
     path_card(JT, 'Review completed 23 Nov', J(('done', 'Readiness done · 19 Nov'), ('x', 'Not approved · reapply after 23 Dec'), ('to', 'Approved applicants only'), ('to', 'Approved applicants only'), ('to', 'Approved applicants only'))))
D03C += '<div class="vd-two ob-in4">%s%s</div>' % (checks('Before you reapply', [('Add recent hands-on work', 'Projects from the last 3 years you led'), ('Link evidence to each area', 'Say which skill each item proves'), ('Keep certificates current', 'Expired ones aren’t counted')]),
     nova_side('can look over your evidence with you and point out gaps before you reapply.', 'Plan with Nova'))

# ---- D-03b · application approved
QPATH = lambda a, b, c, d: [('Application approved', 'done', 'Reviewed 23 Nov'), ('Common orientation', a[0], a[1]), ('Role training', b[0], b[1]), ('Workspace assessment', c[0], c[1]), ('Eligible for assignments', d[0], d[1])]
D03B = '<div class="vd-cele" aria-hidden="true">%s</div>' % kit.conf() + head('<span class="vd-seal">%s</span><span class="ds-tag green vd-stp">%sApplication approved</span>' % (ck(26, 3), ck(12)), 'Good news, Ada.',
           'Reviewers approved your identity and evidence for Subject Matter · Data &amp; Analytics. Educational is still under review.', '', 'out') + '''
<section class="ds-card vd-focus vd-unlock ob-in2">
<div class="vd-fh"><h2>Your training is open</h2><span class="vd-k">Step 3 of 5 · about 3 hours, at your pace</span></div>
%s
<div class="vd-unl">%s<div><b>Start with orientation</b><small>6 short modules, each with a 5-question check</small></div>%s</div>
</section>
<div class="vd-two ob-in4">
<section class="ds-card vd-card"><div class="vd-ch"><h3>Your roles</h3><a class="ds-link sm" href="#">See what was approved</a></div>
<ul class="vd-roles"><li>%s<div><b>Subject Matter</b><small>Data &amp; Analytics</small></div><span class="ds-tag green">Approved to train</span></li>
<li>%s<div><b>Educational</b><small>Data &amp; Analytics</small></div><span class="ds-tag">In application</span></li></ul></section>
<section class="ds-card vd-card"><div class="vd-ch"><h3>Recent</h3><span class="vd-k">Also sent by email</span></div>%s</section>
</div>''' % (lpath(J(('done', 'Readiness done · 19 Nov'), ('done', 'Approved 23 Nov'), ('now', 'Open now'), ('to', 'Practice, then the Role Assessment'), ('to', 'Once you pass'))),
     chip_ic('play'), btn('Start orientation', '#', 'sm2'), chip_ic('target', 'ok'), chip_ic('quiz', 'gy'),
     notes([('check', 'ok', 'Application approved', 'Just now', True), ('file', 'cb', 'Readiness submitted', '21 Nov', False)]))

# ---- D-02 · approved, orientation in progress
MODS = [('Welcome', 'done'), ('Your role', 'done'), ('How it works', 'now'), ('Evidence', 'to'), ('Fairness', 'to'), ('Teamwork', 'to')]
D02 = head('Tuesday, 24 November', 'Good morning, Ada.', 'Your application is approved. Next: orientation and your practical assessment.',
           '<span class="ds-tag green">%sApproved applicant</span><span class="ds-tag blue"><i class="vd-pul"></i>Orientation in progress</span>' % ck(12)) + '''
<section class="ds-card vd-focus vd-ori ob-in2">
<div class="vd-ori-l">%s<div class="vd-ready-t"><b>Validator orientation</b><span>2 of 6 modules done. About 35 minutes left.</span></div></div>
<div class="vd-ori-r"><span class="vd-k">Up next</span>
<div class="vd-mnext"><span class="vd-mno">03</span><div><b>How course validation works</b><small>About 8 minutes, then a 5-question check</small></div>%s</div>
<ol class="vd-mods" aria-label="Modules">%s</ol></div>
</section>
%s
%s''' % (ring(33, '2/6', 'modules', 'vr2'), btn('Continue', '#', 'sm2'),
     ''.join('<li class="%s"><i></i><span>%s</span></li>' % (st, t) for t, st in MODS),
     path_card(JT, 'Step 3 of 5 · Training', J(('done', 'Readiness done · 19 Nov'), ('done', 'Approved 23 Nov'), ('now', 'Orientation 2 of 6'), ('to', 'Practice, then the Role Assessment'), ('to', 'Automatic once you pass')),
               '<p class="vd-note">%sMy Qualifications: orientation 2 of 6 · role training · workspace assessment · result. <a class="ds-link sm" href="#">View qualification status</a></p>' % ic('badge', 15)),
     nova_band('suggests Module 3 next. It explains how a case moves from offer to decision, which makes the rest click.', ghost('Ask about Module 3', '#', 'sm')))

# ---- D-10 · assessment submitted, awaiting result
D10 = head('Thursday, 26 November', 'Hi Ada, your assessment is in.', 'We’re marking it now. There’s nothing you need to do.',
           '<span class="ds-tag blue"><i class="vd-pul"></i>Awaiting result</span>') + '''
<section class="ds-card vd-focus vd-mark ob-in2">
<div class="vd-mark-b"><span class="vd-k">Submitted 26 Nov · 14:47 WAT</span><h2>Your Role Assessment is being marked</h2>
<p>Most questions are marked automatically; short answers are read by a person. When you pass, you become eligible for assignments straight away.</p>
<div class="vd-fa">%s</div></div>
<div class="vd-mark-v"><div class="vd-mrow"><span class="vd-k">Answered</span><b>28 of 30</b><div class="vd-seg">%s</div></div>
<div class="vd-mrow"><span class="vd-k">Marked automatically</span><b>24 questions</b><span class="ds-tag green">%sDone</span></div>
<div class="vd-mrow"><span class="vd-k">Short answers</span><b>4 with a marker</b><span class="ds-tag blue"><i class="vd-pul"></i>Reading</span></div>
<small class="vd-mn">Result usually within 2 working days · notification and email</small></div>
</section>
%s
<div class="vd-two ob-in4">%s%s</div>''' % (ghost('View submission', '#', 'sm'),
     ''.join('<i class="%s"></i>' % ('a' if i < 24 else ('m' if i < 28 else '')) for i in range(30)), ck(12),
     path_card(JT, 'Step 4 of 5 · Assessment', J(('done', 'Readiness done · 19 Nov'), ('done', 'Approved 23 Nov'), ('done', 'Completed 25 Nov'), ('now', 'Submitted 26 Nov · being marked'), ('to', 'Automatic when you pass'))),
     GUIDES2, nova_side('can recap the validation flow while you wait, so your first case feels familiar.', 'Ask Nova'))

# ---- D-10b · passed, eligible
D10B = '<div class="vd-cele" aria-hidden="true">%s</div>' % kit.conf() + head('<span class="vd-seal">%s</span><span class="ds-tag green vd-stp">%sYou passed · 86%%</span>' % (ck(26, 3), ck(12)), 'Congratulations, Ada!',
           'You passed the Subject Matter Validator Role Assessment. A few final checks, then you’re live for Subject Matter · Data &amp; Analytics.', '', 'out') + '''
<section class="ds-card vd-focus vd-score ob-in2">
<div class="vd-score-v">%s<span class="vd-pm" style="--pm: 70%%"><i></i>Pass mark 70%%</span></div>
<div class="vd-score-b"><span class="vd-k">Your result</span><h2>You’re through to the final checks</h2>
<ul class="vd-bands"><li><span>Evidence &amp; findings</span><div class="vd-bnd"><i style="width: 92%%"></i></div><b>92%%</b></li><li><span>Subject depth</span><div class="vd-bnd"><i style="width: 85%%"></i></div><b>85%%</b></li><li><span>Using the rubric</span><div class="vd-bnd"><i style="width: 80%%"></i></div><b>80%%</b></li></ul>
<div class="vd-fa">%s%s</div></div>
</section>
%s<section class="ds-card vd-next ob-in4"><div class="vd-ch"><h3>What happens next</h3></div>
<ol class="vd-flow"><li>%s<b>We verify your evidence</b><small>Usually 2 working days</small></li>
<li>%s<b>Authorization and workspace setup</b><small>Secure sign-in, hours and payout details</small></li>
<li>%s<b>You’re live and offers can arrive</b><small>Matched to Subject Matter · Data &amp; Analytics</small></li></ol></section>''' % (ring(86, '86%', 'score', 'vr3', 150, True), btn('Track my qualification', 'QU-01-Pending.dc.html', 'sm2'), ghost('View my result', '#', 'sm'),
     path_card(JT, 'Stage 5 of 5 · final checks', J(('done', 'Readiness done · 19 Nov'), ('done', 'Approved 23 Nov'), ('done', 'Completed 25 Nov'), ('done', 'Passed 26 Nov · 86%'), ('now', 'Final checks'))),
     chip_ic('file'), chip_ic('lock'), chip_ic('send'))

# ---- D-08 · offers paused
D08P = head('Friday, 20 November', 'Hi Ada.', 'Your offers are paused. You won’t get new assignment offers until you resume.',
            (LIVE % 'Active validator') + '<span class="ds-tag">Offers paused</span><span class="ds-tag line">Subject Matter · Data Analytics</span>') + '''
<section class="ds-card vd-focus vd-calm vd-pz ob-in2">
<div class="vd-radar off" aria-hidden="true"><i class="r1"></i><i class="r2"></i><i class="r3"></i><span class="vd-rme">%s</span><span class="vd-pzb"><i></i><i></i></span></div>
<div class="vd-calm-b"><span class="vd-k">Paused since 12 Nov · until you resume</span><h2>Taking a break from new offers</h2>
<p>Work you already accepted carries on as normal. Your approvals and earnings aren’t affected.</p>
<div class="vd-fa">%s%s</div></div>
</section>
<div class="vd-kpis ob-in3">%s%s%s%s</div>
<section class="ds-card vd-card ob-in3"><div class="vd-ch"><h3>Still in progress</h3><a class="ds-link sm" href="#">My Validations</a></div>%s</section>
%s''' % (av(ME, 'AO', 44), btn('Resume offers', '#', 'sm2'), ghost('Change pause', '#', 'sm'),
     kpi('Paused for', '8 days', 'Since 12 Nov', 'clock'), kpi('Active assignments', '1', 'Carries on as normal', 'assigned'),
     kpi('Completed', '7', 'Last 90 days', 'check', '', 'ok'), kpi('Available earnings', NAIRA, '<a class="ds-link sm" href="#">Earnings &amp; Payout</a>', 'earn', '', 'ok'), cases([CASES[1]]),
     nova_band('can help you plan your return: what’s due, and which hours bring the most offers.', ghost('Plan my return', '#', 'sm')))

# ---- D-09 · restricted
CAN = [('assigned', 'ok', 'Finish accepted work', 'Python Foundations · due 28 Nov', 'Allowed', 'green', ghost('Open', '#', 'xs')),
       ('earn', 'ok', 'Earnings and payouts', 'Unchanged', 'Allowed', 'green', ''),
       ('send', 'gy', 'New assignment offers', 'Paused until the review closes', 'Paused', '', '')]
D09 = head('Friday, 20 November', 'Good morning, Ada.', 'Some actions are limited on your account.',
           (LIVE % 'Active validator') + '<span class="ds-tag amber">Restricted</span>') + '''
<section class="ds-card vd-focus vd-rst ob-in2">
<span class="vd-rst-i">%s</span>
<div class="vd-rst-b"><span class="vd-flag"><i class="vd-pul am"></i>Account restricted</span><h2>New assignments are paused while a review is open</h2><p class="vd-meta">Decision <span class="nw">RV-0031</span> · from 18 Nov</p>
<p>Reason: a finding on a recent case is being double-checked. Your current work, earnings and support are not affected.</p>
<div class="vd-fa">%s%s</div></div>
</section>
<section class="ds-card vd-card ob-in3"><div class="vd-ch"><h3>What you can still do</h3></div>
<ul class="vd-can">%s</ul></section>
%s''' % (ic('warn', 26), btn('View decision', '#', 'sm2'), ghost('Contact support', '#', 'sm'),
     ''.join('<li class="%s">%s<div><b>%s</b><small>%s</small></div><span class="ds-tag %s">%s%s</span>%s</li>' % ('no' if t == 'gy' else '', chip_ic(i, 'cb' if t == 'ok' else t), a, b, tn, ck(12) if tn else '', s, x) for i, t, a, b, s, tn, x in CAN),
     nova_band('can explain how reviews work and what usually happens next. It can’t see or change the decision.', ghost('Ask Nova', '#', 'sm')))

# ================================================================ S0 · patterns (page states, dialogs)
def spec(label, inner, note='', cls=''):
    return '<section class="pt %s"><span class="pt-l">%s</span><div class="pt-s">%s</div>%s</section>' % (cls, label, inner, ('<p class="pt-n">%s</p>' % note) if note else '')
SPIN = '<i class="vx-spin" aria-hidden="true"></i>'
PILLS = [('green', ck(12), 'Complete'), ('blue', '<i class="vd-pul"></i>', 'In progress'), ('', '', 'Not started'), ('amber', '', 'Action needed'),
         ('amber', ic('clock', 12), 'Overdue'), ('', '<i class="vd-pul gy"></i>', 'Under review'), ('line', ic('lock', 12), 'Locked')]
PSTATES = head('Patterns', 'Page states', 'Designed once and used on every page. Each section says which ones apply.', '<span class="ds-tag line">Validator studio</span>') + '''
<div class="pt-g ob-in2">
%s
%s
%s
%s
%s
%s
</div>''' % (
    spec('Loading · skeleton', '<div class="sk"><i class="a"></i><div><i class="b"></i><i class="c"></i></div><i class="d"></i></div><div class="sk"><i class="a"></i><div><i class="b"></i><i class="c"></i></div><i class="d"></i></div><div class="sk"><i class="a"></i><div><i class="b"></i><i class="c"></i></div><i class="d"></i></div>',
         'For lists and cards. Never show “0” or “nothing here” while loading.', 's2'),
    spec('Empty', '<div class="vx-empty"><div class="vx-ev" aria-hidden="true"><i></i><i></i><span>%s</span></div><b>No assignment offers yet</b><p>Offers appear here when they match your approved scope and availability.</p>%s</div>' % (ic('send', 22), ghost('Check availability', '#', 'sm')), '', 's2'),
    spec('Error · couldn’t load', '<div class="vx-empty err"><span class="vx-ei">%s</span><b>We couldn’t load your assignments</b><p>Your work is safe. This isn’t an empty list.</p><div class="vx-acts">%s<a class="ds-link sm" href="#">Contact support</a></div></div>' % (ic('warn', 22), btn('Try again', '#', 'sm2')), '', 's2'),
    spec('Offline · banner', '<div class="vx-off"><span class="vx-offi">%s</span><span><b>You’re offline.</b> Showing what was last saved. Changes will sync when you’re back.</span></div><div class="vx-ghostpg"><i></i><i></i><i class="s"></i></div>' % ic('globe', 18),
         'Sits under the header. Submitting and paying are disabled while offline.', 's6'),
    spec('Restricted · notice', '<div class="vx-rst"><span class="vd-ic am">%s</span><div><b>New assignments are paused on your account</b><small>Your current work, earnings and support are not affected.</small></div>%s</div>' % (ic('warn', 19), ghost('See why', '#', 'xs')), 'Shown at the top of any page an account restriction affects.', 's3'),
    spec('Page status · pills', '<div class="vx-pills">%s</div>' % ''.join('<span class="ds-tag %s">%s%s</span>' % (t, i, l) for t, i, l in PILLS),
         'One vocabulary across the studio. Colour always comes with a word.', 's3'))

def dlg(title, text, acts, extra='', tone=''):
    return '<div class="vx-dlg %s" role="dialog" aria-label="%s"><b>%s</b><p>%s</p><div class="vx-dlga">%s</div>%s</div>' % (tone, title, title, text, acts, extra)
PDIALOGS = head('Patterns', 'Dialogs, toasts and inputs', 'Shared building blocks for confirmations and feedback.', '<span class="ds-tag line">Validator studio</span>') + '''
<div class="pt-g ob-in2">
%s
%s
%s
%s
%s
</div>''' % (
    spec('Unsaved changes', dlg('Leave without saving?', 'You have changes that haven’t been saved.', ghost('Keep editing', '#', 'sm') + btn('Save &amp; leave', '#', 'sm2'), '<a class="vx-disc" href="#">Discard changes</a>'), 'Discard is a text link under the buttons.', 's3'),
    spec('Confirm · important', dlg('Submit your role decision?', 'After submitting, your decision is locked. You can still message the lead.', ghost('Cancel', '#', 'sm') + btn('Submit decision', '#', 'sm2'), '', 'ic'), 'The primary repeats the action, never just “OK”.', 's3'),
    spec('Confirm · destructive', dlg('Decline this offer?', 'The offer goes to another validator. This can’t be undone.', ghost('Keep offer', '#', 'sm') + '<a class="vx-danger" href="#">Decline</a>', '', 'dz'), 'Red only for the destructive button.', 's2'),
    spec('Toasts', '<div class="vx-toasts"><div class="vx-toast">%s<span>Draft saved</span><a class="ds-link sm" href="#">Undo</a><i class="vx-tt"></i></div><div class="vx-toast err">%s<span>Couldn’t save. Check your connection.</span><a class="ds-link sm" href="#">Retry</a></div></div>' % (ck(13), ic('warn', 15)),
         'Bottom-centre, 5 seconds. Never the only place a result is shown.', 's2'),
    spec('Field error · processing', '<div class="vx-field"><label for="vxdn">Display name</label><input id="vxdn" class="ds-in err" value="" placeholder="How validators will see you"><small class="vx-ferr">%s Add a display name to continue.</small></div><div class="vx-proc"><span class="ds-btn sm2 busy" aria-disabled="true">%s<span>Submitting…</span></span>%s</div>' % (ic('warn', 13), SPIN, btn('Submit', '#', 'sm2')),
         'Buttons disable while working, so nothing is sent twice.', 's2'))

STATES = [('layout', LAYOUT, 'cb'), ('new', D01, 'cb'), ('approved', D05, 'ok'), ('active', D06, 'cb'), ('nowork', D07, 'gy'), ('returning', D08, 'cb'),
          ('review', D03, 'gy'), ('info', D04, 'am'), ('declined', D03C, 'gy'), ('approvedapp', D03B, 'ok'), ('qualifying', D02, 'cb'),
          ('marking', D10, 'cb'), ('passed', D10B, 'ok'), ('paused', D08P, 'gy'), ('restricted', D09, 'am'),
          ('pstates', PSTATES, 'cb'), ('pdialogs', PDIALOGS, 'cb')]
BADGES = {'Assignment Requests': '2', 'My Validations': '3', 'Discussions': '4'}

def body():
    blocks = ''.join('<sc-if value="{{s_%s}}" hint-placeholder-val="{{ %s }}">%s</sc-if>\n' % (k, 'true' if k == 'active' else 'false', h) for k, h, _ in STATES)
    return shell('Dashboard', BADGES, blocks)

TONES = {k: t for k, _, t in STATES}
JS = T.js() + SHELL_JS + '''var ST = %s, TONES = %s;
class Component extends DCLogic {
  renderVals() {
    var self = this, s = this.props.state || 'active', v = togVals(this);
    ST.forEach(function (k) { v['s_'.concat(k)] = k === s; });
    v.tone = TONES[s] || 'cb';
    v.rootCls = ['new', 'review', 'info', 'declined', 'approvedapp', 'qualifying', 'marking', 'passed'].indexOf(s) > -1 ? 'v-app' : '';
    shellVals(this, v);
    return v;
  }
}''' % (json.dumps([k for k, _, _ in STATES]), json.dumps(TONES))

CSS = open(os.path.join(HERE, 'vb1.css')).read()

write('Validator.dc.html', doc('Validator · shell and dashboard · shared source', kit.KIT_CSS + '\n' + dash.DASH_CSS + l4kit.BASE_CSS + SHELL_CSS + CSS, body(), JS, (1440, 1400)))

BOARDS = [('S0-Layout', 'Shell · layout: sidebar, header, footer', {'state': 'layout'}),
          ('S0-Bell', 'Shell · notifications (bell)', {'state': 'active', 'ov': 'bell'}),
          ('S0-Account', 'Shell · account menu', {'state': 'active', 'ov': 'me'}),
          ('S0-Copilot', 'Shell · Nova pill · Creio quick view', {'state': 'active', 'ov': 'cop'}),
          ('S0-AskCopilot', 'Shell · Ask Nova panel', {'state': 'active', 'ov': 'ask'}),
          ('D-01-NewJoined', 'Dashboard · just joined (readiness 2 of 4)', {'state': 'new'}),
          ('D-05-Activated', 'Dashboard · newly approved: setup and offers', {'state': 'approved'}),
          ('D-06-ActiveWork', 'Dashboard · active work', {'state': 'active'}),
          ('D-07-NoWork', 'Dashboard · no active work', {'state': 'nowork'}),
          ('D-08b-Returning', 'Dashboard · back after time away', {'state': 'returning'}),
          ('S0-Patterns-States', 'Patterns · page states', {'state': 'pstates'}),
          ('S0-Patterns-Dialogs', 'Patterns · dialogs, toasts and inputs', {'state': 'pdialogs'}),
          ('D-03-UnderReview', 'Dashboard · application under review', {'state': 'review'}),
          ('D-04-ActionNeeded', 'Dashboard · reviewer needs more information', {'state': 'info'}),
          ('D-03c-NotApproved', 'Dashboard · application not approved', {'state': 'declined'}),
          ('D-03b-ApprovedNotice', 'Dashboard · application approved', {'state': 'approvedapp'}),
          ('D-02-Qualifying', 'Dashboard · orientation in progress', {'state': 'qualifying'}),
          ('D-10-AwaitingResult', 'Dashboard · assessment submitted, awaiting result', {'state': 'marking'}),
          ('D-10b-ResultReady', 'Dashboard · passed, eligible for assignments', {'state': 'passed'}),
          ('D-08-Paused', 'Dashboard · offers paused', {'state': 'paused'}),
          ('D-09-Restricted', 'Dashboard · restricted', {'state': 'restricted'})]
H = json.load(open(os.path.join(HERE, 'vb1_h.json'))) if os.path.exists(os.path.join(HERE, 'vb1_h.json')) else {}
for code, title, props in BOARDS:
    hd = H.get(code + '.dc.html', 1400); hm = H.get(code + '-Mobile.dc.html', 2600)
    write(code + '.dc.html', wrapper(title + ' · Desktop', 'Validator', props, 1440, hd))
    write(code + '-Mobile.dc.html', wrapper(title + ' · Mobile', 'Validator', props, 390, hm))
json.dump([[c, t, p] for c, t, p in BOARDS], open(os.path.join(HERE, 'vb1_boards.json'), 'w'))
print('ok', len(BOARDS) * 2 + 1, 'files')
