"""Link 5 · Batch 2: My Qualifications (QU-01 … QU-07).

Qualifications.dc.html  prop q: pending | action | submitted | approved | live | multi | restricted
One page: role tabs, a status hero with a right panel, the same 5-stage path as the dashboard (Live split into verification, authorization, setup), authorization facts.
Client content kept; layout designed from scratch.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from v5kit import *

T = Toggles()
STAGES = ['Apply', 'Review', 'Training', 'Assessment', 'Live']
LIVE_SUB = ['Verification', 'Authorization', 'Workspace setup']
TICK = '<svg class="ko-tick" width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12.5 4.5 4.5L19 7.5" pathLength="1"></path></svg>'

def track(stages, live_sub=None, paused=False):
    """Same 5 stages as the dashboard path. stages: (state, detail); live_sub: states of the Live stage's 3 sub-steps."""
    h = ''
    for i, (t, (st, d)) in enumerate(zip(STAGES, stages)):
        mark = ck(14) if st == 'done' else ('<b class="vq-ex">!</b>' if st == 'am' else str(i + 1))
        h += '<li class="vp-s %s"><span class="vp-n">%s</span><b>%s</b><small>%s</small></li>' % (st, mark, t, d)
    now = next((i for i, (st, _) in enumerate(stages) if st != 'done'), 4)
    alld = all(st == 'done' for st, _ in stages)
    sub = ''
    if live_sub:
        sub = '<div class="vq-sub3"><span class="vd-k">Live needs</span>%s</div>' % ''.join(
            '<span class="vq-s3 %s">%s%s</span>' % (st, ck(11) if st == 'done' else ('<b class="vq-ex">!</b>' if st == 'am' else '<i></i>'), t) for t, st in zip(LIVE_SUB, live_sub))
    strip = ('<div class="vq-pstrip">%s<span>Live access paused while review <span class="nw">RV-0031</span> is open</span></div>' % ic('lock', 15)) if paused else ''
    k = 'Paused' if paused else ('All 5 stages done' if alld else 'Stage %d of 5' % (now + 1))
    return ('<section class="ds-card vd-card vd-pathc vq-track%s ob-in3"><div class="vd-ch"><h3>Your path to live validation</h3><span class="vd-k">%s</span></div>'
            '<ol class="vp%s" style="--p: %d%%">%s</ol>%s%s</section>') % (' paused' if paused else '', k, ' all' if alld and not paused else '', 80 if alld else now * 20, h, sub, strip)

def facts(eff='22 Nov 2026'):
    return ('<section class="ds-card vq-facts2 ob-in4"><div><span class="vd-k">Role</span><b>Educational Validator</b></div><div><span class="vd-k">Domain</span><b>Learning &amp; Personal Development</b></div>'
            '<div><span class="vd-k">Level</span><b>Junior</b></div><div><span class="vd-k">Effective from</span><b>%s</b></div><div><span class="vd-k">Scope%s</span><b>Tier 1 courses</b></div></section>') % (
        eff, tip('Tier 1 standard courses only. You can’t lead teams or review enterprise cases or appeals yet.'))

def tagv(t, tone=''):
    return '<span class="ds-tag %s">%s%s</span>' % (tone, ck(11) if tone == 'green' else '', t)

def roletabs(on):
    tabs = [('overview', 'Overview', '', 'QU-06-MultiRole'), ('ev', 'Educational', 'ok', 'QU-05-LiveEnabled'), ('sm', 'Subject Matter', 'gy', ''), ('av', 'Assessment', 'am', '')]
    return '<div class="vq-tabs ob-in" role="tablist" aria-label="Your roles">%s</div>' % ''.join(
        '<a role="tab" aria-selected="%s" class="%s" href="%s">%s%s</a>' % ('true' if k == on else 'false', 'on' if k == on else '', (h + '.dc.html') if (h and k != on) else '#', ('<i class="vq-dot %s"></i>' % d) if d else '', t) for k, t, d, h in tabs)

