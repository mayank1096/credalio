"""Link 5 · Batch 10: Performance & Feedback (PER-*). Link 5B canvas.

Perf.dc.html      prop p — overview, breakdown (+ no data / provisional / partial / under dispute / recalculating / error),
                  dimension detail, case evidence (+ partially upheld), audit scoring, request correction (+ sent),
                  methodology, evidence drawer, history (+ snapshot / compare / change log / corrected / no history)
PerfFb.dc.html    prop f — feedback inbox + details, acknowledged, clarification, corrective action, overturned, empty;
                  development (+ activity, recommended, dismiss, submit evidence, pending, corrective, progress, revision, empty)
PerfRv.dc.html    prop r — reviews & disputes: requests, new request, submitted, under review, response needed, amended,
                  upheld, closed, promotion hold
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
        + open(os.path.join(HERE, 'vb8a.css')).read() + open(os.path.join(HERE, 'vb9.css')).read() + open(os.path.join(HERE, 'vb10.css')).read()
        ).replace('.vf-root:has(.vo-wrap) .vf-main,.vf-root:has(.vo-qwrap) .vf-main{max-width:1240px}', '').replace('.ds-opt.on:not(.ok) .vo-cbx', '.ds-opt.on .vo-cbx').replace('.vl-opts .ds-opt > span:not(.vl-ya)', '.vl-opts .ds-opt > span')
TICK, tagv = vb4.TICK, vb4.tagv
BADGES = {'Assignment Requests': '2', 'My Validations': '3', 'Discussions': '2'}
def emb(tone, icon, conf=False):
    return '<div class="ko-emb ko-v%s" aria-hidden="true">%s<span class="ko-halo"></span><span class="ko-disc">%s</span></div>' % ((' ' + tone) if tone else '', kit.conf() if conf else '', icon)
def out(e, pill, h1, sub, card, cta, links):
    return '<div class="id-out ra-out ob-in">%s%s<h1 class="vd-h1">%s</h1><p class="vd-sub">%s</p><div class="id-oc">%s</div><div class="id-cta">%s</div><p class="id-links">%s</p></div>' % (e, pill, h1, sub, card, cta, links)
def kv(rows): return '<dl class="ra-kv">%s</dl>' % ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % r for r in rows)
def card(title, body, k='', cls=''): return '<section class="ds-card vd-card %s"><div class="vd-ch"><h3>%s</h3>%s</div>%s</section>' % (cls, title, k, body)
def empty(icon, title, text, cta):
    return '<section class="ds-card ws-empty ob-in2"><span class="ws-ei">%s</span><b>%s</b><p>%s</p>%s</section>' % (ic(icon, 26), title, text, cta)
def back(h, t): return '<a class="mv-back ob-in" href="%s">%s<span>%s</span></a>' % (h, ic('back', 14), t)
def ban(tone, icon, html, act=''): return '<div class="ws-ban %s pf-ban ob-in2"><span class="ra-bi">%s</span><span>%s</span>%s</div>' % (tone, ic(icon, 16), html, act)
def dlg(icon, tone, title, text, acts, extra='', backh='#'):
    return '<a class="ra-scrim" href="%s" aria-label="Close"></a><div class="ra-dlg" role="dialog" aria-modal="true" aria-label="%s"><span class="ra-di %s">%s</span><h2>%s</h2><p>%s</p>%s<div class="ra-da">%s</div></div>' % (backh, title, tone, icon, title, text, extra, acts)
def wdlg(title, body, acts, backh):
    return '<a class="ra-scrim" href="%s" aria-label="Close"></a><div class="ws-dlg pf-dlg" role="dialog" aria-modal="true" aria-label="%s"><div class="ws-dh"><h2>%s</h2><a class="ds-x sm" href="%s" aria-label="Close">%s</a></div>%s<div class="ws-da">%s</div></div>' % (backh, title, title, backh, ic('x', 16), body, acts)
TOAST = '<div class="vx-toast ws-toast">%s<span>%s</span></div>'
def sjs(prop, keys, default, tones):
    return SHELL_JS + '''var KS = %s;
class Component extends DCLogic {
  renderVals() {
    var s = this.props.%s || '%s', v = {};
    KS.forEach(function (k) { v['s_'.concat(k)] = k === s; });
    v.tone = %s[s] || 'cb'; v.rootCls = '';
    shellVals(this, v);
    return v;
  }
}''' % (json.dumps(keys), prop, default, json.dumps(tones))
def states(S, default):
    return ''.join('<sc-if value="{{s_%s}}" hint-placeholder-val="{{ %s }}">%s</sc-if>' % (k, 'true' if k == default else 'false', h) for k, h in S)

TABS = [('ov', 'Overview', 'PER-001-Overview.dc.html'), ('bd', 'Breakdown', 'PER-002-Breakdown.dc.html'), ('fb', 'Feedback', 'PER-003-Inbox.dc.html'),
        ('hi', 'History', 'PER-004-History.dc.html'), ('dv', 'Development', 'PER-005-Development.dc.html'), ('rv', 'Reviews &amp; Disputes', 'PER-006-Requests.dc.html')]
def ptabs(on): return '<nav class="as-tb pf-tb ob-in" role="tablist">%s</nav>' % ''.join('<a class="%s" href="%s" role="tab">%s</a>' % ('on' if k == on else '', h, t) for k, t, h in TABS)
def phead(on, h1, sub, strip=''): return head('Insight', h1, sub, strip) + ptabs(on)

DIMS = [('Review Accuracy &amp; Quality', 35, 90.1, 31.53, '18 verified quality evaluations', 'PER-002A-ReviewAccuracy.dc.html'), ('Evidence &amp; Feedback Quality', 25, 86, 21.50, '18 verified quality evaluations', 'PER-002c-Evidence.dc.html'),
        ('Timeliness &amp; Reliability', 20, 95, 19.00, '41 eligible workflow records', 'PER-002c-Evidence.dc.html'), ('Professional Conduct &amp; Collaboration', 10, 92, 9.20, '12 verified collaboration records', 'PER-002c-Evidence.dc.html'),
        ('Standards Compliance', 10, 88, 8.80, '24 verified compliance records', 'PER-002c-Evidence.dc.html')]
def dimbars(state='ok'):
    rows = ''
    for i, (n, w, sc, ctb, ev, h) in enumerate(DIMS):
        val, bar, cls = '%g' % sc, sc, ''
        if state == 'nodata': val, bar, cls = 'Not yet', 0, 'na'
        if state == 'prov': val, bar, cls = ['2 evaluations', '2 evaluations', '3 cases tracked', '1 record', '2 records'][i], 0, 'na'
        if state == 'partial' and i == 3: val, bar, cls = 'Needs evidence', 0, 'na'
        if state == 'dispute' and i == 0: cls = 'dsp'
        rows += '<li class="%s"><a href="%s"><span class="pf-dn"><b>%s</b><small>%d%% weight</small></span><span class="pf-db"><i style="width: %s%%"></i></span><span class="pf-dv">%s</span></a></li>' % (cls, h, n, w, bar, val)
    return '<ul class="pf-dims">%s</ul>' % rows

def hero(state='ok', score='90.0', note='Calculated 20 Nov 2026 · +1.4 since October'):
    pill = {'ok': tagv('Verified', 'green'), 'prov': '<span class="ds-tag line">Provisional</span>', 'partial': '<span class="ds-tag line"><i class="vd-pul gy"></i>VPS pending</span>',
            'dispute': '<span class="ds-tag line"><i class="vd-pul gy"></i>Under review</span>', 'recalc': '<span class="ds-tag blue"><i class="vd-pul"></i>Recalculating</span>', 'nodata': '<span class="ds-tag line">Not yet available</span>'}[state]
    big = {'nodata': '—', 'prov': '—', 'partial': '88.6'}.get(state, score)
    pct = {'nodata': 0, 'prov': 0}.get(state, float(big) if big != '—' else 0)
    sub = {'prov': '3 of 5 quality-evaluated cases needed to publish a verified VPS', 'partial': 'Last verified VPS · 31 Oct 2026', 'nodata': 'Appears after your first quality-evaluated cases',
           'recalc': 'Last verified 20 Nov 2026, 09:14 · new snapshot coming'}.get(state, note)
    r = ring(pct, big, '/ 100', 'pfh%s' % state, 150, state == 'ok')
    return '''<section class="ds-card vd-focus pf-hero ob-in2"><div class="pf-hs">%s<div><span class="vd-k">Validator performance score %s</span>%s<small>%s</small></div></div>%s</section>''' % (
        r, tip('Approval rates and Nova usage never affect your VPS. Missing evidence is never scored as zero.'), pill, sub, dimbars(state))

# ---------------------------------------------------------------- overview
OVERVIEW = phead('ov', 'Performance &amp; Feedback', 'How your validation work is measured, what reviewers said, and how to keep improving.', btn('View breakdown', 'PER-002-Breakdown.dc.html', 'sm2')) + hero() + '''
<section class="ds-card pf-career ob-in3">%s<div><span class="vd-k">Career connection</span><b>Principal Validator</b><small>The Principal threshold (90) is met. Ranks never drop automatically if your VPS dips.</small></div><a class="ds-link sm" href="#">Career Progression</a></section>
<div class="vd-two ob-in3">%s%s</div>%s''' % (
    chip_ic('badge', 'ok'),
    card('Needs your attention', '<ul class="pf-att"><li>%s<div><b>Confidentiality &amp; Evidence Handling</b><small>Required action · due 5 Dec</small></div><span class="ds-tag amber">Required</span></li><li>%s<div><b>New feedback to read</b><small>From quality reviewers</small></div><span class="ds-tag blue">1 new</span></li><li>%s<div><b>Review request PRD-2026-0042</b><small>Quality evaluation · VAL-2026-0119</small></div><span class="ds-tag line">Under review</span></li></ul>' % (chip_ic('lock', 'am'), chip_ic('chat'), chip_ic('file'))),
    card('Recent feedback', '<ul class="pf-rf"><li><span class="vd-k">Quality audit · 18 Nov</span><b>Strong subject-accuracy review</b><p>You correctly identified that loan principal was treated as an expense. One chance to make references more specific.</p><small>VAL-2026-0148 · affects VPS once verified</small></li><li><span class="vd-k">Development feedback · 16 Nov</span><b>Make recommendations more specific</b><p>Name the exact lesson, activity or timestamp and the expected correction in each recommendation.</p><small>VAL-2026-0132 · no VPS impact</small></li></ul>', '<a class="ds-link sm" href="PER-003-Inbox.dc.html">All feedback</a>'),
    card('Development', '<ul class="pf-att"><li>%s<div><b>Writing Evidence-Based Validation Feedback</b><small>Evidence &amp; Feedback Quality · 2 of 5 lessons</small></div><span class="ds-tag blue"><i class="vd-pul"></i>In progress</span></li><li>%s<div><b>Assessment Alignment &amp; Learning Outcomes</b><small>Review Accuracy &amp; Quality · 45 min</small></div><span class="ds-tag line">Recommended</span></li></ul>' % (chip_ic('path'), chip_ic('quiz')), '<a class="ds-link sm" href="PER-005-Development.dc.html">All activities</a>', 'ob-in4'))

# ---------------------------------------------------------------- breakdown + states
OCT = [89, 84, 94, 88, 88]
def calc_table(state='ok'):
    if state == 'partial':
        vals = [(n, w, OCT[i], OCT[i] * w / 100.0, 'Last verified 31 Oct') for i, (n, w, sc, c, ev, h) in enumerate(DIMS)]
        foot, fm = '88.6', '31.15 + 21.00 + 18.80 + 8.80 + 8.80 = 88.55, your last verified VPS (31 Oct). The new VPS publishes once every dimension has evidence.'
    else:
        vals = [(n, w, sc, c, ev) for n, w, sc, c, ev, h in DIMS]
        foot = '90.0'
        fm = {'recalc': 'Last verified 20 Nov 2026: 31.53 + 21.50 + 19.00 + 9.20 + 8.80 = 90.03. A new snapshot publishes after the recalculation.',
              'dispute': '31.53 + 21.50 + 19.00 + 9.20 + 8.80 = 90.03. Review Accuracy includes the evaluation under review; it stays until a decision.'}.get(state, '31.53 + 21.50 + 19.00 + 9.20 + 8.80 = 90.03, shown to one decimal. Rolling 12-month window · policy VPS v1.0.')
    rows = ''.join('<tr><th scope="row"><b>%s</b><small>%s</small></th><td data-l="Weight">%d%%</td><td data-l="Score">%g</td><td><b>+%.2f pts</b></td></tr>' % (n, ev, w, sc, c) for n, w, sc, c, ev in vals)
    tot = '<tfoot><tr><th scope="row">Total</th><td>100%%</td><td></td><td><b>%s</b></td></tr></tfoot>' % foot
    return '<section class="ds-card ob-in3 as-lt pf-ct"><table class="ra-tb pf-t"><thead><tr><th>Dimension</th><th>Weight</th><th>Score</th><th>Contribution</th></tr></thead><tbody>%s</tbody>%s</table><p class="pf-fm">%s%s <a class="ds-link sm" href="PER-002b-Methodology.dc.html">Methodology</a></p></section>' % (rows, tot, ic('help', 13), fm)
SEGC = ['#0E3BB8', '#1652F0', '#5C86FF', '#9DB8F7', '#C8D6FA']
def contrib():
    return '''<section class="ds-card vd-focus pf-cb ob-in2"><div class="pf-cbh"><div><span class="vd-k">Validator performance score %s</span><b>90.0 <small>/ 100</small></b></div>%s</div>
<div class="pf-bar" role="img" aria-label="VPS 90.0 built from five weighted dimensions">%s<i class="rest" style="width: 9.97%%"></i></div><ul class="pf-lg">%s</ul></section>''' % (
        tip('Approval rates and Nova usage never affect your VPS. Missing evidence is never scored as zero.'), tagv('Verified', 'green'),
        ''.join('<i style="width: %.2f%%; background: %s" title="%s · +%.2f"></i>' % (c, SEGC[k], n, c) for k, (n, w, sc, c, ev, h) in enumerate(DIMS)),
        ''.join('<li><i style="background: %s"></i><span>%s</span><b>+%.2f</b></li>' % (SEGC[k], n, c) for k, (n, w, sc, c, ev, h) in enumerate(DIMS)))
def breakdown(state='ok'):
    top = {'ok': ban('gy', 'clock', '<b>1 evaluation is under independent review</b> (VAL-2026-0119). Your VPS isn’t reduced while it’s reviewed.', ghost('Track', 'PER-006d-UnderReview.dc.html', 'xs')),
           'nodata': '', 'prov': ban('gy', 'help', '<b>Provisional indicators only.</b> We don’t publish a score from too small a sample. Not every case needs a manual audit.'),
           'partial': ban('gy', 'help', '<b>Professional Conduct &amp; Collaboration needs more verified evidence.</b> Your new VPS publishes once all five dimensions have evidence. Your last verified score stays valid.'),
           'dispute': ban('gy', 'clock', '<b>Your VPS is under review.</b> An evaluation for VAL-2026-0119 is with an independent reviewer. Your last verified score stays visible and isn’t reduced because you asked.', ghost('Track PRD-2026-0042', 'PER-006d-UnderReview.dc.html', 'xs')),
           'recalc': ban('cb', 'clock', '<b>Recalculating your VPS</b> after a verified correction on 24 Nov. Showing your last verified score (20 Nov) until the new snapshot is published.')}[state]
    guide = card('Development guidance', '<ul class="pf-gd"><li class="s"><span class="vd-k">Strength</span><b>Timeliness &amp; Reliability · 95</b><small>Every eligible deadline met in the window.</small></li><li class="i"><span class="vd-k">To improve</span><b>Evidence &amp; Feedback Quality · 86</b><small>Reference the exact lesson or item.</small></li><li><span class="vd-k">Suggested activity</span><b>Writing Evidence-Based Validation Feedback</b><small>30 minutes · <a class="ds-link sm" href="PER-005b-Activity.dc.html">Continue</a></small></li></ul>', '', 'ob-in4')
    if state == 'nodata':
        body = hero('nodata') + empty('analytics', 'Nothing to score yet', 'Once you complete cases and at least 5 are independently quality-evaluated, your verified VPS appears here. Missing evidence is never scored as zero.', btn('Go to My Validations', 'MV-001-Active.dc.html', 'sm2'))
    else:
        body = top + (contrib() if state == 'ok' else hero(state)) + ('' if state == 'prov' else calc_table(state)) + (guide if state == 'ok' else '')
    return phead('bd', 'Performance breakdown', 'Understand how your performance is measured.', ghost('Report incorrect record', 'PER-002A-e-RequestCorrection.dc.html', 'sm')) + body
ERROR = phead('bd', 'Performance breakdown', 'Understand how your performance is measured.') + empty('warn', 'We couldn’t load your performance data', 'Nothing is shown rather than an unverified score. Your published scores are safe.', btn('Try again', 'PER-002-Breakdown.dc.html', 'sm2'))

# ---------------------------------------------------------------- dimension detail + case evidence
CRIT = [('Accuracy of findings', 35, 92), ('Identification of material issues', 25, 88), ('Professional judgement and reasoning', 25, 90), ('Consistency with validation standards', 15, 89.3)]
AUD = [('VAL-2026-0148', 'Budgeting Fundamentals · 18 Nov 2026', '92.25', tagv('Upheld', 'green'), 'PER-002A-b-CaseEvidence.dc.html'),
       ('VAL-2026-0132', 'Financial Planning Essentials · 12 Nov 2026', '87', '<span class="ds-tag line">Partially upheld</span>', 'PER-002A-c-PartiallyUpheld.dc.html'),
       ('VAL-2026-0119', 'Introduction to Business Finance · 12 Nov 2026', '82', '<span class="ds-tag line">Under review</span>', 'PER-006d-UnderReview.dc.html')]
ACCURACY = back('PER-002-Breakdown.dc.html', 'Breakdown') + head('Dimension 1 of 5 · weight 35%', 'Review Accuracy &amp; Quality', 'Verified evidence behind this dimension.', tagv('Verified', 'green')) + '''
<section class="ds-card vd-focus pf-dh ob-in2"><div class="pf-hs">%s<div><span class="vd-k">Verified dimension score</span><b class="pf-c">31.53 <small>/ 35 points to your VPS</small></b><small>0.35 × 90.1</small></div></div><ul class="pf-cr">%s</ul></section>
%s''' % (ring(90.1, '90.1', '/ 100', 'pfa', 130, True), ''.join('<li><span>%s</span><span class="pf-db"><i style="width: %s%%"></i></span><b>%g</b><small>%d%%</small></li>' % (n, s, s, w) for n, w, s in CRIT),
         card('Case audits', '<ul class="pf-au">%s</ul><p class="as-fn">%sShowing 3 of 18 verified evaluations. Each case counts once per role, and the score uses every eligible audit in the window.</p>' % (
             ''.join('<li><a href="%s"><div><span class="vd-k">%s</span><b>%s</b></div>%s<b class="pf-as">%s</b>%s</a></li>' % (h, c, t, st, s, ic('chev', 16)) for c, t, s, st, h in AUD), ic('help', 13)), '<span class="vd-k">Subject Matter Validator</span>', 'ob-in3'))
def case_ev(partial=False):
    c, t = ('VAL-2026-0132', 'Financial Planning Essentials') if partial else ('VAL-2026-0148', 'Budgeting Fundamentals')
    find = 'Lesson 3 treats a fixed monthly subscription as variable, and the 18% savings-rate example is wrong.' if partial else 'Lesson 4 treats the full monthly loan repayment as a business expense. Only the interest is an expense; the principal reduces the liability. The worked example overstates expenses and understates profit, and quiz item 3 repeats the error.'
    aud = 'The core finding is supported. The savings-rate example is within the rounding the lesson states, so only the first issue is a material error.' if partial else 'You correctly identified the misclassification and its effect on the quiz. The finding is accurate and material. The recommendation could cite the exact quiz marking criterion that needs to change.'
    dec = ('Partially upheld', 'Your main finding stands. One sub-point was within acceptable rounding, so only the verified deficiency is scored.', 'line') if partial else ('Finding upheld', 'The auditor confirmed your central finding. A minor improvement was recorded.', 'green')
    steps = [('Your original finding · locked', find), ('Referenced learning evidence', 'Lesson 4 · Tracking business expenses · video 06:32 · worked example and transcript<br>Quiz 4 · Expense check · item 3 · question and marking key' if not partial else 'Lesson 3 · reading · page 2 · cost table'),
             ('Quality auditor’s assessment', aud)]
    extra = card('Audit decisions explained', '<table class="ra-tb pf-dt"><tbody>%s</tbody></table>' % ''.join('<tr><th scope="row">%s</th><td>%s</td><td>%s</td></tr>' % r for r in [
        ('Upheld', 'The auditor confirms your finding', 'Scored by the rubric'), ('Partially upheld', 'Main finding supported; part needs correction', 'Only verified deficiencies scored'),
        ('Not supported', 'Evidence doesn’t support the finding', 'Documented rubric scoring'), ('Insufficient evidence', 'No defensible conclusion possible', 'No final score from this audit'),
        ('Amended', 'An authorized correction changes the evaluation', 'Affected scores recalculated'), ('Overturned', 'Independent review invalidates the audit', 'Evidence removed or replaced')]), '', 'ob-in4') if partial else ''
    rows4 = [('Accuracy', '35%', '31.50'), ('Material issues', '25%', '20.00'), ('Judgement', '25%', '22.00'), ('Consistency', '15%', '13.50')] if partial else [('Accuracy', '35%', '33.25'), ('Material issues', '25%', '22.50'), ('Judgement', '25%', '23.00'), ('Consistency', '15%', '13.50')]
    return back('PER-002A-ReviewAccuracy.dc.html', 'Review Accuracy &amp; Quality') + head('%s · %s' % (c, t), 'Case evidence and audit decision', ('Subject accuracy · cost classification' if partial else 'Subject accuracy · expense classification') + ' · version reviewed v1.0', '<span class="ds-tag %s lg">%s%s</span>' % (dec[2], ck(12) if not partial else '', dec[0])) + '''
<div class="pf-ce ob-in2"><ol class="pf-st">%s<li class="dec%s"><i>4</i><div><span class="vd-k">Audit decision</span><b>%s</b><p>%s</p></div></li></ol>
<aside class="pf-side">%s%s</aside></div>%s<div class="ws-acts ob-in4">%s%s</div>''' % (
        ''.join('<li><i>%d</i><div><span class="vd-k">%s</span><p>%s</p></div></li>' % (i + 1, a, b) for i, (a, b) in enumerate(steps)), ' nt' if partial else '', dec[0], dec[1],
        card('Audit scoring', '<table class="ra-tb pf-sc"><tbody>%s</tbody><tfoot><tr><th scope="row">Case score</th><td>100%%</td><td><b>%s</b></td></tr></tfoot></table>' % (''.join('<tr><th scope="row">%s</th><td>%s</td><td>%s</td></tr>' % r for r in rows4), '87.00' if partial else '92.25'), '<a class="ds-link sm" href="PER-002A-d-AuditScoring.dc.html">How it was scored</a>'),
        card('Case information', kv([('Service', 'Standard course validation'), ('Role', 'Subject Matter'), ('Rubric', 'Audit rubric v1.0'), ('Audit date', '12 Nov 2026' if partial else '18 Nov 2026')])),
        extra, ghost('Request record correction', 'PER-002A-e-RequestCorrection.dc.html', 'sm'), btn('Back to Review Accuracy', 'PER-002A-ReviewAccuracy.dc.html'))
AUDITSC = back('PER-002A-b-CaseEvidence.dc.html', 'Case evidence') + head('VAL-2026-0148 · Review Accuracy &amp; Quality', 'How this audit was scored', 'Each criterion is scored 0–100, then weighted.', '') + '''
<section class="ds-card vd-card ob-in2"><table class="ra-tb pf-sc"><thead><tr><th>Criterion</th><th>Weight</th><th>Criterion score</th><th>Contribution</th></tr></thead><tbody>%s</tbody><tfoot><tr><th scope="row">Case score</th><td>100%%</td><td></td><td><b>92.25</b></td></tr></tfoot></table></section>
<p class="as-fn ob-in3">%sYour dimension score (90.1) is the equal-weighted average of every eligible verified case audit in the window, each case once per role. It isn’t an average of the three audits shown.</p>
<div class="ws-acts ob-in4">%s</div>''' % (''.join('<tr><th scope="row">%s</th><td>%s</td><td>%s</td><td><b>%s</b></td></tr>' % r for r in [('Accuracy of findings', '35%', '95', '33.25'), ('Identification of material issues', '25%', '90', '22.50'), ('Professional judgement', '25%', '92', '23.00'), ('Standards consistency', '15%', '90', '13.50')]), ic('help', 14), btn('Back to case evidence', 'PER-002A-b-CaseEvidence.dc.html'))
REASONS = ['Incorrect case evidence: wrong content version reviewed', 'Incorrect attribution: the finding belongs to another validator', 'Incorrect rubric application', 'Missing supporting evidence', 'Calculation error', 'Professional judgement dispute', 'Other']
REQCORR = case_ev() + wdlg('Request a record correction', '''<p class="as-p">Case VAL-2026-0148 · Review Accuracy &amp; Quality</p><span class="ws-fl">What needs to be reviewed?</span><div class="vl-opts pf-rs" role="radiogroup">%s</div>
<label class="ws-fl2"><span>Explain the issue</span><textarea class="ds-in ws-fd" rows="3">The audit cites transcript v1.1, but I reviewed v1.0 (submitted 10 Nov). In v1.0 the quiz item I flagged reads differently, so criterion 1.2 was scored against the wrong text.</textarea></label>
<label class="ws-fl2"><span>Supporting evidence <small>Optional</small></span><input class="ds-in" value="Evidence record EV-0148-07 · quiz 4 item 3 screenshot"></label>
<span class="ds-opt on pf-cf" role="checkbox" aria-checked="true" tabindex="0"><span class="vo-cbx">%s</span><span>I confirm this request is accurate to the best of my knowledge.</span></span>
<p class="as-fn">%sAn independent reviewer, not the original auditor, decides. Asking never lowers your VPS.</p>''' % (
    ''.join('<span class="ds-opt%s" role="radio" aria-checked="%s" tabindex="0"><span class="vo-cbx">%s</span><span>%s</span></span>' % (' on' if i == 0 else '', 'true' if i == 0 else 'false', ck(11), t) for i, t in enumerate(REASONS)), ck(11), ic('lock', 13)),
    ghost('Cancel', 'PER-002A-b-CaseEvidence.dc.html', 'sm') + btn('Submit request', 'PER-002A-f-CorrectionSent.dc.html', 'sm2'), 'PER-002A-b-CaseEvidence.dc.html')
CORRSENT = out(emb('gy', ic('send', 28)), '<span class="ds-tag line lg"><i class="vd-pul gy"></i>Under review</span>', 'Correction request submitted',
               'We’ve recorded your request and kept the published evaluation. An independent reviewer will examine it.',
               kv([('Request', 'PRD-2026-0043'), ('Record', 'VAL-2026-0148 · Review Accuracy'), ('Reason', 'Incorrect case evidence'), ('Your VPS meanwhile', 'Unchanged while under review'), ('Target', '10 business days')]),
               btn('Track request', 'PER-006d-UnderReview.dc.html'), '<a href="PER-002-Breakdown.dc.html">Back to breakdown</a>')
METHOD = back('PER-002-Breakdown.dc.html', 'Breakdown') + head('Calculation', 'Scoring methodology', 'Every dimension is scored 0–100 with documented criteria. The same five dimensions and weights apply to every role; the rubric underneath reflects yours.', '') + '''
<section class="ds-card vd-card pf-fx ob-in2"><ol>%s</ol><p class="as-fn">%sStored to four decimals, shown to one. Advancement uses the unrounded score, so a displayed 90.0 that is really 89.96 doesn’t meet 90.</p></section>
<div class="pf-mg ob-in3">%s</div>%s''' % (
    ''.join('<li><i>%d</i><div><b>%s</b><code>%s</code></div></li>' % (i + 1, a, b) for i, (a, b) in enumerate([('Criteria', 'verified rubric scores and workflow metrics, each 0–100'), ('Dimension score', 'D = Σ (criterion score × criterion weight)'), ('Your VPS', 'VPS = 0.35·D1 + 0.25·D2 + 0.20·D3 + 0.10·D4 + 0.10·D5')])), ic('help', 13),
    ''.join('<section class="ds-card vd-card"><div class="vd-ch"><h3>%s</h3><span class="ds-tag line">%d%%</span></div><ul class="vo-learn as-ul">%s</ul><p class="pf-nt">%s</p></section>' % (n, w, ''.join('<li>%s<span>%s</span></li>' % (ck(11), x) for x in items), note) for n, w, items, note in [
        ('Review Accuracy &amp; Quality', 35, ['Accuracy of findings', 'Identification of material issues', 'Professional judgement and reasoning', 'Consistency with validation standards'], 'A well-supported rejection earns the same as a well-supported approval.'),
        ('Evidence &amp; Feedback Quality', 25, ['Evidence and references', 'Clarity and specificity', 'Actionable recommendations', 'Constructive communication'], 'You don’t lose points if a creator chooses not to act on a valid recommendation.'),
        ('Timeliness &amp; Reliability', 20, ['Eligible deadlines met (50%)', 'Assigned responsibilities completed (30%)', 'Timely responses (20%)'], 'Creator-controlled delays and platform outages are excluded.'),
        ('Professional Conduct &amp; Collaboration', 10, ['Professional communication', 'Collaboration with your team', 'Conflict-of-interest conduct', 'Respect for role boundaries'], 'Unverified complaints and personal disagreements don’t count.'),
        ('Standards Compliance', 10, ['Correct use of validation rubrics', 'Required workflow and documentation', 'Confidentiality and information handling', 'Correct escalation'], 'A serious breach triggers a separate authorization review.')]),
    card('Evidence lifecycle', '<ol class="pf-lc">%s</ol><p class="as-fn">%sA creator’s rating, complaint or compliment can start a quality review, but never sets your score on its own.</p>' % (''.join('<li><i>%d</i><span><b>%s</b><small>%s</small></span></li>' % (i + 1, a, b) for i, (a, b) in enumerate([
        ('Captured', 'Findings, logs or feedback recorded'), ('Pending', 'Authorized or automated verification'), ('Verified', 'Approved for scoring'), ('Published', 'Counts toward your VPS'), ('Disputed or corrected', 'Upheld, amended or invalidated by an independent reviewer')])), ic('help', 13)), '', 'ob-in4'))
DRAWER = breakdown() + '''<a class="ra-scrim" href="PER-002-Breakdown.dc.html" aria-label="Close"></a><aside class="pf-drw" role="dialog" aria-modal="true" aria-label="Supporting evidence"><div class="ws-dh"><div><span class="vd-k">Quality evaluation</span><h2>Evidence Quality Review</h2></div><a class="ds-x sm" href="PER-002-Breakdown.dc.html" aria-label="Close">%s</a></div>
%s<section class="pf-dws"><span class="vd-k">Evaluation findings</span><p>The findings were accurate and supported by relevant course evidence. Some recommendations could reference the affected learning activities more specifically.</p></section>
<section class="pf-dws"><span class="vd-k">Recommended improvement</span><p>Reference the exact lesson, activity, timestamp or assessment item when suggesting a correction.</p></section>
<p class="as-fn">%sYou only see evidence about your own work, never other validators’ restricted notes.</p><div class="ws-da">%s%s</div></aside>''' % (
    ic('x', 16), kv([('Course', 'Budgeting Fundamentals'), ('Role', 'Subject Matter Validator'), ('Dimension', 'Evidence &amp; Feedback Quality'), ('Evaluation score', '88 / 100'), ('Verified by', 'Authorized Quality Reviewer')]), ic('lock', 13),
    ghost('Report an incorrect evaluation', 'PER-002A-e-RequestCorrection.dc.html', 'sm'), btn('Open full case evidence', 'PER-002A-b-CaseEvidence.dc.html', 'sm2'))

# ---------------------------------------------------------------- history
TREND = [('May', 79.2), ('Jun', 82.0), ('Jul', 84.1), ('Aug', 85.5), ('Sep', 87.2), ('Oct', 88.6), ('Nov', 90.0)]
def _svg(points, h, w, thr, label, every, mob):
    lo, hi = 70, 100
    pad = 34 if mob else 40
    X = lambda i: pad + i * (w - pad - 24) / (len(points) - 1)
    Y = lambda v: 12 + (hi - v) * (h - 40) / (hi - lo)
    grid = ''.join('<line x1="%d" x2="%d" y1="%.1f" y2="%.1f" class="g"></line><text x="%d" y="%.1f" class="yl">%d</text>' % (pad, w - 16, Y(v), Y(v), pad - 8, Y(v) + 4, v) for v in (70, 80, 90, 100))
    th = ('<line x1="%d" x2="%d" y1="%.1f" y2="%.1f" class="th"></line><text x="%d" y="%.1f" class="tl">%s</text>' % (pad, w - 16, Y(thr), Y(thr), pad + 4, Y(thr) - 6, 'Principal threshold %d' % thr)) if thr else ''
    path = 'M ' + ' L '.join('%.1f %.1f' % (X(i), Y(v)) for i, (m, v) in enumerate(points))
    dots = ''.join('<circle cx="%.1f" cy="%.1f" r="%d" class="%s"><title>%s 2026 · %.1f</title></circle>' % (X(i), Y(v), 5 if i == len(points) - 1 else 4, 'last' if i == len(points) - 1 else 'pt', m, v) for i, (m, v) in enumerate(points))
    xl = ''.join('<text x="%.1f" y="%d" class="xl">%s</text>' % (X(i), h - 6, m) for i, (m, v) in enumerate(points) if (i % every == 0 or i == len(points) - 1))
    lx, ly = X(len(points) - 1), Y(points[-1][1])
    tipb = '<g class="tt" transform="translate(%.1f %.1f)"><rect x="-104" y="-50" width="96" height="36" rx="10"></rect><text x="-94" y="-34" class="t1">%s 2026</text><text x="-94" y="-20" class="t2">%s %.1f</text></g>' % (lx, ly, points[-1][0], label, points[-1][1])
    return '<svg class="pf-ch %s" viewBox="0 0 %d %d" role="img" aria-label="Trend from %s to %s 2026, from %.1f to %.1f">%s%s<path d="%s" class="ln"></path>%s%s%s</svg>' % (
        'm' if mob else 'd', w, h, points[0][0], points[-1][0], points[0][1], points[-1][1], grid, th, path, dots, xl, tipb)
def chart(points=TREND, h=220, thr=90, label='VPS'):
    table = '<details class="pf-tv"><summary>Show as a table</summary><table class="ra-tb"><tbody>%s</tbody></table></details>' % ''.join('<tr><th scope="row">%s 2026</th><td>%.1f</td></tr>' % (m, v) for m, v in points)
    return '<div class="pf-cw">%s%s</div>%s' % (_svg(points, h, 760, thr, label, 1, False), _svg(points, 230, 360, thr, label, 2, True), table)
HISTORY = phead('hi', 'Performance history', 'Track your growth over time.', ghost('Compare periods', 'PER-004c-Compare.dc.html', 'sm')) + '''
<div class="ra-st pf-hk ob-in2"><div><small>Latest verified VPS</small><b class="ok">90.0</b></div><div><small>Change over the range</small><b>+10.8</b></div><div><small>Published snapshots</small><b>7</b></div><div><small>Cases this month</small><b>8</b></div></div>
<section class="ds-card vd-card ob-in3"><div class="vd-ch"><h3>Overall VPS trend</h3><span class="vd-k">Monthly snapshots %s</span></div>%s</section>
<div class="vd-two ob-in4">%s%s</div>''' % (tip('Each point is a published snapshot of the rolling 12-month VPS, not an average of that month’s cases.'), chart(),
    card('Career milestones', '<ol class="as-tl mv-tl">%s</ol><p class="as-fn">%sReaching a VPS threshold isn’t a promotion on its own. Lower scores never reverse a rank.</p>' % (''.join('<li class="d"><i>%s</i><span>%s</span><small>%s</small></li>' % (ck(10), t, d) for t, d in [
        ('Advanced to Principal Validator', 'Nov 2026'), ('Principal VPS threshold reached (90.0)', 'Nov 2026'), ('Advanced to Senior Validator', 'Jul 2026')]), ic('help', 13))),
    card('Recent snapshots', '<ul class="pf-au">%s</ul><a class="ds-link sm" href="PER-004d-ChangeLog.dc.html">Score change log</a>' % ''.join('<li><a href="%s"><div><span class="vd-k">%s</span><b>%s</b></div>%s<b class="pf-as">%s</b>%s</a></li>' % (h, a, b, t, v, ic('chev', 16)) for a, b, t, v, h in [
        ('Nov 2026', 'Verified snapshot', tagv('Verified', 'green'), '90.0', 'PER-004d-ChangeLog.dc.html'), ('Oct 2026', 'Verified snapshot', tagv('Verified', 'green'), '88.6', 'PER-004b-Snapshot.dc.html'), ('Sep 2026', 'Verified snapshot', tagv('Verified', 'green'), '87.2', 'PER-004c-Compare.dc.html')])))
SNAP = back('PER-004-History.dc.html', 'Performance history') + head('October 2026', 'Historical VPS snapshot', 'Verified and finalised · policy VPS v1.0 · cutoff 31 Oct 2026', tagv('Verified', 'green')) + '''
<div class="mv-dg ob-in2">%s%s</div>%s''' % (
    card('Dimension scores at cutoff', '<table class="ra-tb pf-sc"><tbody>%s</tbody><tfoot><tr><th scope="row">VPS</th><td></td><td><b>88.55 → 88.6</b></td></tr></tfoot></table>' % ''.join('<tr><th scope="row">%s</th><td>%s</td><td>%s</td></tr>' % r for r in [
        ('Review Accuracy', '89', '31.15'), ('Evidence &amp; Feedback', '84', '21.00'), ('Timeliness', '94', '18.80'), ('Conduct', '88', '8.80'), ('Standards', '88', '8.80')])),
    card('Why it changed', '<p class="as-p"><b>+1.4 points from September.</b> Better evidence quality (+2) and timeliness (+2) raised the published VPS.</p>' + kv([('Scoring window', 'Rolling 12 months to 31 Oct'), ('Calculated', '1 Nov 2026, 02:00'), ('Published', '1 Nov 2026, 06:00')])),
    '<div class="ws-acts ob-in3">%s</div>' % btn('View score change evidence', 'PER-004d-ChangeLog.dc.html'))
COMPARE = back('PER-004-History.dc.html', 'Performance history') + head('History', 'Compare periods', 'Two published snapshots side by side.', '') + '''
<div class="mv-fl ob-in2"><span class="ra-sel mv-sel">Period A · September 2026%s</span><span class="ra-sel mv-sel">Period B · October 2026%s</span></div>
<section class="ds-card vd-card ob-in2"><div class="vd-ch"><h3>September → October</h3><span class="vd-k">Same policy, VPS v1.0 %s</span></div><table class="ra-tb pf-cmp pf-t"><thead><tr><th>Dimension</th><th>September</th><th>October</th><th>Change</th></tr></thead><tbody>%s</tbody><tfoot><tr><th scope="row">VPS</th><td>87.2</td><td>88.6</td><td><b class="up">+1.4</b></td></tr></tfoot></table></section>
''' % (
    ic('chev', 14), ic('chev', 14), tip('Both periods use the same scoring policy, so the change reflects performance and evidence. If the policy changes between periods, we say so here.'), ''.join('<tr><th scope="row">%s</th><td>%s</td><td>%s</td><td><b class="%s">%s</b></td></tr>' % (n, a, b, 'up' if d.startswith('+') and d != '+0' else '', d) for n, a, b, d in [
        ('Review Accuracy', '88', '89', '+1'), ('Evidence &amp; Feedback', '82', '84', '+2'), ('Timeliness', '92', '94', '+2'), ('Professional Conduct', '88', '88', '0'), ('Standards', '87', '88', '+1')]))
LOG = back('PER-004-History.dc.html', 'Performance history') + head('History', 'Score change log', 'Why your score changed and which evidence was used.', ghost('Report an incorrect record', 'PER-006b-NewRequest.dc.html', 'sm')) + '''
<section class="ds-card ob-in2 as-lt"><table class="ra-tb pf-t"><thead><tr><th>Date</th><th>Cause</th><th>Detail</th><th>Type</th><th>VPS</th></tr></thead><tbody>%s</tbody></table></section>
<p class="as-fn ob-in3">%sPublished snapshots are never overwritten. A correction creates a new revision linked to the original.</p>''' % (
    ''.join('<tr><th scope="row">%s</th><td><b>%s</b></td><td>%s</td><td>%s</td><td><b>%s</b></td></tr>' % (d, c, x, '<a class="ds-link sm" href="PER-004e-Corrected.dc.html">Correction</a>' if t == 'c' else '<span class="pf-rt">Routine</span>', v) for d, c, x, v, t in [
        ('20 Nov 2026', 'New verified evaluation', 'Quality audit VAL-2026-0148 · Review Accuracy', '89.6 → 90.0', 'r'), ('13 Nov 2026', 'Evidence correction', 'Creator wait excluded · PRD-2026-0038 · Timeliness', '89.1 → 89.6', 'c'),
        ('8 Nov 2026', 'New verified evaluation', 'Quality audit VAL-2026-0132 · Review Accuracy', '88.6 → 89.1', 'r'), ('1 Nov 2026', 'Monthly snapshot', 'October snapshot published', '87.2 → 88.6', 'r'), ('1 Nov 2026', 'Rolling window', '2 evaluations from Oct 2025 left the window', 'Included above', 'r')]), ic('lock', 13))
CORRECTED = back('PER-004d-ChangeLog.dc.html', 'Score change log') + head('Correction · 13 Nov 2026', 'Timeliness record corrected', 'After independent review PRD-2026-0038.', '<span class="ds-tag blue lg">Corrected</span>') + '''
<div class="pf-or ob-in2"><section class="o"><span class="vd-k">Original snapshot · preserved</span><div><small>Timeliness</small><b>92.5</b></div><div><small>VPS</small><b>89.1</b></div><small>SNP-1108 · 8 Nov</small></section><span class="pf-ar">%s</span>
<section class="n"><span class="vd-k">Revised snapshot</span><div><small>Timeliness</small><b>95.0</b></div><div><small>VPS</small><b>89.6</b></div><small>SNP-1113 · 13 Nov</small></section></div>
%s<div class="ws-acts ob-in4">%s</div>''' % (ic('arrowr', 20), card('Why', kv([('Cause', 'A 3-day creator-controlled wait was counted as your delay'), ('Evidence', 'Workflow log VAL-2026-0104 · pause 4–7 Nov'), ('Policy version', 'VPS v1.0'), ('Career check', 'Rechecked · no change')]), '', 'ob-in3'), btn('View the review decision', 'PER-006f-DecisionAmended.dc.html'))
NOHIST = phead('hi', 'Performance history', 'Track your growth over time.') + empty('analytics', 'Your history appears after your first verified VPS', 'We publish a snapshot each month once at least 5 of your cases are quality-evaluated. Activity before that shows as provisional, never as a verified score.', btn('Go to My Validations', 'MV-001-Active.dc.html', 'sm2'))

PS = [('ov', OVERVIEW), ('bd', breakdown()), ('nodata', breakdown('nodata')), ('prov', breakdown('prov')), ('partial', breakdown('partial')), ('dispute', breakdown('dispute')), ('recalc', breakdown('recalc')), ('error', ERROR),
      ('acc', ACCURACY), ('case', case_ev()), ('partup', case_ev(True)), ('audsc', AUDITSC), ('reqc', REQCORR), ('csent', CORRSENT), ('method', METHOD), ('drawer', DRAWER),
      ('hist', HISTORY), ('snap', SNAP), ('cmp', COMPARE), ('log', LOG), ('corr', CORRECTED), ('nohist', NOHIST)]
write('Perf.dc.html', doc('Validator · performance · shared source', BASE, shell('Performance & Feedback', BADGES, states(PS, 'ov'), 'Performance'),
      sjs('p', [k for k, _ in PS], 'ov', {'dispute': 'gy', 'error': 'am', 'nodata': 'gy', 'prov': 'gy', 'partial': 'gy', 'csent': 'gy', 'nohist': 'gy'}), (1440, 1100)))

# ================================================================ feedback + development
FBL = [('Corrective quality finding', '2 Nov 2026', 'Evidence handling outside the secure workspace', 'A required action from the compliance process: complete Confidentiality &amp; Evidence Handling by 5 Dec.', 'VAL-2026-0099 · Standards Compliance via the verified evaluation', '<span class="ds-tag amber">Action required</span>', 'PER-003h-CorrectiveAction.dc.html', False),
       ('Quality audit', '18 Nov 2026', 'Strong subject-accuracy review', 'You correctly identified that loan principal was treated as an expense. Evidence was clear, with one chance to make references more specific.', 'VAL-2026-0148 · affects your VPS', tagv('Verified', 'green'), 'PER-003b-AuditDetail.dc.html', False),
       ('Development feedback', '16 Nov 2026', 'Make recommendations more specific', 'Name the exact lesson, activity or timestamp and the expected correction in each recommendation.', 'VAL-2026-0132 · no VPS impact', '{NEW}', 'PER-003c-DevFeedback.dc.html', True),
       ('Quality audit', '12 Nov 2026', 'Depth of cash-flow coverage review', 'The audit interpretation is under independent review after your record-correction request.', 'VAL-2026-0119 · affects VPS once verified', '<span class="ds-tag line">Under review</span>', 'PER-003i-Overturned.dc.html', False),
       ('Recognition', '8 Nov 2026', 'Excellent case collaboration', 'Your contributions helped the team settle the assessment requirements quickly.', 'VAL-2026-0107 · no VPS impact', tagv('Acknowledged', 'green'), 'PER-003d-Recognition.dc.html', False)]
def inbox(toast=False):
    newtag = tagv('Acknowledged', 'green') if toast else '<span class="ds-tag blue">New</span>'
    return phead('fb', 'Feedback &amp; quality reviews', 'Understand your reviews. Keep improving.') + '''
<div class="mv-fl pf-ff ob-in2"><span class="ra-sel em mv-sel">All categories%s</span><span class="ra-sel em mv-sel">Any status%s</span><span class="ra-sel em mv-sel">Newest first%s</span><span class="pf-wv">What affects your VPS? %s</span></div>
<ul class="pf-fl ob-in2">%s</ul>%s''' % (
        ic('chev', 14), ic('chev', 14), ic('chev', 14), tip('Only verified quality audits affect your VPS. Development feedback, standards advisories and recognition don’t. Case collaboration counts only if formally verified, and a corrective finding only through its scoring evaluation.'),
        ''.join('<li><a class="pf-fi%s" href="%s"><div class="pf-fh"><span class="vd-k">%s · %s</span>%s</div><b>%s</b><p>%s</p><small>%s</small></a></li>' % (' un' if (un and not toast) else '', h, c, d, st.replace('{NEW}', newtag), t, p, m) for c, d, t, p, m, st, h, un in FBL),
        (TOAST % (ck(13), 'Feedback acknowledged. Your right to request a correction is unchanged.')) if toast else '')
def fbhead(ref, h1, kind, pill): return back('PER-003-Inbox.dc.html', 'Feedback') + head('%s · %s' % (kind, ref), h1, '', pill)
AUDIT = fbhead('FB-0148', 'Strong subject-accuracy review', 'Formal quality audit', '<span class="ds-tag green lg">%sVerified · improvement recommended</span>' % ck(12)) + '''
<div class="pf-ce ob-in2"><div class="pf-cm">%s%s%s</div><aside class="pf-side">%s%s</aside></div>
<div class="ws-acts ob-in4">%s%s</div><p class="as-fn">%sAcknowledging means you’ve seen it, not that you agree. You can still request a correction later.</p>''' % (
    card('What you did well', '<ul class="vo-learn as-ul">%s</ul>' % ''.join('<li>%s<span>%s</span></li>' % (ck(11), t) for t in ['Spotted a material accounting error (principal treated as an expense) that affects learners’ profit calculations.', 'Linked the finding to the exact video timestamp and quiz item.', 'The severity matched the rubric.'])),
    card('What could improve', '<p class="as-p">Recommendations named the lesson but not the marking criterion to change, so the creator needed a follow-up question to act.</p><span class="ds-tag line">Standard: Evidence &amp; Feedback 2.3 · actionability</span>'),
    card('Recommended next steps', '<ul class="ws-nx">%s</ul>' % ''.join('<li>%s<span>%s</span></li>' % (ic('arrowr', 11), t) for t in ['For each correction, name the lesson, item and the expected change.', 'Try “Writing Evidence-Based Validation Feedback”.']), '<a class="ds-link sm" href="PER-005b-Activity.dc.html">Open activity</a>'),
    card('Score impact', '<div class="mv-sc">%s<div><b>Affects your VPS</b><small>Review Accuracy · Evidence &amp; Feedback</small></div></div><a class="ds-link sm" href="PER-002A-b-CaseEvidence.dc.html">Inspect scoring evidence</a>' % ring(92, '92.25', 'case score', 'pfb', 96, True)),
    card('Details', kv([('Case', 'VAL-2026-0148'), ('Evaluated', '18 Nov 2026'), ('Evaluator', 'Authorized Quality Reviewer')])),
    ghost('Request clarification', 'PER-003f-Clarify.dc.html', 'sm'), btn('Acknowledge', 'PER-003e-Acknowledged.dc.html'), ic('help', 13))
DEVFB = fbhead('FB-0132', 'Make recommendations more specific', 'Development feedback', '<span class="ds-tag line lg">No VPS impact</span>') + '''
<div class="pf-ce ob-in2"><div class="pf-cm">%s%s</div><aside class="pf-side">%s</aside></div><div class="ws-acts ob-in4">%s</div>''' % (
    card('Feedback', '<p class="as-p">Your review is constructive and well organised. In three of your seven findings the recommendation said what was wrong but not what “good” would look like.</p><div class="vc-cmp pf-cmp2"><div class="b"><span class="vd-k">Instead of</span><p>“The savings example is unclear.”</p></div><div class="g"><span class="vd-k">Try</span><p>“Replace the single savings example in Lesson 2 (03:40) with a table showing monthly contributions toward three goals.”</p></div></div>'),
    card('Suggested next steps', '<ul class="ws-nx">%s</ul>' % ''.join('<li>%s<span>%s</span></li>' % (ic('arrowr', 11), t) for t in ['Use the pattern: location → issue → expected correction.', 'Optional: “Writing Evidence-Based Validation Feedback” (30 min).'])),
    card('Details', kv([('From', 'Quality Coaching Team'), ('Date', '16 November 2026'), ('Case', 'VAL-2026-0132'), ('VPS impact', 'None · coaching only')])), btn('Acknowledge', 'PER-003e-Acknowledged.dc.html'))
RECOG = fbhead('FB-0107', 'Excellent case collaboration', 'Recognition', tagv('Acknowledged', 'green')) + '''
<section class="ds-card pf-rq ob-in2"><img class="ws-av" src="%s" alt=""><div><p>“Your quick written summary of the Assessment and Educational positions on the final assessment let the team agree in one discussion instead of three. Clear, fair and well referenced. Thank you.”</p><small>Grace Bello · Case Lead · Educational · 8 November 2026</small></div></section>
%s<div class="ws-acts ob-in4">%s</div>''' % (F1, card('Details', kv([('Case', 'VAL-2026-0107 · Retail Pricing Basics'), ('VPS impact', 'None · no automatic bonus')]), '', 'ob-in3'), btn('Back to feedback', 'PER-003-Inbox.dc.html'))
CLARIFY = AUDIT + wdlg('Request clarification', '<p class="as-p">About: What could improve · actionability</p><label class="ws-fl2"><span>Your question</span><textarea class="ds-in ws-fd" rows="3">Could you give an example of the marking-criterion reference you expected? The quiz has no written rubric, only a key.</textarea></label><p class="as-fn">%sClarification doesn’t reopen or change the audit. If you think there’s an error, request a record correction instead.</p>' % ic('help', 13),
    ghost('Cancel', 'PER-003b-AuditDetail.dc.html', 'sm') + btn('Send question', 'PER-003g-ClarifyThread.dc.html', 'sm2'), 'PER-003b-AuditDetail.dc.html')
THREAD = fbhead('FB-0148', 'Clarification answered', 'Formal quality audit', tagv('Answered', 'green')) + '''
<section class="ds-card vd-card ob-in2 pf-th"><div class="ws-ms">%s%s</div><label class="ws-fl2"><span>Reply <small>Optional</small></span><textarea class="ds-in ws-fd" rows="2">Thanks, that’s clear.</textarea></label><div class="ws-da">%s</div></section>''' % (
    '<div class="ws-m me"><img class="ws-av" src="%s" alt=""><div><small><b>Ada Ononuju</b> · you · 21 Nov · 22:54</small><p>Could you give an example of the marking-criterion reference you expected? The quiz has no written rubric, only a key.</p></div></div>' % ME,
    '<div class="ws-m"><span class="ws-av cr">QR</span><div><small><b>Quality Review Team</b> · feedback owner · 22 Nov · 10:12</small><p>Good question. Where there’s only an answer key, cite the item and the key value, for example “Quiz 4 item 3: key says C (expense $1,250); should be B ($250 interest only).” That makes the change unambiguous for the creator.</p></div></div>',
    btn('Send reply', 'PER-003-Inbox.dc.html', 'sm2'))
CORRECTIVE = fbhead('FB-0099', 'Evidence handling outside the secure workspace', 'Corrective quality finding', '<span class="ds-tag amber lg">Corrective action required</span>') + '''
%s<div class="pf-ce ob-in2"><div class="pf-cm">%s%s</div><aside class="pf-side">%s</aside></div><div class="ws-acts ob-in4">%s</div>''' % (
    ban('am', 'warn', '<b>This is a required action, not a suggestion.</b> It came through the authorized compliance process. Your assignments and authorizations aren’t restricted by it.'),
    card('What was found', '<p class="as-p">A screenshot containing creator assessment answers was attached to a case discussion visible to a co-validator without assessment access.</p><span class="ds-tag line">Standard: Confidentiality 4.2</span>'),
    card('Required action', kv([('Action', 'Complete “Confidentiality &amp; Evidence Handling” and its check'), ('Deadline', '5 Dec 2026'), ('Completion', 'Module · knowledge check · signed acknowledgement')])),
    card('Details', kv([('Case', 'VAL-2026-0099 · Payroll Basics'), ('Issued by', 'Credalio Quality &amp; Compliance'), ('Date', '2 November 2026'), ('VPS impact', 'Standards Compliance, via the verified evaluation only')])),
    btn('Go to required action', 'PER-005g-Corrective.dc.html'))
OVERTURN = out(emb('cb', ic('check', 28)), '<span class="ds-tag blue lg">Audit overturned</span>', 'Your finding is supported',
    'An independent reviewer overturned the audit of VAL-2026-0119. It no longer counts toward your VPS; the original and revised records are both kept.',
    '<div class="pf-or sm"><section class="o"><small>Original · 12 Nov</small><p>The finding that cash-flow coverage was too shallow was not supported.</p></section><span class="pf-ar">%s</span><section class="n"><small>Independent review · PRD-2026-0042</small><p>The auditor used the Foundation-level rubric. At Intermediate level your finding is supported.</p></section></div>' % ic('arrowr', 18) +
    kv([('Review Accuracy', '90.1 → 90.6 · now 17 evaluations'), ('VPS', '90.0 → 90.2'), ('Snapshot', 'Revised')]),
    btn('View decision', 'PER-006f-DecisionAmended.dc.html'), '<a href="PER-004d-ChangeLog.dc.html">View history</a>')
FBEMPTY = phead('fb', 'Feedback &amp; quality reviews', 'Understand your reviews. Keep improving.') + empty('chat', 'Your feedback and quality reviews will appear here', 'After you complete cases, quality reviewers and co-validators can leave feedback. Only verified formal audits can affect your VPS.', btn('Go to My Validations', 'MV-001-Active.dc.html', 'sm2'))

ACTS = [('Performance improvement', 'Writing Evidence-Based Validation Feedback', 'Support findings with precise course references and actionable recommendations.', 'Evidence &amp; Feedback Quality · 30 min', '<span class="ds-tag blue"><i class="vd-pul"></i>2 of 5</span>', 'PER-005b-Activity.dc.html'),
        ('Role competency', 'Assessment Alignment &amp; Learning Outcomes', 'Spot alignment gaps between outcomes, activities and assessments.', 'Review Accuracy &amp; Quality · 45 min', '<span class="ds-tag line">Recommended</span>', 'PER-005c-Recommended.dc.html'),
        ('Standards refresher', 'Validation Standards Refresher', 'The latest Credalio standards and a short knowledge check.', 'Standards Compliance · 20 min', '<span class="ds-tag line">Optional</span>', '#')]
def dev(revision=False):
    return phead('dv', 'Improvement &amp; development', 'Build your skills. Strengthen your impact.', ghost('View progress', 'PER-005h-Progress.dc.html', 'sm')) + '''
<section class="ds-card mv-due pf-req ob-in2">%s<div><b>Confidentiality &amp; Evidence Handling</b><small>Required corrective action · Standards Compliance · 35 min · due 5 Dec</small></div>%s</section>
<div class="pf-al ob-in3">%s</div><p class="as-fn ob-in4">%sOptional activities never affect your VPS, assignments or standing, and you can dismiss them. Finishing training doesn’t add points; later verified evaluations show improvement.</p>''' % (
        chip_ic('lock', 'am'), btn('Continue required action', 'PER-005g-Corrective.dc.html', 'sm2'),
        ''.join('<a class="pf-ac" href="%s"><span class="vd-k">%s</span><b>%s</b><p>%s</p><div><small>%s</small>%s</div></a>' % (h, k, t, d, m, st) for k, t, d, m, st, h in ACTS), ic('help', 13))
PARTS = ['Why evidence matters', 'Anatomy of a strong finding', 'Location → issue → expected correction', 'Practice: rewrite three weak findings', 'Knowledge check']
ACTIVITY = back('PER-005-Development.dc.html', 'Development') + head('Performance improvement · DEV-0211', 'Writing Evidence-Based Validation Feedback', 'Point to the exact lesson, timestamp or item behind each finding, and write recommendations a creator can act on without asking.', '<span class="ds-tag blue lg"><i class="vd-pul"></i>In progress</span>') + '''
<div class="pf-ce ob-in2"><div class="pf-cm">%s</div><aside class="pf-side">%s</aside></div><div class="ws-acts ob-in4">%s</div>''' % (
    card('Progress', '<ol class="as-tl mv-tl">%s</ol>' % ''.join('<li class="%s"><i>%s</i><span>%s</span><small>%s</small></li>' % ('d' if i < 2 else ('n' if i == 2 else ''), ck(10) if i < 2 else '', p, 'Done' if i < 2 else ('Next' if i == 2 else '')) for i, p in enumerate(PARTS)), '<span class="vd-k">2 of 5 · saved 20 Nov</span>'),
    card('About', kv([('Dimension', 'Evidence &amp; Feedback Quality'), ('Source', 'Quality audit FB-0148 (verified)'), ('Duration', '30 minutes'), ('Verification', 'Completion + knowledge check'), ('Mandatory', 'No')])),
    btn('Continue learning', 'PER-005e-SubmitEvidence.dc.html'))
RECOMMEND = back('PER-005-Development.dc.html', 'Development') + head('Role competency · DEV-0187', 'Assessment Alignment &amp; Learning Outcomes', 'Recommended from a pattern across three verified audits.', '<span class="ds-tag line lg">Recommended · optional</span>') + '''
<div class="pf-ce ob-in2"><div class="pf-cm">%s%s</div><aside class="pf-side">%s</aside></div><div class="ws-acts ob-in4">%s%s</div>''' % (
    card('Why this was recommended', '<p class="as-p">In three recent audits your subject findings were accurate, but you didn’t flag where an assessment tested something the lesson never taught. This helps you spot those gaps.</p>'),
    card('Completion requirements', '<ul class="vo-learn as-ul">%s</ul>' % ''.join('<li>%s<span>%s</span></li>' % (ck(11), t) for t in ['4 short lessons', 'A practical exercise: review a sample course’s alignment and submit your findings', 'A reviewer scores the exercise against a rubric; you can’t self-approve'])),
    card('About', kv([('Duration', '45 minutes'), ('Verification', 'Practical exercise · reviewer rubric'), ('Mandatory', 'No')])), ghost('Dismiss', 'PER-005d-Dismiss.dc.html', 'sm'), btn('Start learning', 'PER-005b-Activity.dc.html'))
DISMISS = RECOMMEND + dlg(ic('x', 22), 'gy', 'Dismiss this recommendation?', '“Assessment Alignment &amp; Learning Outcomes” moves to your history. Dismissing an optional activity has no effect on your VPS, assignments or career progression.',
    ghost('Keep it', 'PER-005c-Recommended.dc.html', 'sm') + btn('Dismiss', 'PER-005-Development.dc.html', 'sm2'), '<label class="ws-fl2 cal-cr"><span>Reason <small>Optional</small></span><span class="ra-sel">I already have this skill%s</span></label>' % ic('chev', 14), 'PER-005c-Recommended.dc.html')
def submit_ev(revise=False):
    f1 = 'Lesson 5 (04:10): the cash-flow example uses one month, so learners can’t see the gap between invoicing and payment. Replace it with a three-month table showing invoice dates, payment dates and the resulting cash shortfall.'
    rev = '<div class="as-nb am pf-rv">%s<span><b>Revision needed on finding 2.</b> The location is clear, but the expected correction isn’t specific. Say what the corrected example should show.</span></div>' % ic('help', 15) if revise else ''
    f2 = ('<label class="ws-fl2"><span>Rewritten finding 2 <em class="pf-rvt">Revise</em></span><textarea class="ds-in ws-fd pf-er" rows="2">Lesson 6 quiz item 4 marks “depreciation is a cash outflow” as correct. Change the key.</textarea></label>' if revise else
          '<label class="ws-fl2"><span>Rewritten finding 2</span><textarea class="ds-in ws-fd" rows="2">Lesson 6 quiz item 4 (02:15): the key marks “depreciation is a cash outflow” as correct. Change the key to “false” and add one line explaining that depreciation is a non-cash expense.</textarea></label>') + \
         '<label class="ws-fl2"><span>Rewritten finding 3</span><textarea class="ds-in ws-fd" rows="2" placeholder="Location → issue → expected correction"></textarea></label>'
    return back('PER-005b-Activity.dc.html', 'Activity') + head('Writing Evidence-Based Validation Feedback · part 4 of 5', 'Submit your practice', 'Rewrite three weak findings using location → issue → expected correction.', '<span class="ds-tag amber lg">Needs revision</span>' if revise else '') + '''
<div class="pf-ce ob-in2"><div class="pf-cm"><section class="ds-card vd-card"><div class="vd-ch"><h3>Your findings</h3><span class="vd-k">2 of 3 written</span></div>%s<label class="ws-fl2"><span>Rewritten finding 1</span><textarea class="ds-in ws-fd" rows="3">%s</textarea></label>%s
<span class="vd-k pf-or2">Or reuse an existing record</span><span class="ra-sel">Finding F-0148-03 · VAL-2026-0148 (verified)%s</span></section></div><aside class="pf-side">%s</aside></div>
<div class="ws-acts ob-in4">%s%s</div>''' % (rev, f1, f2, ic('chev', 14), card('Verification', kv([('Step', 'Practice · 4 of 5'), ('Checked by', 'Automatic for lessons; practice by rubric')]) + ('' if not revise else kv([('Reviewed', '24 Nov 2026'), ('Outcome', 'Needs revision')]))),
        ghost('Save draft', '#', 'sm'), btn('Resubmit' if revise else 'Submit for verification', 'PER-005f-Pending.dc.html'))
PENDING = out(emb('gy', ic('clock', 28)), '<span class="ds-tag line lg"><i class="vd-pul gy"></i>Verification pending</span>', 'Practice submitted', 'A reviewer checks your rewritten findings against the rubric, usually within 3 business days.',
              '<ol class="as-tl">%s</ol>' % ''.join('<li class="%s"><i>%s</i><span>%s</span><small>%s</small></li>' % (s, ck(10) if s == 'd' else '', t, d) for t, d, s in [('Lessons 1–3', 'Done', 'd'), ('Practice submitted', '21 Nov', 'd'), ('Reviewer assessment', 'Pending', 'n'), ('Knowledge check', 'Unlocks after review', '')]),
              btn('Back to development', 'PER-005-Development.dc.html'), '')
CORRECT5 = back('PER-005-Development.dc.html', 'Development') + head('Required corrective action · CA-0099', 'Confidentiality &amp; Evidence Handling', 'From compliance review CR-0099 · Confidentiality 4.2', '<span class="ds-tag amber lg">Required · in progress</span>') + '''
%s<div class="pf-ce ob-in2"><div class="pf-cm">%s</div><aside class="pf-side">%s</aside></div><div class="ws-acts ob-in4">%s%s</div>''' % (
    ban('gy', 'help', '<b>Required.</b> It came from an authorized compliance process. Any restriction on assignments would need a separate authorized decision; none applies.'),
    card('Steps', '<ol class="as-tl mv-tl">%s</ol>' % ''.join('<li class="%s"><i>%s</i><span>%s</span><small>%s</small></li>' % (s, ck(10) if s == 'd' else '', t, d) for t, d, s in [
        ('Complete the 4-part module', '1 of 4 parts done', 'n'), ('Pass the knowledge check (pass mark 80/100)', 'Locked', ''), ('Sign the evidence-handling acknowledgement', 'Locked', '')]), '<span class="vd-k">Due 5 Dec 2026</span>'),
    card('About', kv([('Verified by', 'The action’s completion criteria'), ('History', 'Completing it doesn’t erase the original finding')]) + '<div class="mv-ln"><a class="ds-link sm" href="PER-003h-CorrectiveAction.dc.html">View the finding</a><a class="ds-link sm" href="PER-006b-NewRequest.dc.html">Dispute this action</a></div>'),
    ghost('Save and exit', 'PER-005-Development.dc.html', 'sm'), btn('Continue the module', 'PER-005b-Activity.dc.html'))
PROG = [('Jun', 79.0), ('Jul', 80.0), ('Aug', 81.0), ('Sep', 82.0), ('Oct', 84.0), ('Nov', 86.0)]
PROGRESS = back('PER-005-Development.dc.html', 'Development') + head('Development', 'Development progress', 'Evidence &amp; Feedback Quality across verified snapshots.', '') + '''
<div class="ra-st pf-hk ob-in2"><div><small>Previous verified · Jun</small><b>79</b></div><div><small>Latest verified · Nov</small><b class="ok">86</b></div><div><small>Change</small><b>+7 pts</b></div><div><small>Activities done</small><b>2</b></div></div>
<section class="ds-card vd-card ob-in3"><div class="vd-ch"><h3>Evidence &amp; Feedback Quality</h3><span class="vd-k">Verified snapshots %s</span></div>%s</section>
%s''' % (tip('Improvement is measured through later verified evaluations, not by awarding points for finishing training. We don’t claim an activity caused the change.'),
         chart(PROG, 200, None, 'Score'),
         card('Completed activities', '<ol class="as-tl mv-tl">%s</ol>' % ''.join('<li class="d"><i>%s</i><span>%s</span><small>%s</small></li>' % (ck(10), a, b) for a, b in [('Writing clear recommendations', '30 Oct · automatic verification'), ('Peer feedback workshop', '12 Sep · reviewer verified')]), '<a class="ds-link sm" href="PER-004-History.dc.html">Performance history</a>', 'ob-in4'))
DEVEMPTY = phead('dv', 'Improvement &amp; development', 'Build your skills. Strengthen your impact.') + empty('path', 'No recommendations yet', 'Recommendations appear as verified performance evidence becomes available. You can still browse optional development.', btn('Browse activities', '#', 'sm2'))
FS = [('inbox', inbox()), ('audit', AUDIT), ('devfb', DEVFB), ('recog', RECOG), ('ack', inbox(True)), ('clar', CLARIFY), ('thread', THREAD), ('corr', CORRECTIVE), ('over', OVERTURN), ('fbempty', FBEMPTY),
      ('dev', dev()), ('act', ACTIVITY), ('rec', RECOMMEND), ('dismiss', DISMISS), ('subev', submit_ev()), ('pend', PENDING), ('corr5', CORRECT5), ('prog', PROGRESS), ('rev', submit_ev(True)), ('devempty', DEVEMPTY)]
write('PerfFb.dc.html', doc('Validator · feedback and development · shared source', BASE, shell('Performance & Feedback', BADGES, states(FS, 'inbox'), 'Performance'),
      sjs('f', [k for k, _ in FS], 'inbox', {'corr': 'am', 'corr5': 'am', 'rev': 'am', 'pend': 'gy', 'fbempty': 'gy', 'devempty': 'gy'}), (1440, 1100)))

# ================================================================ reviews & disputes
REQS = [('PRD-2026-0042', '18 Nov 2026', 'Quality evaluation evidence', 'Quality evaluation · VAL-2026-0119', 'Possible Review Accuracy adjustment', '<span class="ds-tag line"><i class="vd-pul gy"></i>Under review</span>', 'PER-006d-UnderReview.dc.html'),
        ('PRD-2026-0038', '10 Nov 2026', 'Incorrect deadline calculation', 'Timeliness record · VAL-2026-0104', 'Timeliness score recalculated', tagv('Amended', 'green'), 'PER-006f-DecisionAmended.dc.html'),
        ('PRD-2026-0031', '2 Nov 2026', 'Evidence attribution review', 'Evidence accuracy · VAL-2026-0091', 'No scoring change', '<span class="ds-tag line">No change</span>', 'PER-006g-Upheld.dc.html')]
REQUESTS = phead('rv', 'Reviews &amp; disputes', 'Review records. Track decisions. Protect accuracy.', btn('Request review', 'PER-006b-NewRequest.dc.html', 'sm2')) + '''
<div class="ra-st pf-hk ob-in2"><div><small>Total requests</small><b>3</b></div><div><small>Active reviews</small><b>1</b></div><div><small>Records amended</small><b class="ok">1</b></div><div><small>Your VPS</small><b>90.0</b></div></div>
<section class="ds-card ob-in3 as-lt"><table class="ra-tb pf-t"><thead><tr><th>Request</th><th>About</th><th>Outcome</th><th>Status</th><th><span class="ra-sr">Open</span></th></tr></thead><tbody>%s</tbody></table></section>
<p class="as-fn ob-in4">%sAsking for a review never lowers your VPS, pauses assignments or blocks promotion. Just want an explanation? <a class="ds-link sm" href="PER-003f-Clarify.dc.html">Request clarification</a> instead.</p>''' % (
    ''.join('<tr><th scope="row"><span class="vd-k">%s · %s</span><b>%s</b></th><td>%s</td><td>%s</td><td>%s</td><td><a class="as-go" href="%s" aria-label="Open %s">%s</a></td></tr>' % (r, d, t, a, o, st, h, r, ic('chev', 16)) for r, d, t, a, o, st, h in REQS), ic('help', 13))
KINDS = ['Quality evaluation', 'Evidence accuracy', 'Scoring calculation', 'Timeliness record', 'Professional conduct finding', 'Feedback record', 'Historical VPS record', 'Development verification', 'Career eligibility']
NEWREQ = back('PER-006-Requests.dc.html', 'My requests') + '''<div class="as-dc"><div class="as-dm"><div class="ob-in"><span class="vd-k">Reviews &amp; disputes</span><h1 class="vd-h1">Request a review</h1><p class="vd-sub">Link your request to a specific record. Reviewers correct the evidence; they don’t just add or remove points.</p></div>
<section class="ds-card vd-card ob-in2"><div class="as-sh"><i>1</i><div><h3>What kind of record?</h3></div></div><div class="ws-chips pf-kd">%s</div></section>
<section class="ds-card vd-card ob-in2"><div class="as-sh"><i>2</i><div><h3>Which record?</h3></div></div><span class="ra-sel">VAL-2026-0112 · Timeliness · deadline 14 Nov counted as missed%s</span><p class="as-nb ok pf-ck">%s<span>Checked: this record is yours and has no active review.</span></p></section>
<section class="ds-card vd-card ob-in3"><div class="as-sh"><i>3</i><div><h3>Explain</h3></div></div><label class="ws-fl2"><span>What’s wrong?</span><textarea class="ds-in ws-fd" rows="3">The creator didn’t upload the corrected Lesson 3 until 16 Nov. My review was due 2 days after the upload, and I submitted on 17 Nov. The creator wait should be excluded.</textarea></label>
<label class="ws-fl2"><span>Supporting references <small>Optional</small></span><input class="ds-in" value="Case discussion 14 Nov 10:22 · workflow event “Awaiting creator”"></label></section></div>
<div class="as-mb"><span class="as-nb as-mn">Timeliness record · VAL-2026-0112</span><a class="ds-btn" href="PER-006c-Submitted.dc.html"><span>Submit request</span><span class="ob-arrow">%s</span></a></div><aside class="ds-card as-sum ob-in2"><span class="vd-k">Your request</span><b class="as-ct">Timeliness record · VAL-2026-0112</b>%s%s<p class="as-fn">%sSubmit within 30 days of a verified evaluation. You can ask once more for new evidence.</p></aside></div>''' % (
    ''.join('<a class="ds-chip%s" href="#">%s</a>' % (' on' if k == 'Timeliness record' else '', k) for k in KINDS), ic('chev', 14), ck(12),
    ARROW, kv([('Decided by', 'An independent reviewer'), ('Target', '10 business days'), ('Your VPS', 'Unchanged while under review')]), btn('Submit request', 'PER-006c-Submitted.dc.html'), ic('help', 13))
REQSENT = out(emb('gy', ic('send', 28)), '<span class="ds-tag line lg"><i class="vd-pul gy"></i>Checking request</span>', 'Review request received',
              'We’re checking your request. An independent reviewer with no conflict of interest will be assigned.',
              kv([('Request', 'PRD-2026-0044'), ('Record', 'VAL-2026-0112 · Timeliness'), ('Your VPS', 'Unchanged while under review')]), btn('My requests', 'PER-006-Requests.dc.html'), '')
TL6 = [('Submitted · linked to audit FB-0119', '18 Nov', 'd'), ('Checked · ownership and duplicates', '18 Nov', 'd'), ('Independent reviewer assigned · not the original auditor', '19 Nov', 'd'), ('Evidence review in progress', 'Now', 'n'), ('Decision issued', '', ''), ('Records updated and VPS recalculated if needed', '', '')]
def under(resp=False):
    reply = '''%s<section class="ds-card vd-card ob-in2"><div class="vd-ch"><h3>The reviewer asked</h3><span class="vd-k">22 Nov · 09:40</span></div><p class="as-p">Please point to where the course states its Intermediate level, and which validation standard sets the depth expectation you applied.</p>
<label class="ws-fl2"><span>Your response</span><textarea class="ds-in ws-fd" rows="3">The course brief (Overview, “Level: Intermediate”) and Validation Standard SMV-2.4 “Depth appropriate to stated level”. Screenshot of the brief attached.</textarea></label><span class="pf-file">%scourse_brief_level.png · 180 KB</span><div class="ws-da">%s</div></section>''' % (
        ban('am', 'warn', '<b>Your response is needed by 27 Nov.</b> If you don’t respond, the review continues with the evidence it has.'), ck(11), btn('Send response', 'PER-006d-UnderReview.dc.html', 'sm2')) if resp else ''
    return back('PER-006-Requests.dc.html', 'My requests') + head('PRD-2026-0042 · quality evaluation · VAL-2026-0119', 'Quality evaluation evidence', 'Review Accuracy &amp; Quality', '<span class="ds-tag amber lg">Your response needed</span>' if resp else '<span class="ds-tag line lg"><i class="vd-pul gy"></i>Under review</span>') + reply + '''
<div class="pf-ce ob-in3"><div class="pf-cm">%s%s</div><aside class="pf-side">%s%s</aside></div>''' % (
        card('Timeline', '<ol class="as-tl mv-tl">%s</ol>' % ''.join('<li class="%s"><i>%s</i><span>%s</span><small>%s</small></li>' % (s, ck(10) if s == 'd' else '', t, d) for t, d, s in TL6)),
        card('Your submission', '<p class="as-p">The auditor applied the Foundation-level depth rubric, but the course is Intermediate. At Intermediate level, the missing three-month cash-flow forecast is a material gap.</p>'),
        card('Score and career impact', kv([('Current VPS', '90.0 · under review'), ('Disputed dimension', 'Review Accuracy'), ('Rank', 'Principal · unchanged')]) + '<p class="as-fn">%sYour last verified score stays visible. Filing doesn’t reduce it.</p>' % ic('help', 13)),
        card('Reviewer', kv([('Reviewer', 'Authorized Quality Reviewer · SMV Finance'), ('Assigned', '19 Nov 2026'), ('Target decision', '2 Dec 2026')])))
AMENDED = out(emb('', TICK, True), '<span class="ds-tag green lg">%sResolved · record amended</span>' % ck(12), 'Your timeliness record was corrected',
    'PRD-2026-0038. The calculation included 4–7 Nov, when the case was waiting on the creator. That wait is now excluded and your VPS was recalculated.',
    '<div class="pf-or sm"><section class="o"><small>Timeliness · before</small><b>92.5</b></section><span class="pf-ar">%s</span><section class="n"><small>Timeliness · after</small><b>95.0</b></section></div>' % ic('arrowr', 18) +
    kv([('Decision', '13 Nov 2026'), ('VPS', '89.1 → 89.6'), ('Snapshots', 'SNP-1108 → SNP-1113'), ('Career eligibility check', 'No change')]),
    btn('Back to my requests', 'PER-006-Requests.dc.html'), '<a href="PER-004e-Corrected.dc.html">See the corrected snapshot</a>')
UPHELD = out(emb('gy', ic('check', 28)), '<span class="ds-tag line lg">Resolved · no change</span>', 'The original decision stands',
    'PRD-2026-0031. Finding F-0091-02 was submitted from your account on 30 Oct (event log), so the attribution is correct. Your records don’t change.',
    kv([('Score change', 'None'), ('Further reconsideration', 'Once, for procedural error or new evidence')]),
    btn('Back to my requests', 'PER-006-Requests.dc.html'), '<a href="PER-006b-NewRequest.dc.html">Request reconsideration</a>')
CLOSED = out(emb('gy', ic('x', 28)), '<span class="ds-tag line lg">Closed · outside review scope</span>', 'This request was closed',
    'PRD-2026-0045 asked to change the course’s validation outcome. Performance reviews only correct records about your performance; course outcomes follow the case appeal process.',
    kv([('Record', 'Feedback record · VAL-2026-0119'), ('Already under review?', 'Matching requests are linked and closed as “already under review”')]),
    btn('Go to Appeals &amp; Revalidation', '#'), '<a href="PER-006-Requests.dc.html">Back to my requests</a>')
HOLD = back('PER-006-Requests.dc.html', 'My requests') + '<p class="pf-ex">%s<span>Example of another validator’s view: the same screen with different data.</span></p>' % ic('users', 14) + head('PRD-2026-0051 · quality evaluation · VAL-2026-0133', 'Principal advancement on hold', 'An advancement check can wait while a disputed evaluation is reviewed.', '<span class="ds-tag line lg">Advancement on hold</span>') + '''
%s<div class="ra-st pf-hk ob-in3"><div><small>Last verified VPS</small><b>90.2</b></div><div><small>Principal needs</small><b>90</b></div><div><small>Other requirements</small><b class="ok">All met</b></div><div><small>Rank</small><b>Senior</b></div></div>
<p class="as-fn ob-in3">%sWhen the review closes, eligibility is rechecked automatically. If you advance first and a record is later corrected, your rank isn’t reversed automatically. Holds can’t be extended indefinitely.</p><div class="ws-acts ob-in4">%s%s</div>''' % (
    ban('gy', 'clock', '<b>The Principal advancement check is on hold</b> because it depends on the disputed evaluation. Only this decision is held: rank, authorizations and assignments are unchanged.'), ic('help', 13), ghost('View requirements', 'PRO-004b-PrincipalPath.dc.html', 'sm'), btn('Track review', 'PER-006d-UnderReview.dc.html'))
RS = [('list', REQUESTS), ('new', NEWREQ), ('sent', REQSENT), ('under', under()), ('resp', under(True)), ('amended', AMENDED), ('upheld', UPHELD), ('closed', CLOSED), ('hold', HOLD)]
write('PerfRv.dc.html', doc('Validator · reviews and disputes · shared source', BASE.replace('.v-main:has(.ra-scrim){isolation:auto}', '').replace('.vf-main:has(.ra-scrim){isolation:auto}', ''), shell('Performance & Feedback', BADGES, states(RS, 'list'), 'Performance'),
      sjs('r', [k for k, _ in RS], 'list', {'resp': 'am', 'amended': 'ok', 'sent': 'gy', 'closed': 'gy', 'upheld': 'gy', 'hold': 'gy', 'under': 'gy'}), (1440, 1100)))

B = [('PER-001-Overview', 'Performance · overview', 'Perf', {'p': 'ov'}), ('PER-002-Breakdown', 'Performance · breakdown', 'Perf', {'p': 'bd'}),
     ('PER-002A-ReviewAccuracy', 'Dimension · Review Accuracy &amp; Quality', 'Perf', {'p': 'acc'}), ('PER-002A-b-CaseEvidence', 'Case evidence · upheld', 'Perf', {'p': 'case'}),
     ('PER-002A-c-PartiallyUpheld', 'Case evidence · partially upheld', 'Perf', {'p': 'partup'}), ('PER-002A-d-AuditScoring', 'Audit scoring detail', 'Perf', {'p': 'audsc'}),
     ('PER-002A-e-RequestCorrection', 'Request record correction', 'Perf', {'p': 'reqc'}), ('PER-002A-f-CorrectionSent', 'Correction request submitted', 'Perf', {'p': 'csent'}),
     ('PER-002b-Methodology', 'Scoring methodology', 'Perf', {'p': 'method'}), ('PER-002c-Evidence', 'Supporting evidence drawer', 'Perf', {'p': 'drawer'}),
     ('PER-002d-NoData', 'Breakdown · no data yet', 'Perf', {'p': 'nodata'}), ('PER-002e-Provisional', 'Breakdown · provisional', 'Perf', {'p': 'prov'}),
     ('PER-002f-Partial', 'Breakdown · partially evaluated', 'Perf', {'p': 'partial'}), ('PER-002g-UnderDispute', 'Breakdown · under dispute', 'Perf', {'p': 'dispute'}),
     ('PER-002h-Recalculating', 'Breakdown · recalculating', 'Perf', {'p': 'recalc'}), ('PER-002i-Error', 'Breakdown · error', 'Perf', {'p': 'error'}),
     ('PER-003-Inbox', 'Feedback · inbox', 'PerfFb', {'f': 'inbox'}), ('PER-003b-AuditDetail', 'Feedback · quality audit', 'PerfFb', {'f': 'audit'}),
     ('PER-003c-DevFeedback', 'Feedback · development', 'PerfFb', {'f': 'devfb'}), ('PER-003d-Recognition', 'Feedback · recognition', 'PerfFb', {'f': 'recog'}),
     ('PER-003e-Acknowledged', 'Feedback · acknowledged', 'PerfFb', {'f': 'ack'}), ('PER-003f-Clarify', 'Feedback · request clarification', 'PerfFb', {'f': 'clar'}),
     ('PER-003g-ClarifyThread', 'Feedback · clarification answered', 'PerfFb', {'f': 'thread'}), ('PER-003h-CorrectiveAction', 'Feedback · corrective action', 'PerfFb', {'f': 'corr'}),
     ('PER-003i-Overturned', 'Feedback · audit overturned', 'PerfFb', {'f': 'over'}), ('PER-003j-Empty', 'Feedback · empty', 'PerfFb', {'f': 'fbempty'}),
     ('PER-004-History', 'History · trend', 'Perf', {'p': 'hist'}), ('PER-004b-Snapshot', 'History · snapshot', 'Perf', {'p': 'snap'}), ('PER-004c-Compare', 'History · compare periods', 'Perf', {'p': 'cmp'}),
     ('PER-004d-ChangeLog', 'History · score change log', 'Perf', {'p': 'log'}), ('PER-004e-Corrected', 'History · corrected snapshot', 'Perf', {'p': 'corr'}), ('PER-004f-NoHistory', 'History · no history yet', 'Perf', {'p': 'nohist'}),
     ('PER-005-Development', 'Development · activities', 'PerfFb', {'f': 'dev'}), ('PER-005b-Activity', 'Development · activity in progress', 'PerfFb', {'f': 'act'}),
     ('PER-005c-Recommended', 'Development · recommended activity', 'PerfFb', {'f': 'rec'}), ('PER-005d-Dismiss', 'Development · dismiss', 'PerfFb', {'f': 'dismiss'}),
     ('PER-005e-SubmitEvidence', 'Development · submit practice', 'PerfFb', {'f': 'subev'}), ('PER-005f-Pending', 'Development · verification pending', 'PerfFb', {'f': 'pend'}),
     ('PER-005g-Corrective', 'Development · corrective action', 'PerfFb', {'f': 'corr5'}), ('PER-005h-Progress', 'Development · progress', 'PerfFb', {'f': 'prog'}),
     ('PER-005i-NeedsRevision', 'Development · needs revision', 'PerfFb', {'f': 'rev'}), ('PER-005j-Empty', 'Development · empty', 'PerfFb', {'f': 'devempty'}),
     ('PER-006-Requests', 'Reviews &amp; disputes · my requests', 'PerfRv', {'r': 'list'}), ('PER-006b-NewRequest', 'Reviews · request a review', 'PerfRv', {'r': 'new'}),
     ('PER-006c-Submitted', 'Reviews · request received', 'PerfRv', {'r': 'sent'}), ('PER-006d-UnderReview', 'Reviews · under review', 'PerfRv', {'r': 'under'}),
     ('PER-006e-ResponseNeeded', 'Reviews · your response needed', 'PerfRv', {'r': 'resp'}), ('PER-006f-DecisionAmended', 'Reviews · record amended', 'PerfRv', {'r': 'amended'}),
     ('PER-006g-Upheld', 'Reviews · original upheld', 'PerfRv', {'r': 'upheld'}), ('PER-006h-Closed', 'Reviews · closed, outside scope', 'PerfRv', {'r': 'closed'}),
     ('PER-006i-PromotionHold', 'Reviews · advancement on hold', 'PerfRv', {'r': 'hold'})]
H = json.load(open(os.path.join(HERE, 'vb10_h.json'))) if os.path.exists(os.path.join(HERE, 'vb10_h.json')) else {}
for code_, title, target, props in B:
    t = title.replace('&amp;', '&')
    write(code_ + '.dc.html', wrapper(t + ' · Desktop', target, props, 1440, H.get(code_ + '.dc.html', 1100)))
    write(code_ + '-Mobile.dc.html', wrapper(t + ' · Mobile', target, props, 390, H.get(code_ + '-Mobile.dc.html', 1600)))
json.dump([[c, t.replace('&amp;', '&'), p] for c, t, _, p in B], open(os.path.join(HERE, 'vb10_boards.json'), 'w'))
print('ok', len(B), 'boards')
