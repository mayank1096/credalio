"""Link 5 · Batch 9: work management — My Validations (MV), Discussions (DSC), Calendar (CAL). Link 5B canvas.

MyValidations.dc.html  prop m: active | submitted | completed | empty | paused | done (MV-002) | sub (MV-002b)
Discussions.dc.html    prop d (+ dp = mobile pane l|t): inbox | team | cov | new | sent | empty | closed | search
Calendar.dc.html       prop c: week | month | avail | saved | connect | google | syncerr | empty
Meeting.dc.html        prop g (focus mode): schedule | sent | cov | nozoom | detail | pending | declined | resched | cancel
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

BASE = (vb4.BASE + open(os.path.join(HERE, 'vb5.css')).read() + open(os.path.join(HERE, 'vb6.css')).read() + open(os.path.join(HERE, 'vb7.css')).read()
        + open(os.path.join(HERE, 'vb8a.css')).read() + open(os.path.join(HERE, 'vb9.css')).read()
        ).replace('.vf-root:has(.vo-wrap) .vf-main,.vf-root:has(.vo-qwrap) .vf-main{max-width:1240px}', '').replace('.ds-opt.on:not(.ok) .vo-cbx', '.ds-opt.on .vo-cbx').replace('.vl-opts .ds-opt > span:not(.vl-ya)', '.vl-opts .ds-opt > span')
TICK, tagv = vb4.TICK, vb4.tagv
COURSE = 'Financial Management for Small Business Owners'
BADGES = {'Assignment Requests': '2', 'My Validations': '3', 'Discussions': '2'}
def emb(tone, icon, conf=False):
    return '<div class="ko-emb ko-v%s" aria-hidden="true">%s<span class="ko-halo"></span><span class="ko-disc">%s</span></div>' % ((' ' + tone) if tone else '', kit.conf() if conf else '', icon)
def out(e, pill, h1, sub, card, cta, links):
    return '<div class="id-out ra-out ob-in">%s%s<h1 class="vd-h1">%s</h1><p class="vd-sub">%s</p><div class="id-oc">%s</div><div class="id-cta">%s</div><p class="id-links">%s</p></div>' % (e, pill, h1, sub, card, cta, links)
def kv(rows): return '<dl class="ra-kv">%s</dl>' % ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % r for r in rows)
def noask(title, *a):
    h = focus(title, *a)
    return h.replace('<sc-if value="{{o_ask}}" hint-placeholder-val="{{ false }}"><div class="v-ov v-ov-ask">%s</div></sc-if>' % v5kit.ASK.replace('{{ctx}}', title), '')
def sjs(prop, keys, default, tones, extra=''):
    return SHELL_JS + '''var KS = %s;
class Component extends DCLogic {
  renderVals() {
    var s = this.props.%s || '%s', v = {};
    KS.forEach(function (k) { v['s_'.concat(k)] = k === s; });
    v.tone = %s[s] || 'cb'; v.rootCls = '';%s
    shellVals(this, v);
    return v;
  }
}''' % (json.dumps(keys), prop, default, json.dumps(tones), extra)
def states(S, default):
    return ''.join('<sc-if value="{{s_%s}}" hint-placeholder-val="{{ %s }}">%s</sc-if>' % (k, 'true' if k == default else 'false', h) for k, h in S)
def empty(icon, title, text, cta):
    return '<section class="ds-card ws-empty ob-in2"><span class="ws-ei">%s</span><b>%s</b><p>%s</p>%s</section>' % (ic(icon, 26), title, text, cta)
def dlg(icon, tone, title, text, acts, extra='', back='#'):
    return '<a class="ra-scrim" href="%s" aria-label="Close"></a><div class="ra-dlg" role="dialog" aria-modal="true" aria-label="%s"><span class="ra-di %s">%s</span><h2>%s</h2><p>%s</p>%s<div class="ra-da">%s</div></div>' % (back, title, tone, icon, title, text, extra, acts)
TOAST = '<div class="vx-toast ws-toast">%s<span>%s</span></div>'

# ================================================================ My Validations
def mtabs(on, counts=('3', '1', '6')):
    return '<nav class="as-tb mv-tb ob-in2" role="tablist">%s</nav>' % ''.join('<a class="%s" href="%s" role="tab">%s<em>%s</em></a>' % ('on' if k == on else '', h, t, n) for (k, t, h), n in zip(
        [('active', 'Active', 'MV-001-Active.dc.html'), ('submitted', 'Submitted', 'MV-001b-Submitted.dc.html'), ('completed', 'Completed', 'MV-001c-Completed.dc.html')], counts))
FILTERS = '<div class="mv-fl ob-in2"><label class="vc-s mv-s">%s<input placeholder="Search by course, case ID or creator" aria-label="Search cases"></label><span class="ra-sel em mv-sel">All roles%s</span><span class="ra-sel em mv-sel">All services%s</span><span class="ra-sel em mv-sel">Due date · soonest%s</span></div>' % (ic('search', 16), ic('chev', 14), ic('chev', 14), ic('chev', 14))
def kpi(due='1'): return '<div class="ra-st mv-k ob-in2"><div><small>Active cases</small><b>3</b></div><div class="%s"><small>Due within 3 days</small><b>%s</b></div><div><small>Awaiting decision</small><b>1</b></div><div><small>Completed this year</small><b>6</b></div></div>' % ('u' if due != '0' else '', due)
KPI = kpi()
def mvhead():
    return head('Work', 'My Validations', 'Every case you’re assigned to: in progress, submitted and completed.', '<a class="ds-chip mv-ar" href="ASG-001b-Invitations.dc.html">Assignment requests<em>2</em></a>')
def case(cid, svc, title, role, stage, pct, due, lead=False, href='WS-01-Video.dc.html', st='', tag=''):
    bar = '<div class="mv-pb"><i style="width: %d%%"></i></div><small>%d%% reviewed</small>' % (pct, pct) if pct is not None else ''
    return '''<a class="mv-c %s" href="%s"><div class="mv-ci">%s<div><span class="vd-k">%s · %s</span><b>%s</b>%s</div></div>
<div class="mv-st"><span>%s</span>%s</div><div class="mv-pr">%s</div><span class="mv-due">%s</span>%s</a>''' % (
        st, href, chip_ic({'SMV': 'target', 'EV': 'path', 'AV': 'quiz'}[role]), cid, svc, title, ('<span class="ds-tag blue mv-lead">%sCase Lead</span>' % ic('badge', 11)) if lead else '',
        stage, tag, bar, due, ic('chev', 16))
ACTIVE_ROWS = [case('VAL-2026-0084', 'Standard validation', COURSE, 'SMV', 'Reviewing · Chapter 1 of 8', 18, '<b class="am">Due 28 Nov</b>'),
               case('VAL-2026-0161', 'Course update', COURSE + ' · v1.1', 'SMV', 'Reviewing changed content', 40, 'Due 3 Dec', True, 'WS-24-Update.dc.html'),
               case('VAL-2026-0152', 'Standard validation', 'Payroll Essentials for SMEs', 'SMV', 'Waiting for the team', None, 'Due 9 Dec', href='ASG-004-Accepted.dc.html')]
def mv_active():
    return mvhead() + KPI + '''<section class="ds-card mv-due ob-in2">%s<div><b>VAL-2026-0084 is due in 3 days</b><small>7 chapters left to review.</small></div>%s</section>%s%s
<div class="mv-list ob-in3">%s</div>''' % (chip_ic('clock', 'am'), btn('Open workspace', 'WS-01-Video.dc.html', 'sm2'), mtabs('active'), FILTERS, ''.join(ACTIVE_ROWS))
def mv_submitted():
    return mvhead() + KPI + mtabs('submitted') + '''<div class="mv-list ob-in3">%s</div><p class="as-fn">%sSubmitted reports are locked. If the Case Lead asks for an amendment, the case returns to Active.</p>''' % (
        case('VAL-2026-0139', 'Standard validation', 'Cash Flow Forecasting Made Simple', 'SMV', 'Submitted 19 Nov · awaiting team and decision', None, 'Decision by 2 Dec', href='MV-002b-Submitted.dc.html'), ic('lock', 13))
DONE = [('VAL-2026-0148', 'Budgeting Fundamentals', 'Approved · closed 18 Nov', 'green', 'Audited · 92.25', ''), ('VAL-2026-0071', 'Retail Inventory Basics', 'Approved · 16 Nov', 'green', 'Not audited', 'Complex case'),
        ('VAL-2026-0132', 'Financial Planning Essentials', 'Approved with corrections · 12 Nov', 'green', 'Audited', ''), ('VAL-2026-0107', 'Retail Pricing Basics', 'Approved · 8 Nov', 'green', 'Not audited', ''),
        ('VAL-2026-0119', 'Introduction to Business Finance', 'Not approved · 5 Nov', 'line', 'Audit under review', ''), ('VAL-2026-0063', 'Spreadsheet Skills for Retail Teams', 'Approved · 2 Nov', 'green', 'Not audited', '')]
def mv_completed():
    rows = ''.join('<tr><th scope="row"><b>%s</b><span class="vd-k">%s · Standard validation</span>%s</th><td>%s</td><td>%s</td><td><a class="as-go" href="%s" aria-label="Open %s">%s</a></td></tr>' % (
        t, c, ('<span class="ds-tag line">%s</span>' % x) if x else '', '<span class="ds-tag %s">%s</span>' % (tone, o), '<span class="mv-q%s">%s</span>' % (' ok' if q.startswith('Audited') else '', q),
        'MV-002-Completed.dc.html' if i == 0 else '#', c, ic('chev', 16)) for i, (c, t, o, tone, q, x) in enumerate(DONE))
    return mvhead() + KPI + mtabs('completed') + '''<div class="mv-fl ob-in2"><span class="ra-sel em mv-sel">Last 90 days%s</span><span class="ra-sel em mv-sel">All roles%s</span></div>
<section class="ds-card ob-in3 as-lt mv-ct"><table class="ra-tb"><thead><tr><th>Case</th><th>Outcome</th><th>Quality</th><th><span class="ra-sr">Open</span></th></tr></thead><tbody>%s</tbody></table></section>
<p class="as-fn">%sA case counts toward your career rank once it’s closed, whatever the course outcome. <a class="ds-link sm" href="#">See qualifying cases</a></p>''' % (ic('chev', 14), ic('chev', 14), rows, ic('help', 14))
def mv_empty():
    return mvhead() + mtabs('active', ('0', '0', '0')) + empty('layers', 'No active validations', 'When you accept an assignment, it appears here. New invitations arrive in Assignment Requests.', btn('View assignment requests', 'ASG-001b-Invitations.dc.html', 'sm2'))
def mv_paused():
    return mvhead() + kpi('0') + mtabs('active') + '''<div class="ws-ban gy pf-ban ob-in2"><span class="ra-bi">%s</span><span><b>VAL-2026-0084 is paused</b> while the creator answers a compliance question. The deadline clock is stopped and your progress is saved.</span></div><div class="mv-list ob-in3">%s%s%s</div>''' % (ic('clock', 16),
        '%s' % (
            case('VAL-2026-0084', 'Standard validation', COURSE, 'SMV', 'Paused by Credalio Operations', 18, 'Clock stopped', href='WS-26-Paused.dc.html', st='pz', tag='<span class="ds-tag line">Paused</span>')),
        ACTIVE_ROWS[1],
        case('VAL-2026-0158', 'Standard validation', 'Small Business Tax Basics', 'SMV', 'Withdrawn by the creator · 20 Nov', None, 'To Completed in 7 days', href='#', st='wd', tag='<span class="ds-tag line">Withdrawn</span>'))
FND = [('F-01', 'Loan principal treated as an expense (Lesson 4)', 'Resolved', 'green'), ('F-02', 'Quiz 4 item 3 answer key is wrong', 'Resolved', 'green'), ('F-03', 'Savings example rounding', 'Accepted as-is', 'line'), ('F-04', 'Missing source for an inflation figure', 'Resolved', 'green')]
def mv_done():
    return '''<a class="mv-back ob-in" href="MV-001c-Completed.dc.html">%s<span>Completed</span></a>''' % ic('back', 14) + head('VAL-2026-0148 · Standard validation · closed 18 Nov 2026', 'Budgeting Fundamentals', 'Credalio Verified. Your submitted report is read-only.', '<span class="ds-tag green lg">%sApproved</span>' % ck(12)) + '''
<div class="mv-dg ob-in2"><section class="ds-card vd-card"><div class="vd-ch"><h3>Case outcome</h3></div>%s</section>
<section class="ds-card vd-card mv-qa"><div class="vd-ch"><h3>Quality audit</h3>%s</div>%s<a class="ds-link sm" href="#">View audit</a></section></div>
<section class="ds-card vd-card ob-in3"><div class="vd-ch"><h3>Your findings · 7</h3><a class="ds-link sm" href="#">Show all 7</a></div><ul class="mv-fd">%s</ul></section>
<div class="ws-acts ob-in4">%s%s</div>''' % (
        kv([('Final decision', 'Approved · Credalio Verified'), ('Decided by', 'Case Lead (Educational) for the team'), ('Your report', 'Submitted 14 Nov · 7 findings'), ('Creator corrections', '6 of 7 addressed in v1.1')]),
        tagv('Verified', 'green'), '<div class="mv-sc">%s<div><b>Counts toward your rank</b><small>Case audit score</small></div></div>' % ring(92, '92.25', 'audit score', 'mva', 104, True),
        ''.join('<li><span class="vd-k">%s</span><b>%s</b><span class="ds-tag %s">%s</span></li>' % (i, t, tone, s) for i, t, s, tone in FND),
        ghost('Case discussions', 'DSC-004-Closed.dc.html', 'sm'), btn('View my report', '#'))
TLN = [('Your Subject Matter report', '19 Nov', 'd'), ('Educational report', '20 Nov', 'd'), ('Assessment report', 'In progress', 'n'), ('Case Lead consolidates and decides', 'Next', '')]
def mv_sub():
    return back_('MV-001b-Submitted.dc.html', 'Submitted') + head('VAL-2026-0139 · Standard validation', 'Cash Flow Forecasting Made Simple', 'Your report is submitted and locked. The team is finishing up.', '<span class="ds-tag line lg"><i class="vd-pul gy"></i>Awaiting decision</span>') + \
        '<section class="ds-card vd-card ob-in2"><div class="vd-ch"><h3>Where the case is</h3><span class="vd-k">Decision by 2 Dec %s</span></div><ol class="as-tl mv-tl">%s</ol></section><div class="ws-acts ob-in3">%s%s</div>' % (
            tip('The Case Lead can ask you for an amendment. You’ll be notified, and the case moves back to Active.'),
            ''.join('<li class="%s"><i>%s</i><span>%s</span><small>%s</small></li>' % (s_, ck(10) if s_ == 'd' else '', t, d) for t, d, s_ in TLN),
            ghost('Team discussion', 'DSC-001c-Team.dc.html', 'sm'), btn('View my report', '#'))
def back_(h, t): return '<a class="mv-back ob-in" href="%s">%s<span>%s</span></a>' % (h, ic('back', 14), t)
MS = [('active', mv_active()), ('submitted', mv_submitted()), ('completed', mv_completed()), ('empty', mv_empty()), ('paused', mv_paused()), ('done', mv_done()), ('sub', mv_sub())]
write('MyValidations.dc.html', doc('Validator · My Validations · shared source', BASE.replace('.v-main:has(.ra-scrim){isolation:auto}', '').replace('.vf-main:has(.ra-scrim){isolation:auto}', ''), shell('My Validations', BADGES, states(MS, 'active'), 'My Validations'),
      sjs('m', [k for k, _ in MS], 'active', {'active': 'am', 'done': 'ok', 'sub': 'gy', 'empty': 'gy', 'paused': 'gy'}), (1440, 1000)))

# ================================================================ Discussions
TH = [('cr', 'Creator', 'VAL-2026-0084', '21 Nov', 'Ask creator · Lesson 1.2 rent', 'Musa Okoro: Thanks, I’ll correct the reading on fixed and variable costs by Friday.', True, 'DSC-001b-Creator.dc.html'),
      ('tm', 'Team', 'VAL-2026-0084', '09:40', 'Team chat · Quiz 1 question 4', 'You: B is correct: only the interest is an expense. The key says C…', True, 'DSC-001c-Team.dc.html'),
      ('cv', 'Co-validator', 'VAL-2026-0161', 'Yesterday', 'Ask co-validator · Lesson 3 mapping', 'Grace Bello: Does the new Lesson 3 example change the outcome mapping?', False, 'DSC-001d-CoValidator.dc.html'),
      ('qa', 'Quality', 'FB-0148', 'Yesterday', 'Clarification · Quality Review Team', 'Quality Review Team: Where there’s only an answer key, cite the item and the key value…', False, '#'),
      ('tm', 'Team', 'VAL-2026-0148', '18 Nov', 'Team chat · closed case', 'Grace Bello: Thanks all, case approved and closed.', False, 'DSC-004-Closed.dc.html')]
def tlist(on, items=TH, q=''):
    return '''<aside class="dc-l"><div class="dc-lh"><label class="vc-s dc-s">%s<input placeholder="Search messages" aria-label="Search messages" value="%s"></label><div class="ws-chips dc-ch">%s</div></div><ul class="dc-tl">%s</ul></aside>''' % (
        ic('search', 16), q, ''.join('<a class="ds-chip%s" href="#">%s</a>' % (' on' if i == 0 else '', t) for i, t in enumerate(['All', 'Unread · 2', 'Creator', 'Team'])),
        ''.join('<li><a class="dc-it%s%s" href="%s"><span class="dc-k">%s · %s</span><small>%s</small><b>%s</b><p>%s</p>%s</a></li>' % (
            ' on' if i == on else '', ' un' if (un and i != on) else '', h, lab, c, t, ti, pv, '<i class="dc-u" aria-label="Unread"></i>' if (un and i != on) else '') for i, (k, lab, c, t, ti, pv, un, h) in enumerate(items)))
def msg(name, avs, role, time, text, me=False):
    a = ('<img class="ws-av" src="%s" alt="">' % avs) if avs.startswith('/') else '<span class="ws-av cr">%s</span>' % avs
    return '<div class="ws-m%s">%s<div><small><b>%s</b> · %s · %s</small><p>%s</p></div></div>' % (' me' if me else '', a, name, role, time, text)
def thread(title, sub, note, ref, msgs, ph, closed=False, ws='WS-10-Creator.dc.html'):
    comp = '<div class="dc-cl">%sThis case is closed. The conversation is read-only and kept for the record.</div>' % ic('lock', 14) if closed else \
        '<div class="ws-comp dc-co"><label class="ws-in"><input placeholder="%s" aria-label="Message"><button type="button" aria-label="Send">%s</button></label></div>' % (ph, ic('send', 15))
    return '''<section class="dc-t"><div class="dc-th"><a class="dc-bk" href="DSC-001-Inbox.dc.html" aria-label="Back to inbox">%s</a><div><b>%s</b><small>%s</small></div>%s</div>%s
<div class="dc-ms"><span class="ds-tag line dc-ref">%s</span>%s</div>%s</section>''' % (ic('back', 16), title, sub, ghost('Open in workspace', ws, 'xs') if not closed else '', note, ref, msgs, comp)
NOTE_CR = '<p class="ws-dn cr dc-n">%s<span><b>Visible to the creator.</b> Credalio may review it for quality.</span></p>' % EYE if False else ''
def n_cr(): return '<p class="ws-dn cr dc-n">%s<span><b>Visible to the creator.</b> Credalio may review it for quality.</span></p>' % ic('chat', 14)
def n_tm(): return '<p class="ws-dn gy dc-n">%s<span><b>Internal team discussion.</b> Never visible to the creator.</span></p>' % ic('lock', 14)
T_CR = thread('Ask creator · Lesson 1.2 rent', 'VAL-2026-0084 · ' + COURSE + ' · you and the creator', n_cr(), 'Re: Chapter 1 → Lesson 1.2 → page 1',
              msg('Ada Ononuju', ME, 'SMV', '20 Nov · 16:10', 'Lesson 1.2 lists rent as a variable cost. Rent is fixed for most small businesses. Could you confirm whether this is intended, for example turnover-based rent, or correct it?', True) +
              msg('Musa Okoro', 'MO', 'Course creator', '21 Nov · 10:42', 'Good catch, that’s a mistake. I’ll correct the reading on fixed and variable costs by Friday and upload it as a correction.'), 'Reply to the creator')
T_TM = thread('Team chat · Quiz 1 question 4', 'VAL-2026-0084 · Grace Bello (Case Lead), you, Femi Adeyemi', n_tm(), 'Re: Chapter 1 → Quiz 1 → question 4',
              msg('Femi Adeyemi', M1, 'AV', '09:15', '@Ada can you confirm the technically correct answer to question 4 before I finalise my review?') +
              msg('Grace Bello', F1, 'EV · Case Lead', '09:22', 'Agreed, let’s settle question 4 today so we keep the 28 Nov deadline.') +
              msg('Ada Ononuju', ME, 'SMV', '09:40', 'B is correct: only the interest is an expense. The key says C. I’ll add it as a finding with the transcript reference.', True), 'Message the team, use @ to mention', ws='WS-09-Team.dc.html')
T_CV = thread('Ask co-validator · Lesson 3 mapping', 'VAL-2026-0161 · course update v1.1 · you and Grace Bello', '<p class="ws-dn gy dc-n">%s<span><b>Between assigned validators only.</b></span></p>' % ic('lock', 14), 'Re: Lesson 3 (changed) → worked example',
              msg('Grace Bello', F1, 'EV', 'Yesterday · 15:02', 'Does the new Lesson 3 example change the outcome mapping? It now uses a service business instead of retail.') +
              msg('Ada Ononuju', ME, 'SMV', 'Yesterday · 15:30', 'Technically it still supports outcome 2 (cash inflows and outflows). The numbers check out.', True), 'Reply to Grace', ws='WS-24-Update.dc.html')
T_CL = thread('Team chat · closed case', 'VAL-2026-0148 · Budgeting Fundamentals · closed 18 Nov', n_tm(), 'Case closed 18 Nov',
              msg('Ada Ononuju', ME, 'SMV', '17 Nov · 14:05', 'All my findings are resolved in v1.1 except F-03, which I’m happy to accept as-is.', True) +
              msg('Grace Bello', F1, 'EV · Case Lead', '18 Nov · 11:20', 'Thanks all, case approved and closed.'), '', True)
T_SENT = thread('Team chat · Lesson 1.3 tax thresholds', 'VAL-2026-0084 · Grace Bello (Case Lead), you, Femi Adeyemi', n_tm(), 'Re: Chapter 1 → Lesson 1.3',
              msg('Ada Ononuju', ME, 'SMV', 'Now', 'Lesson 1.3 uses 2024 tax thresholds. Should we flag this as a finding or ask the creator first?<span class="dc-dl">%sDelivered to 2 team members</span>' % ck(10), True), 'Message the team', ws='WS-09-Team.dc.html')
def dpage(left, right, top=''):
    return head('Coordination', 'Discussions', 'Conversations from all your cases in one place. Each thread stays tied to its case.', btn('New message', 'DSC-002-New.dc.html', 'sm2')) + top + '<div class="dc-g ob-in2">%s%s</div>' % (left, right)
NEWD = '''<a class="ra-scrim" href="DSC-001-Inbox.dc.html" aria-label="Close"></a><div class="ws-dlg dc-new" role="dialog" aria-modal="true" aria-label="New message"><div class="ws-dh"><h2>New message</h2><a class="ds-x sm" href="DSC-001-Inbox.dc.html" aria-label="Close">%s</a></div>
<label class="ws-fl2"><span>Case</span><span class="ra-sel nt">VAL-2026-0084 · %s%s</span></label><span class="ws-fl">Send to</span><div class="vl-opts" role="radiogroup">%s</div>
<label class="ws-fl2"><span>Link to <small>Optional</small></span><span class="ra-sel nt">Chapter 1 → Lesson 1.3%s</span></label>
<label class="ws-fl2"><span>Message</span><textarea class="ds-in ws-fd" rows="3">Lesson 1.3 uses 2024 tax thresholds. Should we flag this as a finding or ask the creator first?</textarea></label>
<div class="ws-da">%s%s</div></div>''' % (
    ic('x', 16), COURSE, ic('chev', 14), ''.join('<span class="ds-opt%s" role="radio" aria-checked="%s" tabindex="0"><span class="vo-cbx">%s</span><span><b>%s</b> <small>%s</small></span></span>' % (' on' if i == 1 else '', 'true' if i == 1 else 'false', ck(11), a, b) for i, (a, b) in enumerate(
        [('Creator', 'visible to the creator'), ('Whole team', 'internal, not visible to the creator'), ('One co-validator', 'Educational or Assessment')])),
    ic('chev', 14), ghost('Cancel', 'DSC-001-Inbox.dc.html', 'sm'), btn('Send message', 'DSC-002b-Sent.dc.html', 'sm2'))
SEARCH = [('tm', 'Team', 'VAL-2026-0084', '09:15', 'Team chat · Quiz 1 question 4', '…can you confirm the technically correct answer to <mark>question 4</mark>?', False, 'DSC-001c-Team.dc.html'),
          ('tm', 'Team', 'VAL-2026-0084', '19 Nov', 'Team chat · Quiz 1', '<mark>Question 4</mark> tests this same concept. Can the SMV confirm…', False, 'DSC-001c-Team.dc.html')]
DS = [('inbox', dpage(tlist(0), T_CR)), ('team', dpage(tlist(1), T_TM)), ('cov', dpage(tlist(2), T_CV)), ('new', dpage(tlist(0), T_CR) + NEWD),
      ('sent', dpage(tlist(0, [('tm', 'Team', 'VAL-2026-0084', 'Now', 'Team chat · Lesson 1.3 tax thresholds', 'You: Lesson 1.3 uses 2024 tax thresholds…', False, 'DSC-002b-Sent.dc.html')] + TH[:4]), T_SENT) + TOAST % (ck(13), 'Message sent to the VAL-2026-0084 team')),
      ('empty', head('Coordination', 'Discussions', 'Conversations from all your cases in one place.', '') + empty('chat', 'No conversations yet', 'Questions to creators, team chats and co-validator messages from your cases will appear here.', btn('Go to My Validations', 'MV-001-Active.dc.html', 'sm2'))),
      ('closed', dpage(tlist(4), T_CL)), ('search', dpage(tlist(0, SEARCH, 'Question 4').replace('<ul class="dc-tl">', '<p class="dc-sr">2 results · your cases only</p><ul class="dc-tl">'), T_TM))]
DMP = {'inbox': 'l', 'team': 't', 'cov': 't', 'new': 'l', 'sent': 't', 'empty': 'l', 'closed': 't', 'search': 'l'}
write('Discussions.dc.html', doc('Validator · Discussions · shared source', BASE, shell('Discussions', BADGES, '<div class="{{dpCls}}">%s</div>' % states(DS, 'inbox'), 'Discussions'),
      sjs('d', [k for k, _ in DS], 'inbox', {'empty': 'gy'}, " var dp = this.props.dp || %s[s] || 'l'; v.dpCls = {l: 'dp-l', t: 'dp-t'}[dp];" % json.dumps(DMP)), (1440, 1000)))

# ================================================================ Calendar
DAYS = [('Mon', 23), ('Tue', 24), ('Wed', 25), ('Thu', 26), ('Fri', 27), ('Sat', 28), ('Sun', 29)]
EV = [(3, 10, 11, 'vm', 'Team sync', 'Question 4 key · VAL-2026-0084', 'CAL-005-Detail.dc.html'), (4, 10, 11, 'cm', 'Creator call', 'Lesson 1.2 fixes · accepted', 'CAL-005-Detail.dc.html'),
      (3, 11, 12, 'aw', 'Lesson 3 mapping', 'Awaiting Grace’s reply', 'CAL-005b-Pending.dc.html'), (2, 9, 11, 'bz', 'Busy', 'Google Calendar', '#'), (4, 13, 15, 'bz', 'Busy', 'Google Calendar', '#')]
AV = [(0, 13, 17), (1, 9, 12), (2, 13, 17), (3, 9, 11), (4, 9, 12)]
LEG = [('vm', 'Validator meeting'), ('cm', 'Creator meeting'), ('aw', 'Awaiting reply'), ('bz', 'Busy (synced)'), ('av', 'Bookable'), ('dl', 'Case deadline')]
def ctop(view='week', err=False):
    seg = '<div class="ws-seg cal-seg">%s</div>' % ''.join('<a class="%s" href="%s">%s</a>' % ('on' if k == view else '', h, t) for k, t, h in [('week', 'Week', 'CAL-001-Week.dc.html'), ('month', 'Month', 'CAL-001b-Month.dc.html')])
    return head('Coordination', 'Calendar', 'Your case deadlines and meetings, synced with your own calendar.', btn('Schedule meeting', 'CAL-004-Schedule.dc.html', 'sm2')) + \
        ('<div class="ws-ban am cal-err ob-in2"><span class="ra-bi">%s</span><span><b>We couldn’t sync with Google Calendar since 08:40.</b> Meetings may be out of date. Your Credalio meetings are safe.</span>%s</div>' % (ic('warn', 16), ghost('Reconnect', 'CAL-003-Connect.dc.html', 'xs')) if err else '') + \
        '<div class="cal-bar ob-in2">%s<div class="cal-nav"><button type="button" class="ds-x sm" aria-label="Previous">%s</button><b>%s</b><button type="button" class="ds-x sm" aria-label="Next">%s</button>%s</div><div class="cal-ln"><a class="ds-link sm" href="CAL-002-Availability.dc.html">My availability</a><a class="ds-link sm" href="CAL-003-Connect.dc.html">Connected calendars</a></div></div>' % (
            seg, ic('back', 14), '23 – 29 November 2026' if view == 'week' else 'November 2026', ic('arrowr', 14), ghost('Today', '#', 'xs'))
def week(err=False):
    H0, H1 = 8, 18
    cols = ''
    for d, (dn, dd) in enumerate(DAYS):
        blocks = ''.join('<span class="cal-av" style="top: %dpx; height: %dpx"></span>' % ((a - H0) * 52, (b - a) * 52) for dd_, a, b in AV if dd_ == d)
        blocks += ''.join('<a class="cal-ev %s" href="%s" style="top: %dpx; height: %dpx" title="%s · %s"><b>%s</b><small>%02d:00</small></a>' % (k, h, (a - H0) * 52 + 2, (b - a) * 52 - 4, t, s, t, a) for dd_, a, b, k, t, s, h in EV if dd_ == d)
        cols += '<div class="cal-col%s">%s</div>' % (' td' if dd == 25 else '', blocks)
    up = [('Thu 26 Nov · 10:00–11:00', 'Team sync · question 4 key', 'Grace (Lead), Femi · Zoom', 'vm'), ('Thu 26 Nov · 11:00–12:00', 'Lesson 3 mapping with Grace', 'Awaiting reply', 'aw'), ('Fri 27 Nov · 10:00–11:00', 'Creator call · Lesson 1.2 fixes', 'Creator · accepted · Zoom', 'cm')]
    agenda = '<section class="ds-card cal-agd ob-in3"><ul class="cal-up">%s</ul></section>' % ''.join('<li><i class="cal-dot %s"></i><div><small>%s</small><b>%s</b><span>%s</span></div></li>' % (k, a, b, c) for a, b, c, k in [('Sat 28 Nov · all day', 'VAL-2026-0084 due', 'Financial Management for Small Business Owners', 'dl')] + up)
    return ctop('week', err) + agenda + '''<div class="cal-g ob-in3"><section class="ds-card cal-wk"><div class="cal-hd"><span></span>%s</div><div class="cal-ad"><span>All day</span>%s</div>
<div class="cal-body"><div class="cal-hr">%s</div>%s</div><div class="cal-lg">%s</div></section>
</div><div class="vd-two cal-below ob-in4"><section class="ds-card vd-card cal-upc"><div class="vd-ch"><h3>Upcoming</h3></div><ul class="cal-up">%s</ul></section>
<section class="ds-card vd-card"><div class="vd-ch"><h3>Sync</h3></div><ul class="cal-sy"><li>%s<div><b>Google Calendar</b><small>%s</small></div></li><li>%s<div><b>Zoom</b><small>Links created automatically</small></div></li></ul><a class="ds-link sm" href="CAL-003-Connect.dc.html">Manage connections</a></section></div>''' % (
        ''.join('<span class="%s"><small>%s</small><b>%d</b></span>' % ('td' if dd == 25 else '', dn, dd) for dn, dd in DAYS),
        ''.join('<span>%s</span>' % ('<a class="cal-dl" href="WS-01-Video.dc.html" title="VAL-2026-0084 due">%sCase due</a>' % ic('clock', 11) if dd == 28 else '') for dn, dd in DAYS),
        ''.join('<span>%02d:00</span>' % h for h in range(H0, H1)), cols, ''.join('<span><i class="%s"></i>%s</span>' % (k, t) for k, t in LEG),
        ''.join('<li><i class="cal-dot %s"></i><div><small>%s</small><b>%s</b><span>%s</span></div></li>' % (k, a, b, c) for a, b, c, k in up),
        chip_ic('cal', 'am' if err else 'cb'), 'Sync error since 08:40' if err else 'Two-way · synced 2 min ago', chip_ic('play'))
def month():
    cells = ''
    days = list(range(26, 32)) + list(range(1, 31)) + list(range(1, 7))
    ev = {18: [('vm', '11:00 Case closed meeting')], 26: [('vm', '10:00 Team sync'), ('aw', '11:00 Lesson 3 mapping')], 27: [('cm', '10:00 Creator call')], 28: [('dl', 'Due VAL-2026-0084')]}
    for i, d in enumerate(days[:42]):
        cur = 6 <= i < 36
        items = ''.join('<span class="cal-mp %s">%s</span>' % (k, t) for k, t in ev.get(d, [])) if cur else ''
        if not cur and i >= 36 and d == 3: items = '<span class="cal-mp dl">Due VAL-2026-0161</span>'
        cells += '<div class="cal-mc%s%s"><b>%d</b>%s</div>' % ('' if cur else ' o', ' td' if (cur and d == 25) else '', d, items)
    return ctop('month') + '''<section class="ds-card cal-mo ob-in3"><div class="cal-mh">%s</div><div class="cal-mg">%s</div></section>
<p class="as-fn">%sUnavailable 22 Dec – 4 Jan (holiday). <a class="ds-link sm" href="CAL-002-Availability.dc.html">Edit availability</a></p>''' % (''.join('<span>%s</span>' % d for d, _ in DAYS), cells, ic('cal', 14))
HRS = [('Monday', ['13:00 – 17:00']), ('Tuesday', ['09:00 – 12:00', '14:00 – 17:00']), ('Wednesday', ['13:00 – 17:00']), ('Thursday', ['09:00 – 12:00']), ('Friday', ['09:00 – 12:00']), ('Saturday', []), ('Sunday', [])]
def avail(saved=False):
    return head('Calendar', 'My availability', 'Co-validators see these hours as free slots. When you invite a creator, you propose times from them.', '') + '''
<section class="ds-card vd-card ob-in2"><div class="vd-ch"><h3>Bookable hours for meetings</h3><span class="vd-k">Africa/Lagos · WAT</span></div><ul class="cal-wh">%s</ul></section>
<div class="vd-two ob-in3"><section class="ds-card vd-card"><div class="vd-ch"><h3>Meeting rules</h3></div>%s</section>
<section class="ds-card vd-card"><div class="vd-ch"><h3>Blocked dates</h3></div><p class="as-p">22 Dec – 4 Jan · holiday. Blocking dates also pauses new assignments.</p><a class="ds-link sm" href="#">Edit in Settings</a></section></div>
<div class="as-bar cal-sb"><span class="as-bn">%sEvents from your Google Calendar block these hours automatically. Their titles stay private.</span>%s</div>%s''' % (
        ''.join('<li><b>%s</b><div>%s</div>%s</li>' % (d, ''.join('<span class="cal-hp">%s</span>' % h for h in hs) if hs else '<span class="cal-na">Not available</span>', ghost('Edit hours' if hs else 'Add hours', '#', 'xs')) for d, hs in HRS),
        kv([('Default length', '30 minutes'), ('Buffer between meetings', '15 minutes'), ('Max meetings per day', '3'), ('Minimum notice', '24 hours'), ('Book up to', '3 weeks ahead')]),
        ic('cal', 14), '<span class="ds-btn sm2 ev-dis" aria-disabled="true"><span>Saved</span></span>' if saved else btn('Save availability', 'CAL-002b-Saved.dc.html', 'sm2'), (TOAST % (ck(13), 'Availability saved. Co-validators will see your new free slots.')).replace('ws-toast', 'ws-toast cal-tt') if saved else '')
def connect(gon=True):
    rows = lambda items: ''.join('<li><span class="cal-lo %s">%s</span><div><b>%s</b><small>%s</small></div>%s%s</li>' % (k, l, t, s, tagv('Connected', 'green') if on else '<span class="ds-tag line">Not connected</span>', ghost('Disconnect' if on else 'Connect', 'CAL-003b-Google.dc.html' if (not on) else '#', 'xs')) for k, l, t, s, on in items)
    tog = lambda t, s, on: '<li><div><b>%s</b><small>%s</small></div><span class="cal-tg%s" role="switch" aria-checked="%s" tabindex="0"><i></i></span></li>' % (t, s, ' on' if on else '', 'true' if on else 'false')
    return head('Calendar', 'Connected calendars', 'Sync your meetings and busy times, and create video links automatically.', '') + '''
<div class="as-two ob-in2"><section class="ds-card vd-card"><div class="vd-ch"><h3>Calendars</h3></div><ul class="cal-cn">%s</ul></section>
<section class="ds-card vd-card"><div class="vd-ch"><h3>Video meetings</h3></div><ul class="cal-cn">%s</ul></section></div>
<section class="ds-card vd-card cal-sync ob-in3"><div class="vd-ch"><h3>Sync settings</h3><span class="vd-k">Privacy first %s</span></div><ul class="cal-ts">%s</ul></section>''' % (
        rows([('g', 'G', 'Google Calendar', 'a•••@ononuju.com · two-way sync' if gon else 'Sync meetings and busy times', gon), ('m', 'O', 'Microsoft Outlook', 'Office 365 or Outlook.com', False)]), rows([('z', 'Z', 'Zoom', 'A Zoom link for every meeting you schedule', True)]),
        tip('Course content and case details never leave Credalio. Only the time, attendees’ first names and the Zoom link sync.'),
        tog('Add Credalio meetings to my calendar', 'With the Zoom link', True) + tog('Block my busy times', 'Busy events hide those slots in Credalio', True) + tog('Keep case details private', 'Your calendar shows “Credalio meeting” only', True))
GOOGLE = '''<a class="ra-scrim" href="CAL-003-Connect.dc.html" aria-label="Close"></a><div class="ra-dlg cal-gd" role="dialog" aria-modal="true" aria-label="Connect Google Calendar"><span class="ra-di cb"><b class="cal-g1">G</b></span><h2>Connect Google Calendar</h2><p>You’ll sign in with Google and allow Credalio to:</p>
<ul class="ws-nx">%s</ul><p class="as-fn">%sYou can disconnect at any time. Credalio never reads your other events’ titles or attendees.</p><div class="ra-da">%s%s</div></div>''' % (
    ''.join('<li>%s<span>%s</span></li>' % (ck(11), t) for t in ['See when you’re busy, not event details', 'Add your Credalio meetings with their Zoom links', 'Update or remove those meetings when they change']), ic('lock', 13), ghost('Cancel', 'CAL-003-Connect.dc.html', 'sm'), btn('Continue to Google', '#', 'sm2'))
def cal_empty():
    return head('Coordination', 'Calendar', 'Your case deadlines and meetings, synced with your own calendar.', '') + \
        '<section class="ds-card mv-due cal-cn0 ob-in2">%s<div><b>Connect your calendar to get started</b><small>Connect Google or Outlook so meetings sync and your busy times are respected, and connect Zoom for meeting links.</small></div>%s</section>' % (chip_ic('cal'), btn('Connect calendar', 'CAL-003-Connect.dc.html', 'sm2')) + \
        '<section class="ds-card vd-card ob-in3"><div class="vd-ch"><h3>Case deadlines</h3><a class="ds-link sm" href="CAL-002-Availability.dc.html">Set my availability</a></div><ul class="cal-up">%s</ul></section>' % ''.join(
            '<li><i class="cal-dot dl"></i><div><small>%s</small><b>%s</b><span>%s</span></div></li>' % r for r in [('Sat 28 Nov', 'VAL-2026-0084 due', 'Financial Management for Small Business Owners'), ('Thu 3 Dec', 'VAL-2026-0161 due', 'Course update · v1.1')])
CS = [('week', week()), ('month', month()), ('avail', avail()), ('saved', avail(True)), ('connect', connect()), ('google', connect(False) + GOOGLE), ('syncerr', week(True)), ('empty', cal_empty())]
write('Calendar.dc.html', doc('Validator · Calendar · shared source', BASE, shell('Calendar', BADGES, states(CS, 'week'), 'Calendar'), sjs('c', [k for k, _ in CS], 'week', {'syncerr': 'am', 'empty': 'gy'}), (1440, 1000)))

# ================================================================ meetings (focus)
SLOTS = ['Thu 26 · 09:00', 'Fri 27 · 10:00', 'Fri 27 · 11:00', 'Mon 30 · 14:00', 'Mon 30 · 15:00', 'Tue 1 · 10:00', 'Tue 1 · 15:00', 'Wed 2 · 14:00']
SLOTS_T = ['Thu 26 · 09:00', 'Thu 26 · 10:00', 'Fri 27 · 09:00', 'Mon 30 · 13:00', 'Mon 30 · 16:00', 'Tue 1 · 09:00', 'Tue 1 · 14:00', 'Wed 2 · 13:00']
def schedule(team=False, nozoom=False):
    who = ''.join('<span class="ds-opt%s" role="radio" aria-checked="%s" tabindex="0"><span class="vo-cbx">%s</span><span><b>%s</b> <small>%s</small></span></span>' % (' on' if (i == 1) == team else '', 'true' if (i == 1) == team else 'false', ck(11), a, b) for i, (a, b) in enumerate(
        [('Creator', 'Musa Okoro · picks one of your times'), ('Co-validators on this case', 'Grace Bello (Case Lead) · Femi Adeyemi')]))
    sl, picked = (SLOTS_T, {1}) if team else (SLOTS, {1, 3, 5})
    send = '<span class="ds-btn ev-dis" aria-disabled="true"><span>Send invitation</span></span>' if nozoom else btn('Send invitation', 'CAL-004b-Sent.dc.html')
    title = 'Team sync · question 4 answer key' if team else 'Lesson 1.2 cost categories · corrections'
    agenda = 'Agree the correct answer for Quiz 1 question 4 and who records the finding.' if team else 'Walk through the fixed vs variable cost corrections for Lesson 1.2 and agree what the corrected reading needs to cover.'
    zoom = '<div class="as-nb am cal-nz">%s<span><b>Zoom isn’t connected.</b> Paste a link, or <a class="ds-link sm" href="CAL-003-Connect.dc.html">connect Zoom</a> to create links automatically.</span></div><label class="ws-fl2"><span>Zoom link</span><input class="ds-in" placeholder="https://zoom.us/j/…"></label>' % ic('warn', 15) if nozoom else \
        '<p class="as-fn">%sThe Zoom link is created automatically when the meeting is confirmed.</p>' % ic('play', 14)
    return '''<div class="as-dc"><div class="as-dm"><div class="ob-in"><span class="vd-k">Calendar</span><h1 class="vd-h1">Schedule a meeting</h1><p class="vd-sub">Meetings always belong to a case you’re validating. Only validators can schedule. %s</p></div>
<section class="ds-card vd-card ob-in2"><div class="as-sh"><i>1</i><div><h3>Case</h3></div></div><span class="ra-sel nt">VAL-2026-0084 · %s%s</span></section>
<section class="ds-card vd-card ob-in2"><div class="as-sh"><i>2</i><div><h3>Who</h3></div></div><div class="vl-opts" role="radiogroup">%s</div></section>
<section class="ds-card vd-card ob-in3"><div class="as-sh"><i>3</i><div><h3>About</h3></div></div><div class="cal-ab"><label class="ws-fl2"><span>Title</span><input class="ds-in" value="%s"></label><label class="ws-fl2"><span>Length</span><span class="ra-sel nt">%s%s</span></label></div>
<label class="ws-fl2"><span>Agenda</span><textarea class="ds-in ws-fd" rows="2">%s</textarea></label><label class="ws-fl2"><span>Link to <small>Optional</small></span><span class="ra-sel nt">%s%s</span></label></section>
<section class="ds-card vd-card ob-in3"><div class="as-sh"><i>4</i><div><h3>When</h3><small>%s</small></div></div><div class="cal-sl">%s</div>%s</section></div>
<div class="as-mb"><span class="as-nb as-mn">%s</span>%s</div><aside class="ds-card as-sum ob-in2"><span class="vd-k">Invitation %s</span><b class="as-ct">%s</b>%s%s</aside></div>''' % (
        tip('Creators can’t request meetings. They accept one of your proposed times or decline with a note.'), COURSE, ic('chev', 14), who, title, '30 minutes' if team else '1 hour', ic('chev', 14), agenda,
        'Chapter 1 → Quiz 1 → question 4' if team else 'Chapter 1 → Lesson 1.2', ic('chev', 14),
        'Times when everyone is free · from Credalio availability and synced calendars' if team else 'Propose up to 3 times · the creator picks one',
        ''.join('<span class="cal-st%s" role="checkbox" aria-checked="%s" tabindex="0">%s%s</span>' % (' on' if i in picked else '', 'true' if i in picked else 'false', ck(10) if i in picked else '', s) for i, s in enumerate(sl)), zoom,
        '1 time chosen' if team else '3 times proposed', send, tip('Meeting notes you add afterwards are saved to the case record. Don’t share protected course content in the meeting chat.'),
        title, kv([('With', 'Grace Bello, Femi Adeyemi' if team else 'Musa Okoro · creator'), ('Times', '1 chosen' if team else '3 proposed'), ('Video', 'Paste a link' if nozoom else 'Zoom · automatic')]), send)
SENT = out(emb('cb', ic('send', 28)), '<span class="ds-tag line lg"><i class="vd-pul gy"></i>Awaiting the creator</span>', 'Invitation sent',
           'The creator can pick one of your 3 times or decline. We’ll notify you and add it to your calendar.',
           kv([('With', 'Musa Okoro · creator'), ('Proposed', 'Fri 27 · 10:00 · Mon 30 · 14:00 · Tue 1 · 10:00'), ('Zoom link', 'Created on confirmation')]), btn('View meeting', 'CAL-005b-Pending.dc.html'), '<a href="CAL-001-Week.dc.html">Back to calendar</a>')
def detail(state='ok'):
    pill = {'ok': tagv('Confirmed', 'green'), 'pending': '<span class="ds-tag line lg"><i class="vd-pul gy"></i>Waiting for the creator</span>', 'declined': '<span class="ds-tag amber lg">Declined · new times needed</span>'}[state]
    if state == 'ok': pill = '<span class="ds-tag green lg">%sConfirmed</span>' % ck(12)
    when = 'Friday 27 November 2026 · 10:00–11:00 WAT' if state == 'ok' else 'Proposed: Fri 27 · 10:00 · Mon 30 · 14:00 · Tue 1 · 10:00'
    top = ''
    if state == 'pending': top = '<div class="ws-ban gy cal-pb"><span class="ra-bi">%s</span><span><b>No reply yet.</b> The creator picks one of your times. Invitations expire after 48 hours.</span></div>' % ic('clock', 16)
    if state == 'declined': top = '<div class="ws-ban am cal-pb"><span class="ra-bi">%s</span><span><b>The creator declined:</b> “None of these times work for me. I’m free Tuesday 1 Dec after 13:00.”</span></div>' % ic('chat', 16)
    acts = {'ok': ghost('Reschedule', 'CAL-006-Reschedule.dc.html', 'sm') + ghost('Cancel meeting', 'CAL-006b-Cancel.dc.html', 'sm') + btn('Join Zoom', '#'),
            'pending': ghost('Withdraw invitation', '#', 'sm') + btn('Edit proposed times', 'CAL-004-Schedule.dc.html'),
            'declined': ghost('Reply in discussion', 'DSC-001b-Creator.dc.html', 'sm') + btn('Propose new times', 'CAL-004-Schedule.dc.html')}[state]
    notes = '<section class="ds-card vd-card"><div class="vd-ch"><h3>Meeting notes</h3><span class="vd-k">Saved to the case record</span></div><textarea class="ds-in ws-fd" rows="3" placeholder="Add notes after the meeting"></textarea><div class="cal-sv">%s</div></section>' % ghost('Save notes', '#', 'xs') if state == 'ok' else ''
    return '''<div class="ws-rep"><div class="ra-hrow ob-in"><div><span class="vd-k">Meeting · VAL-2026-0084</span><h1 class="vd-h1">Creator call · Lesson 1.2 fixes</h1></div>%s</div>%s
<div class="mv-dg ob-in2"><div class="cal-dm"><section class="ds-card vd-card"><div class="vd-ch"><h3>Details</h3></div>%s</section>
<section class="ds-card vd-card"><div class="vd-ch"><h3>Agenda</h3></div><p class="as-p">Walk through the fixed vs variable cost corrections for Lesson 1.2 and agree what the corrected reading needs to cover.</p></section>%s</div>
<section class="ds-card vd-card"><div class="vd-ch"><h3>Attendees</h3></div><ul class="ws-t3 cal-at">%s</ul><a class="ds-link sm" href="DSC-001b-Creator.dc.html">Open case discussion</a></section></div>
<div class="ws-acts ob-in3">%s</div></div>''' % (
        pill, top, kv([('When', when), ('Organiser', 'You · Subject Matter Validator'), ('Linked to', 'Chapter 1 → Lesson 1.2'), ('Zoom', 'zoom.us/j/84213 · created' if state == 'ok' else 'Created on confirmation')]), notes,
        '<li><img class="ws-av" src="%s" alt=""><div><b>Ada Ononuju</b><small>You · organiser</small></div>%s</li><li><span class="ws-av cr">MO</span><div><b>Musa Okoro</b><small>Course creator</small></div>%s</li>' % (
            ME, tagv('Going', 'green'), tagv('Accepted', 'green') if state == 'ok' else ('<span class="ds-tag line">No reply</span>' if state == 'pending' else '<span class="ds-tag line">Declined</span>')), acts)
RESCHED = '''<a class="ra-scrim" href="CAL-005-Detail.dc.html" aria-label="Close"></a><div class="ws-dlg" role="dialog" aria-modal="true" aria-label="Reschedule meeting"><div class="ws-dh"><h2>Reschedule meeting</h2><a class="ds-x sm" href="CAL-005-Detail.dc.html" aria-label="Close">%s</a></div>
<p class="as-p">The creator will be asked to pick one of your new times. The current time stays until they reply.</p><div class="cal-sl">%s</div>
<label class="ws-fl2"><span>Reason <small>Shared with attendees</small></span><textarea class="ds-in ws-fd" rows="2">A deadline moved. Could we meet a day later?</textarea></label><div class="ws-da">%s%s</div></div>''' % (
    ic('x', 16), ''.join('<span class="cal-st%s" role="checkbox" aria-checked="%s" tabindex="0">%s%s</span>' % (' on' if s in ('Mon 30 · 15:00', 'Tue 1 · 14:00') else '', 'true' if s in ('Mon 30 · 15:00', 'Tue 1 · 14:00') else 'false', ck(10) if s in ('Mon 30 · 15:00', 'Tue 1 · 14:00') else '', s) for s in ['Mon 30 · 13:00', 'Mon 30 · 15:00', 'Tue 1 · 14:00', 'Tue 1 · 16:00']),
    ghost('Keep current time', 'CAL-005-Detail.dc.html', 'sm'), btn('Send new times', 'CAL-005b-Pending.dc.html', 'sm2'))
CANCEL = '''<a class="ra-scrim" href="CAL-005-Detail.dc.html" aria-label="Close"></a><div class="ra-dlg" role="dialog" aria-modal="true" aria-label="Cancel meeting"><span class="ra-di am">%s</span><h2>Cancel this meeting?</h2><p>Attendees are notified and it’s removed from synced calendars. The Zoom link stops working.</p>
<label class="ws-fl2 cal-cr"><span>Reason <small>Optional</small></span><textarea class="ds-in ws-fd" rows="2">We resolved the question in the case discussion.</textarea></label><div class="ra-da">%s<a class="vx-danger" href="CAL-001-Week.dc.html">Cancel meeting</a></div></div>''' % (ic('x', 22), ghost('Keep meeting', 'CAL-005-Detail.dc.html', 'sm'))
GS = [('schedule', schedule()), ('sent', SENT), ('cov', schedule(True)), ('nozoom', schedule(False, True)), ('detail', detail()), ('pending', detail('pending')), ('declined', detail('declined')),
      ('resched', detail() + RESCHED), ('cancel', detail() + CANCEL)]
write('Meeting.dc.html', doc('Validator · meetings · shared source', BASE, noask('Calendar', '{{gSub}}', '', states(GS, 'schedule'), '', 'CAL-001-Week.dc.html'),
      sjs('g', [k for k, _ in GS], 'schedule', {'sent': 'ok', 'declined': 'am', 'pending': 'gy'}, " v.gSub = /schedule|cov|nozoom/.test(s) ? 'Schedule a meeting' : 'Meeting · VAL-2026-0084';"), (1440, 1000)))

B = [('MV-001-Active', 'My Validations · active', 'MyValidations', {'m': 'active'}), ('MV-001b-Submitted', 'My Validations · submitted', 'MyValidations', {'m': 'submitted'}),
     ('MV-001c-Completed', 'My Validations · completed', 'MyValidations', {'m': 'completed'}), ('MV-001d-Empty', 'My Validations · no cases', 'MyValidations', {'m': 'empty'}),
     ('MV-001e-Paused', 'My Validations · paused and withdrawn', 'MyValidations', {'m': 'paused'}), ('MV-002-Completed', 'Completed case summary', 'MyValidations', {'m': 'done'}),
     ('MV-002b-Submitted', 'Submitted case · awaiting decision', 'MyValidations', {'m': 'sub'}),
     ('DSC-001-Inbox', 'Discussions · inbox', 'Discussions', {'d': 'inbox'}), ('DSC-001b-Creator', 'Discussions · creator thread', 'Discussions', {'d': 'inbox', 'dp': 't'}),
     ('DSC-001c-Team', 'Discussions · team thread', 'Discussions', {'d': 'team'}), ('DSC-001d-CoValidator', 'Discussions · co-validator thread', 'Discussions', {'d': 'cov'}),
     ('DSC-002-New', 'Discussions · new message', 'Discussions', {'d': 'new'}), ('DSC-002b-Sent', 'Discussions · message sent', 'Discussions', {'d': 'sent'}),
     ('DSC-003-Empty', 'Discussions · no conversations', 'Discussions', {'d': 'empty'}), ('DSC-004-Closed', 'Discussions · closed case', 'Discussions', {'d': 'closed'}),
     ('DSC-005-Search', 'Discussions · search results', 'Discussions', {'d': 'search'}),
     ('CAL-001-Week', 'Calendar · week', 'Calendar', {'c': 'week'}), ('CAL-001b-Month', 'Calendar · month', 'Calendar', {'c': 'month'}),
     ('CAL-002-Availability', 'Calendar · my availability', 'Calendar', {'c': 'avail'}), ('CAL-002b-Saved', 'Calendar · availability saved', 'Calendar', {'c': 'saved'}),
     ('CAL-003-Connect', 'Calendar · connected calendars', 'Calendar', {'c': 'connect'}), ('CAL-003b-Google', 'Calendar · connect Google', 'Calendar', {'c': 'google'}),
     ('CAL-003c-SyncError', 'Calendar · sync error', 'Calendar', {'c': 'syncerr'}), ('CAL-007-Empty', 'Calendar · not connected', 'Calendar', {'c': 'empty'}),
     ('CAL-004-Schedule', 'Schedule a meeting · with the creator', 'Meeting', {'g': 'schedule'}), ('CAL-004b-Sent', 'Invitation sent', 'Meeting', {'g': 'sent'}),
     ('CAL-004c-CoValidators', 'Schedule a meeting · with co-validators', 'Meeting', {'g': 'cov'}), ('CAL-004d-NoZoom', 'Schedule a meeting · Zoom not connected', 'Meeting', {'g': 'nozoom'}),
     ('CAL-005-Detail', 'Meeting · confirmed', 'Meeting', {'g': 'detail'}), ('CAL-005b-Pending', 'Meeting · awaiting reply', 'Meeting', {'g': 'pending'}),
     ('CAL-005c-Declined', 'Meeting · creator declined', 'Meeting', {'g': 'declined'}), ('CAL-006-Reschedule', 'Reschedule meeting', 'Meeting', {'g': 'resched'}),
     ('CAL-006b-Cancel', 'Cancel meeting', 'Meeting', {'g': 'cancel'})]
H = json.load(open(os.path.join(HERE, 'vb9_h.json'))) if os.path.exists(os.path.join(HERE, 'vb9_h.json')) else {}
for code_, title, target, props in B:
    write(code_ + '.dc.html', wrapper(title + ' · Desktop', target, props, 1440, H.get(code_ + '.dc.html', 1000)))
    write(code_ + '-Mobile.dc.html', wrapper(title + ' · Mobile', target, props, 390, H.get(code_ + '-Mobile.dc.html', 1600)))
json.dump([[c, t, p] for c, t, _, p in B], open(os.path.join(HERE, 'vb9_boards.json'), 'w'))
print('ok', len(B), 'boards')