def hero(tone, emb, pill, h2, sub, body, acts, side=''):
    return ('<section class="ds-card vd-focus vq-hero %s ob-in2"><div class="vq-hl"><div class="vq-emb %s">%s</div>%s<h2>%s</h2><p class="vq-sub">%s</p>%s<div class="vd-fa">%s</div></div>'
            '<div class="vq-hr">%s</div></section>') % (tone, tone, emb, pill, h2, sub, body, acts, side)

HEAD = head('Readiness', 'My Qualifications', 'Track each role from training to live validation work.', '')
DONE4 = [('done', 'Readiness done · 19 Nov'), ('done', 'Approved 23 Nov'), ('done', 'Completed 25 Nov'), ('done', 'Passed 26 Nov')]

# ---- QU-01 · verification pending
PEND = HEAD + roletabs('ev') + hero('gy', '<span class="vq-scan">%s</span>' % ic('file', 26), '<span class="ds-tag"><i class="vd-pul gy"></i>Verification pending</span>',
    'We’re verifying your qualification', 'You passed the practical assessment. The qualification team is now checking your professional evidence.', '', '',
    '<ul class="vq-kv"><li><span class="vd-k">Usually takes</span><b>2 working days</b></li><li><span class="vd-k">Then</span><b>Authorization and workspace setup</b></li><li><span class="vd-k">Until then</span><b>Live cases stay off%s</b></li></ul>' % tip('Your profile, training history and other features stay open.')) + \
    track(DONE4 + [('now', 'Verification under review')], ['now', 'to', 'to'])

# ---- QU-02 · action required
UPL = ('<div class="vq-upl"><label class="vq-drop">%s<b>Drag a file here or <u>browse</u></b><small>PDF, JPG or PNG · up to 10 MB</small><input type="file" class="sr-only"></label>'
       '<a class="ds-link sm vq-note" href="#">%sAdd a note for the reviewer</a></div>') % (ic('upload', 22), ic('plus', 14))
ACTION = HEAD + roletabs('ev') + hero('am', ic('warn', 26), '<span class="ds-tag amber"><i class="vd-pul am"></i>Action required</span>',
    'One more document is needed', 'The qualification team asked for this on 19 Nov:',
    '<blockquote class="vq-q">Please add a document showing training you’ve delivered in the last 3 years, for example a course outline or a reference letter.</blockquote><span class="vd-due vq-due">%sDue Tue 24 Nov · 4 days left</span>' % ic('clock', 14),
    btn('Submit information', 'QU-03-InfoSubmitted.dc.html', 'sm2'), UPL) + \
    track(DONE4 + [('am', 'Verification · document needed')], ['am', 'to', 'to'])

# ---- QU-03 · information submitted (back to under review, with a toast)
SUBM = HEAD + roletabs('ev') + hero('gy', '<span class="vq-scan">%s</span>' % ic('file', 26), '<span class="ds-tag"><i class="vd-pul gy"></i>Verification under review</span>',
    'Thanks, the review continues', 'We’ll let you know as soon as there’s a decision.', '', '',
    '<div class="vq-file">%s<div><b>training-outline-2025.pdf</b><small>1.2 MB · sent just now</small></div>%s</div>' % (chip_ic('file'), tagv('Received', 'green'))) + \
    track(DONE4 + [('now', 'Verification under review')], ['now', 'to', 'to']) + \
    '<div class="vx-toast vq-toast" role="status">%s<span>Information submitted</span><i class="vx-tt"></i></div>' % ck(13)

# ---- QU-04 · approved, workspace setup incomplete
SETUP = [('cal', 'Availability', 'Weekly hours and time away', tagv('Complete', 'green'), ''),
         ('settings', 'Work preferences', 'Case types and workload', tagv('Complete', 'green'), ''),
         ('lock', 'Secure workspace access', 'Two-step sign-in', '<span class="ds-tag amber">Required</span>', ''),
         ('earn', 'Payment details', 'Before your first payout', '<span class="ds-tag">Optional now</span>', ghost('Add', '#', 'xs'))]
