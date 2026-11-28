"""Link 5 · Batch 1 (first 10): validator shell + dashboard.

Validator.dc.html  shared source
  prop state: layout | new | approved | active | nowork | returning
  prop ov:    '' | bell | me | cop | ask   (top-bar overlays; also toggle in Play)
Boards: S0-Layout, S0-Bell, S0-Account, S0-Copilot, S0-AskCopilot, D-01, D-05, D-06, D-07, D-08b (+ -Mobile each).
Client content kept; layouts designed from scratch.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from v5kit import *

T = Toggles()

def ring(pct, big, small, uid, size=132):
    r = 52; c = 2 * 3.14159 * r
    return ('<div class="vd-ring" style="width: %dpx; height: %dpx"><svg viewBox="0 0 120 120" aria-hidden="true"><defs><linearGradient id="%s" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5C86FF"></stop><stop offset="1" stop-color="#1652F0"></stop></linearGradient></defs>'
            '<circle cx="60" cy="60" r="%d" class="vd-ring-t"></circle><circle cx="60" cy="60" r="%d" class="vd-ring-f" stroke="url(#%s)" style="stroke-dasharray: %.1f; --off: %.1f"></circle></svg>'
            '<span class="vd-ring-c"><b>%s</b><small>%s</small></span></div>') % (size, size, uid, r, r, uid, c, c * (1 - pct / 100.0), big, small)

def chip_ic(name, tone='cb'):
    return '<span class="vd-ic %s">%s</span>' % (tone, ic(name, 19))

def nova_band(text, actions):
    return ('<section class="ds-card nova-card vd-nova ob-in4">%s<div class="vd-nova-b"><span class="vd-k">Your Copilot</span><p><b>Nova</b> %s</p></div>'
            '<div class="vd-nova-a">%s<span class="vd-cre">%s<span>%s Creio available</span></span></div></section>') % (nova_av('lg'), text, actions, COIN('vnb%d' % len(text), 18), CREIO)

def head(eyebrow, h1, sub, strip, ecls=''):
    return ('<div class="vd-head ob-in"><div class="vd-hl"><span class="vd-eye %s">%s</span><h1 class="vd-h1">%s</h1><p class="vd-sub">%s</p></div>'
            '<div class="vd-strip">%s</div></div>') % (ecls, eyebrow, h1, sub, strip)

LIVE = '<span class="ds-tag green"><i class="lv-d"></i>%s</span>'
STRIP_ACTIVE = (LIVE % 'Active validator') + '<span class="ds-tag blue"><i class="vd-pul"></i>Offers on</span><span class="ds-tag line">Subject Matter · Data Analytics</span>'

# ================================================================ D-01 · just joined
PATH1 = [('Apply', 'done', 'Sent 14 Nov'), ('Readiness', 'now', '2 of 4 done'), ('Application review', 'to', 'About 3 days'), ('Orientation & training', 'to', 'After approval'), ('Validating', 'to', 'Your first case')]
def vpath(steps):
    h = ''
    for i, (t, st, d) in enumerate(steps):
        h += '<li class="vp-s %s"><span class="vp-n">%s</span><b>%s</b><small>%s</small></li>' % (st, ck(14) if st == 'done' else str(i + 1), t, d)
    return '<ol class="vp" aria-label="Your path to validating">%s</ol>' % h

def task(icon, t, d, status, action, tone='cb', lock=False, href='#'):
    return ('<li class="vd-task%s">%s<div class="vd-task-b"><b>%s</b><small>%s</small></div><span class="ds-tag%s">%s</span>%s</li>') % (
        ' lock' if lock else '', chip_ic(icon, 'gy' if lock else tone), t, d, ' line' if lock else '', status,
        ('<span class="vd-lk">%s</span>' % ic('lock', 16)) if lock else ghost(action, href, 'sm'))

D01 = head('Friday, 20 November', 'Welcome, Ada.', 'Finish your Readiness list so we can review your application. Take it at your own pace. Your progress is saved.',
           '<span class="ds-tag">Applicant</span><span class="ds-tag line">Subject Matter · Educational</span>') + '''
<section class="ds-card vd-focus ob-in2">
<div class="vd-fh"><h2>Your path to validating</h2><span class="vd-k">2 to go before application review</span></div>
%s
<div class="vd-ready">
<div class="vd-ready-l">%s<div class="vd-ready-t"><b>Readiness</b><span>2 of 4 done. Your identity check and evidence are next.</span>%s</div></div>
<div class="vd-ready-r"><div class="vd-lh"><span>Next on your list</span><a class="ds-link sm" href="#">See all 4</a></div>
<ul class="vd-tasks">%s%s%s</ul></div>
</div>
</section>
%s
<div class="vd-two ob-in4">
<section class="ds-card vd-card"><div class="vd-ch"><h3>Your requested roles%s</h3></div>
<ul class="vd-roles"><li>%s<div><b>Subject Matter</b><small>Data &amp; Analytics</small></div><span class="ds-tag">In application</span></li>
<li>%s<div><b>Educational</b><small>Data &amp; Analytics</small></div><span class="ds-tag">In application</span></li></ul></section>
<section class="ds-card vd-card"><div class="vd-ch"><h3>While you get set up</h3><a class="ds-link sm" href="#">Validation Centre</a></div>
<ul class="vd-guides"><li><a href="#">%s<span>How validation works</span>%s</a></li><li><a href="#">%s<span>What makes a good finding</span>%s</a></li><li><a href="#">%s<span>How you earn as a validator</span>%s</a></li></ul></section>
</div>''' % (vpath(PATH1), ring(50, '50%', 'ready', 'vr1'), btn('Open Readiness', '#', 'sm2'),
            task('user', 'Verify your identity', 'Government ID and a quick selfie · about 5 min', 'Not started', 'Start'),
            task('file', 'Credentials &amp; evidence', 'Degrees, certificates and work examples', 'Not started', 'Start'),
            task('play', 'Validator orientation', '6 modules · role training · workspace assessment', 'After approval', '', lock=True),
            nova_band('suggests starting with your identity check. It takes about 5 minutes. Then add evidence for each role.', ghost('Verify identity', '#', 'sm')),
            tip('Each role is qualified separately.'), chip_ic('target'), chip_ic('quiz'),
            chip_ic('valid'), ic('chev', 16), chip_ic('badge'), ic('chev', 16), chip_ic('earn'), ic('chev', 16))

# ================================================================ D-05 · newly approved
OFF = T.new(False)
D05 = '''<div class="vd-cele" aria-hidden="true">%s</div>''' % kit.conf() + head('<span class="vd-seal">%s</span><br>You’re approved' % ck(26, 3), 'Congratulations, Ada.',
           'Approved: Subject Matter Validator · Data Analytics. Educational is still under review.',
           '<span class="ds-tag green">%sApproved · Junior</span><span class="ds-tag">Educational · under review</span>' % ck(12), 'ok') + '''
<section class="ds-card vd-focus ob-in2">
<div class="vd-fh"><h2>Before your first assignment</h2><span class="vd-k">1 of 3 done</span></div>
<div class="vd-bar"><i style="width: 33%%"></i></div>
<ul class="vd-steps3">
<li class="done">%s<div><b>Set your availability</b><small>Weekly hours and time away · in Calendar</small></div><span class="ds-tag green">%sComplete</span></li>
<li>%s<div><b>Set up payouts</b><small>Only needed when you start earning</small></div><span class="ds-tag">Not started</span>%s</li>
<li class="vd-offers {{c%s}}">%s<div><b>Turn on assignment offers</b><small>You choose when to receive offers</small></div>
<button type="button" class="vd-sw" role="switch" aria-checked="{{a%s}}" onClick="{{x%s}}" aria-label="Assignment offers"><i></i></button><span class="vd-swl"><span class="vd-off">Off</span><span class="vd-on">On</span></span></li>
</ul>
<div class="vd-fa">%s</div>
</section>
<section class="ds-card vd-next ob-in3"><div class="vd-ch"><h3>What happens next</h3></div>
<ol class="vd-flow"><li>%s<b>Offers arrive in Assignment Requests</b><small>Matched to your approved scope and availability</small></li>
<li>%s<b>You accept the ones that fit</b><small>Each offer shows the role, scope and deadline</small></li>
<li>%s<b>Accepted work appears in My Validations</b><small>Your workspace opens from there</small></li></ol></section>
<div class="vd-two ob-in4">
<section class="ds-card vd-card"><div class="vd-ch"><h3>Approved scope</h3><a class="ds-link sm" href="#">View qualification status</a></div>
<ul class="vd-roles"><li>%s<div><b>Subject Matter</b><small>Data Analytics · valid to 30 Nov 2027</small></div><span class="ds-tag green">Approved</span></li>
<li>%s<div><b>Educational</b><small>Data Analytics</small></div><span class="ds-tag">Under review</span></li></ul>
<p class="vd-note">%sMy Qualifications: approved as Junior. Finish your workspace setup to go live.</p></section>
%s
</div>''' % (chip_ic('cal', 'ok'), ck(12), chip_ic('earn'), ghost('Set up', '#', 'xs'), OFF, chip_ic('send'), OFF, OFF,
            btn('Turn on assignment offers', '#', 'sm2'), chip_ic('send'), chip_ic('check'), chip_ic('assigned'), chip_ic('target', 'ok'), chip_ic('quiz', 'gy'), ic('badge', 15),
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
            ini, t, role, stages(st), due, tone, status, ('<a class="ds-btn xs" href="#"><span>%s</span></a>' % act) if prim else ghost(act, '#', 'xs'))
    return '<ul class="vd-cases">%s</ul>' % h

def kpi(lbl, val, sub, icon, extra='', tone='cb'):
    return '<div class="vd-kpi">%s<span class="vd-kl">%s</span><b class="vd-kv">%s</b><small>%s</small>%s</div>' % (chip_ic(icon, tone), lbl, val, sub, extra)
NAIRA = '₦184,500'
D06 = head('Friday, 20 November', 'Good morning, Ada.', '2 things need you today.', STRIP_ACTIVE) + '''
<section class="ds-card vd-focus vd-first ob-in2">
<div class="vd-first-l"><span class="vd-flag"><i class="vd-pul am"></i>Needs you first</span>
<h2>The creator responded to Finding F-012</h2>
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
<section class="ds-card vd-card vd-offers2"><div class="vd-ch"><h3>2 new assignment offers</h3><span class="ds-tag amber">%sExpire in 2 days</span></div>
<p class="vd-p">Matched to your scope.</p>
<div class="vd-ostack" aria-hidden="true"><span class="vd-oc o2"><b>Statistics in Practice</b><small>Subject Matter · 6 hrs</small></span><span class="vd-oc o1"><b>Power BI Dashboards</b><small>Subject Matter · 8 hrs</small></span></div>
%s</section>
</div>
%s''' % (btn('Review response', '#', 'sm2'), ghost('Open case', '#', 'sm'), av(F1, 'AM', 30), ic('clock', 14),
            kpi('Active assignments', '3', 'of 3 preferred', 'assigned', '<span class="vd-cap"><i></i><i></i><i></i></span>'),
            kpi('Need your action', '2', 'Response · corrections', 'warn', '', 'am'),
            kpi('Due this week', '2', 'Next: Thu 17:00 WAT', 'clock'),
            kpi('Available earnings', NAIRA, '<a class="ds-link sm" href="#">Earnings &amp; Payout</a>', 'earn', '', 'ok'),
            cases(CASES), av(F1, 'AM', 26), av(M1, 'JA', 26), av(ME, 'AO', 26), ic('clock', 12), ghost('View requests', '#', 'sm'),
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
            ''.join('<li class="vd-case"><span class="vd-cv gr">%s</span><div class="vd-case-b"><b>%s</b><small>%s · Earnings: %s</small></div>%s</li>' % (a, b, c, d, ghost('View record', '#', 'xs')) for a, b, c, d in DONE),
            chip_ic('target'), chip_ic('analytics'), ic('chev', 16), chip_ic('path'), ic('chev', 16),
            nova_band('can explain your released feedback in plain words and suggest what to practise next.', ghost('Ask Nova', '#', 'sm')))

# ================================================================ D-08b · returning
AWAY = [('warn', 'am', 'Subject Matter renewal due 30 Dec', 'Keep your approval · about 40 minutes', 'Action needed', 'amber', 'Review'),
        ('play', 'cb', 'Orientation updated to v1.1', 'About 10 minutes to catch up', 'Recommended', 'blue', 'Open'),
        ('earn', 'ok', 'Payout sent · ' + NAIRA, 'Paid 15 Nov to your account ending 4821', 'Paid', 'green', 'View'),
        ('chat', 'cb', '6 new messages in Discussions', 'From case teams you’re part of', 'Unread', '', 'Open')]
DAYS = ''.join('<i class="%s"></i>' % ('aw' if 4 <= d <= 18 else ('td' if d == 20 else '')) for d in range(1, 31))
D08 = head('Friday, 20 November', 'Welcome back, Ada.', 'Your time away ended on 18 Nov and offers have resumed. Here’s what changed while you were away.', STRIP_ACTIVE) + '''
<section class="ds-card vd-focus vd-back ob-in2">
<div class="vd-back-b"><span class="vd-k">You were away 4–18 Nov</span><h2>New offers can arrive from today</h2><p>Check your hours if anything’s changed.</p><div class="vd-fa">%s%s</div></div>
<div class="vd-away" aria-hidden="true"><div class="vd-away-m"><span>November</span><span class="vd-away-l"><i class="aw"></i>Away<i class="td"></i>Today</span></div><div class="vd-days">%s</div><div class="vd-away-x"><span>1</span><span>4</span><span>18</span><span>20</span><span>30</span></div></div>
</section>
<section class="ds-card vd-card ob-in3"><div class="vd-ch"><h3>While you were away</h3><span class="vd-k">4 updates</span></div>
<ul class="vd-digest">%s</ul></section>
<section class="ds-card vd-card ob-in4"><div class="vd-ch"><h3>Still in progress</h3><a class="ds-link sm" href="#">My Validations</a></div>%s</section>
%s''' % (ghost('Review availability', '#', 'sm'), btn('See new offers', '#', 'sm2'), DAYS,
            ''.join('<li class="vd-dg">%s<div class="vd-case-b"><b>%s</b><small>%s</small></div><span class="ds-tag %s">%s</span>%s</li>' % (chip_ic(i, t), a, b, tn, st, ghost(act, '#', 'xs')) for i, t, a, b, st, tn, act in AWAY),
            cases([CASES[1]]),
            nova_band('can catch you up on what changed in Orientation v1.1 in two minutes.', ghost('Catch me up', '#', 'sm')))

# ================================================================ S0 · layout anatomy
LAYOUT = head('Layout', 'Page title', 'One-line description of the page.', '<span class="ds-tag line">Slim strip: status, filters or one action</span>') + '''
<section class="vd-anat ob-in2"><b>Page content</b><span>Max width 1180 px · 32 px top, 40 px sides · white r20 cards on #F7F9FD · one full-width focus card first</span></section>
<div class="vd-two"><section class="vd-anat sm"><b>Card</b><span>Equal halves, never small side cards</span></section><section class="vd-anat sm"><b>Card</b><span>Equal halves</span></section></div>
<div class="vd-legend"><span><b>Sidebar</b> Work · Coordination · Insight · Economy · Validator · Account</span><span><b>Header</b> Search · Nova + Creio · Help · Notifications · Account</span><span><b>Footer</b> Help &amp; Support · Privacy · Terms</span></div>'''

# ================================================================ overlays
NOTI = [('chat', 'cb', 'Creator responded to Finding F-012', 'Data Analysis with SQL · 34m ago', True),
        ('send', 'cb', 'New assignment offer', 'Excel for Analysts · 2h ago', False),
        ('cal', 'ok', 'Meeting confirmed', 'Rubric clarification · Thu 15:00 · 1d ago', False),
        ('earn', 'ok', 'Payout sent', NAIRA + ' · 18 Nov', False),
        ('play', 'gy', 'Orientation updated to v1.1', 'About 10 minutes to catch up · 16 Nov', False)]
BELL = '''<div class="v-pop v-bellp" role="dialog" aria-label="Notifications"><div class="v-ph"><b>Notifications</b><span class="ds-tag blue">1 new</span><button type="button" class="ds-link sm">Mark all as read</button></div>
<ul class="v-nl">%s</ul><a class="v-pf" href="#">See all notifications</a></div>''' % ''.join(
    '<li class="%s"><a href="#">%s<span><b>%s</b><small>%s</small></span>%s</a></li>' % ('new' if n else '', chip_ic(i, t), a, b, '<i class="v-dot"></i>' if n else '') for i, t, a, b, n in NOTI)
ME_P = '''<div class="v-pop v-mep" role="dialog" aria-label="Account"><div class="v-meh">%s<div><b>Ada Ononuju</b><small>a•••@ononuju.com</small><span class="ds-tag green"><i class="lv-d"></i>Active validator</span></div></div>
<nav class="v-ml"><a href="#">%s<span>Validator Profile</span></a><a href="#">%s<span>Settings</span></a><a href="#">%s<span>Help &amp; Support</span></a></nav>
<div class="v-sw"><span class="vd-k">Switch studio</span><div class="v-seg"><a href="#">Learner</a><a href="#">Creator</a><a class="on" href="#" aria-current="page">Validator</a></div></div>
<a class="v-out" href="#">%s<span>Sign out</span></a></div>''' % (av(ME, 'AO', 48), ic('profile', 18), ic('settings', 18), ic('help', 18), ic('arrowr', 18))
COP = '''<div class="v-pop v-copp" role="dialog" aria-label="Nova quick view"><div class="v-coph">%s<div><b>Nova</b><small>Your Copilot · Collaborative</small></div></div>
<div class="v-copb"><span class="vd-k">Creio available</span><span class="v-copv">%s<b>%s</b></span><div class="vd-bar gold"><i style="width: 62%%"></i></div><small>About 60 replies from Nova</small></div>
<div class="v-copa">%s%s</div><a class="v-pf" href="#">Open Your Assistant</a></div>''' % (nova_av('lg'), COIN('vcp', 30), CREIO, btn('Ask Nova', '#', 'sm2', 'onClick="{{tAsk}}"', 'button'), ghost('Get more Creio', '#', 'sm'))
ASK = '''<div class="v-scrim" onClick="{{close}}"></div><aside class="v-ask" aria-label="Ask Nova">
<div class="v-askh">%s<div><b>Nova</b><small>Your Copilot</small></div><span class="v-cre2">%s%s</span><button type="button" class="ds-icon-btn" onClick="{{close}}" aria-label="Close">%s</button></div>
<span class="v-ctx">%sContext: Dashboard</span>
<div class="v-askb"><div class="v-bub">%s<p>Hi Ada. I can explain requirements, find guides and help you organise your notes. <b>I never make validation decisions.</b></p></div>
<div class="v-sugs"><button type="button" class="v-sug">%s<span>What do I need to finish to start reviewing?</span></button><button type="button" class="v-sug">%s<span>Explain the Subject Matter role</span></button><button type="button" class="v-sug">%s<span>Show my deadlines this week</span></button></div></div>
<div class="v-askf"><label class="v-in"><span class="sr-only">Message Nova</span><input placeholder="Message Nova"></label><button type="button" class="v-send" aria-label="Send">%s</button></div>
<small class="v-askn">Cost shown before anything is charged.</small></aside>''' % (
    nova_av(), COIN('vak', 18), CREIO, ic('x', 18), ic('target', 14), nova_av('sm'), SPARK, SPARK, SPARK, ARROW)

STATES = [('layout', LAYOUT, 'cb'), ('new', D01, 'cb'), ('approved', D05, 'ok'), ('active', D06, 'cb'), ('nowork', D07, 'gy'), ('returning', D08, 'cb')]
BADGES = {'Assignment Requests': '2', 'My Validations': '3', 'Discussions': '4'}

def body():
    blocks = ''.join('<sc-if value="{{s_%s}}" hint-placeholder-val="{{ %s }}">%s</sc-if>\n' % (k, 'true' if k == 'active' else 'false', h) for k, h, _ in STATES)
    ovs = ''.join('<sc-if value="{{o_%s}}" hint-placeholder-val="{{ false }}"><div class="v-ov v-ov-%s">%s</div></sc-if>' % (k, k, h) for k, h in [('bell', BELL), ('me', ME_P), ('cop', COP), ('ask', ASK)])
    return '''<div class="ds-root v-root">
%s
<div style="min-width: 0; display: flex; flex-direction: column; position: relative">
%s
%s
<main class="ds-main v-main tn-{{tone}}">
%s
%s
</main>
</div>
</div>''' % (v_side('Dashboard', BADGES), v_top(), ovs, blocks, FOOT)

TONES = {k: t for k, _, t in STATES}
JS = T.js() + '''var ST = %s, TONES = %s;
class Component extends DCLogic {
  renderVals() {
    var self = this, s = this.props.state || 'active', v = togVals(this);
    var ov = this.state.ov !== undefined ? this.state.ov : (this.props.ov || '');
    ST.forEach(function (k) { v['s_'.concat(k)] = k === s; });
    ['bell', 'me', 'cop', 'ask'].forEach(function (k) { v['o_'.concat(k)] = ov === k; });
    v.tone = TONES[s] || 'cb';
    v.bellOn = ov === 'bell' ? 'on' : ''; v.meOn = ov === 'me' ? 'on' : ''; v.copOn = ov === 'cop' || ov === 'ask' ? 'on' : '';
    var flip = function (k) { return function () { self.setState({ ov: ov === k ? '' : k }); }; };
    v.tBell = flip('bell'); v.tMe = flip('me'); v.tCop = flip('cop'); v.tAsk = flip('ask');
    v.close = function () { self.setState({ ov: '' }); };
    v.navCls = this.state.nav ? 'ds-open' : '';
    v.toggleNav = function () { self.setState({ nav: !self.state.nav }); };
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
          ('D-08b-Returning', 'Dashboard · back after time away', {'state': 'returning'})]
H = json.load(open(os.path.join(HERE, 'vb1_h.json'))) if os.path.exists(os.path.join(HERE, 'vb1_h.json')) else {}
for code, title, props in BOARDS:
    hd = H.get(code + '.dc.html', 1400); hm = H.get(code + '-Mobile.dc.html', 2600)
    write(code + '.dc.html', wrapper(title + ' · Desktop', 'Validator', props, 1440, hd))
    write(code + '-Mobile.dc.html', wrapper(title + ' · Mobile', 'Validator', props, 390, hm))
json.dump([[c, t, p] for c, t, p in BOARDS], open(os.path.join(HERE, 'vb1_boards.json'), 'w'))
print('ok', len(BOARDS) * 2 + 1, 'files')