APPR = HEAD + roletabs('ev') + hero('ok', TICK, '<span class="ds-tag green">%sApproved</span>' % ck(12),
    'You’re approved to validate', 'One required step left: secure your workspace access. Then you’re live.%s' % tip('Approval doesn’t guarantee an immediate case. Offers depend on suitable cases and your availability.'), '',
    btn('Set up secure access', '#', 'sm2'),
    '<ul class="vq-setup">%s</ul>' % ''.join('<li>%s<div><b>%s</b><small>%s</small></div>%s%s</li>' % (chip_ic(i, 'ok' if 'green' in t else ('am' if 'amber' in t else 'gy')), a, b, t, x) for i, a, b, t, x in SETUP)) + \
    track(DONE4 + [('now', 'Workspace setup · 2 of 4')], ['done', 'done', 'now']) + facts()

# ---- QU-05 · live access enabled
LIVE = HEAD + roletabs('ev') + hero('ok live', '<span class="vq-live"><i></i><i></i>%s</span>' % ic('valid', 26), '<span class="ds-tag green"><i class="lv-d"></i>Live access enabled</span>',
    'Your validation workspace is ready', 'You’re eligible for assignments that match your role, approved expertise and availability.%s' % tip('Live access can be on with no offers yet. Offers depend on suitable cases, your availability, rotation and conflict checks.'), '',
    btn('View My Validations', '#', 'sm2') + ghost('Manage availability', '#', 'sm'),
    '<ul class="vq-kv"><li><span class="vd-k">Live since</span><b>22 Nov 2026</b></li><li><span class="vd-k">Offers</span><b>On · Mon–Fri, 10 hrs</b></li><li><span class="vd-k">Case materials</span><b>Open after you accept</b></li></ul>') + \
    track(DONE4 + [('done', 'Live since 22 Nov')], ['done', 'done', 'done']) + facts()

# ---- QU-06 · overview of several roles
RC = [('path', 'Educational Validator', 'Learning &amp; Personal Development · Junior', '<span class="ds-tag green"><i class="lv-d"></i>Live</span>', 'Live access enabled', ghost('Open', 'QU-05-LiveEnabled.dc.html', 'xs'), 'ok', 5),
      ('target', 'Subject Matter Validator', 'Data &amp; Analytics · Junior', '<span class="ds-tag"><i class="vd-pul gy"></i>Under review</span>', 'Live · verification under review', ghost('Open', '#', 'xs'), '', 4),
      ('quiz', 'Assessment Validator', 'Data &amp; Analytics · Junior', '<span class="ds-tag amber"><i class="vd-pul am"></i>Due 24 Nov</span>', 'Review · more evidence needed', btn('Add evidence', '#', 'sm2'), 'am', 1)]
MULTI = HEAD + roletabs('overview') + '''
<div class="vq-rc ob-in2">%s</div>
<section class="ds-card vd-card vq-tbl ob-in3"><div class="vd-ch"><h3>Role summary%s</h3></div>
<table><thead><tr><th>Role</th><th>Stage</th><th>Status</th><th>Live access</th></tr></thead><tbody>%s</tbody></table></section>''' % (
    ''.join('<article class="vq-card %s">%s<div class="vq-ct"><b>%s</b><small>%s</small></div>%s<div class="vq-prog" aria-label="%d of 5 stages"><span>%s</span><div>%s</div></div>%s</article>' % (
        tone, chip_ic(i, tone or 'cb'), t, s, tg, n, d, ''.join('<i class="%s"></i>' % ('d' if k < n else '') for k in range(5)), a) for i, t, s, tg, d, a, tone, n in RC),
    tip('Approval for one role never approves another, and you won’t fill two reviewer positions on the same case.'),
    ''.join('<tr><th scope="row">%s</th><td data-l="Stage">%s</td><td data-l="Status">%s</td><td data-l="Live access">%s</td></tr>' % r for r in [
        ('Educational Validator', 'Live', tagv('Complete', 'green'), '<span class="ds-tag green"><i class="lv-d"></i>On</span>'),
        ('Subject Matter Validator', 'Live · verification', '<span class="ds-tag"><i class="vd-pul gy"></i>Under review</span>', tagv('Off')),
        ('Assessment Validator', 'Review', '<span class="ds-tag amber">Action required</span>', tagv('Off'))]))

# ---- QU-07 · paused (review open)
CAN = '<ul class="vq-can"><li>%s<span>Finish accepted work</span>%s</li><li>%s<span>Earnings and payouts</span>%s</li><li class="no">%s<span>New assignment offers</span><span class="ds-tag">Paused</span></li></ul>' % (
    ic('assigned', 17), tagv('Allowed', 'green'), ic('earn', 17), tagv('Allowed', 'green'), ic('send', 17))
RESTR = HEAD + roletabs('ev') + hero('gy', ic('lock', 26), '<span class="ds-tag"><i class="vd-pul gy"></i>Paused</span>',
    'Live access is paused for now', 'New assignments are paused while a review is open. Your current work, earnings and support are not affected.',
    '<p class="vd-meta">Review <span class="nw">RV-0031</span> · from 18 Nov · a finding on a recent case is being double-checked</p>',
    btn('View review', '#', 'sm2') + ghost('Contact support', '#', 'sm'), '<span class="vd-k">What you can still do</span>' + CAN) + \
    track(DONE4 + [('done', 'Paused 18 Nov')], ['done', 'done', 'done'], paused=True) + facts()

STATES = [('pending', PEND, 'gy'), ('action', ACTION, 'am'), ('submitted', SUBM, 'gy'), ('approved', APPR, 'ok'), ('live', LIVE, 'ok'), ('multi', MULTI, 'cb'), ('restricted', RESTR, 'gy')]
BLOCKS = ''.join('<sc-if value="{{q_%s}}" hint-placeholder-val="{{ %s }}">%s</sc-if>' % (k, 'true' if k == 'pending' else 'false', h) for k, h, _ in STATES)
JS = T.js() + SHELL_JS + '''var TONES = %s;
class Component extends DCLogic {
  renderVals() {
    var q = this.props.q || 'pending', v = togVals(this);
    Object.keys(TONES).forEach(function (k) { v['q_'.concat(k)] = k === q; });
    v.tone = TONES[q];
    v.rootCls = ['pending', 'action', 'submitted', 'approved'].indexOf(q) > -1 ? 'v-app' : (q === 'restricted' ? 'v-quiet' : '');
    shellVals(this, v);
    return v;
  }
}''' % json.dumps({k: t for k, _, t in STATES})
CSS = kit.KIT_CSS + '\n' + dash.DASH_CSS + l4kit.BASE_CSS + SHELL_CSS + open(os.path.join(HERE, 'vb1.css')).read() + open(os.path.join(HERE, 'vb2q.css')).read()
write('Qualifications.dc.html', doc('Validator · My Qualifications · shared source', CSS, shell('Readiness', {'Assignment Requests': '2', 'My Validations': '3', 'Discussions': '4'}, BLOCKS, 'My Qualifications'), JS, (1440, 1400)))

BOARDS = [('QU-01-Pending', 'My Qualifications · verification pending', {'q': 'pending'}),
          ('QU-02-ActionRequired', 'My Qualifications · action required', {'q': 'action'}),
          ('QU-03-InfoSubmitted', 'My Qualifications · information submitted', {'q': 'submitted'}),
          ('QU-04-Approved', 'My Qualifications · approved, setup incomplete', {'q': 'approved'}),
          ('QU-05-LiveEnabled', 'My Qualifications · live access enabled', {'q': 'live'}),
          ('QU-06-MultiRole', 'My Qualifications · several roles', {'q': 'multi'}),
          ('QU-07-Restricted', 'My Qualifications · suspended', {'q': 'restricted'})]
H = json.load(open(os.path.join(HERE, 'vb2q_h.json'))) if os.path.exists(os.path.join(HERE, 'vb2q_h.json')) else {}
for code, title, props in BOARDS:
    write(code + '.dc.html', wrapper(title + ' · Desktop', 'Qualifications', props, 1440, H.get(code + '.dc.html', 1400)))
    write(code + '-Mobile.dc.html', wrapper(title + ' · Mobile', 'Qualifications', props, 390, H.get(code + '-Mobile.dc.html', 2400)))
json.dump([[c, t, p] for c, t, p in BOARDS], open(os.path.join(HERE, 'vb2q_boards.json'), 'w'))
print('ok', len(BOARDS) * 2 + 1, 'files')
