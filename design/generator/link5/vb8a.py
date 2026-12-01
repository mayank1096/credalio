"""Link 5 · Batch 8a: assignments (ASG-*), Link 5B canvas.

Invites.dc.html     prop i — validator shell: dashboard with a new invitation (ASG-001), Assignment Requests list (ASG-001b)
Assignment.dc.html  prop a (+ role) — focus mode, steps Invitation · Preview · Accept · Team · Workspace:
                    preview overview / outline / responsibilities (smv | ev | av), decline dialog, declined, expired,
                    declaration (not started, incomplete, ready, agreement, conflict disclosed, conflict review),
                    accepted, team ready, withdrawn, meet your team.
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

BASE = (vb4.BASE + open(os.path.join(HERE, 'vb5.css')).read() + open(os.path.join(HERE, 'vb6.css')).read() + open(os.path.join(HERE, 'vb7.css')).read() + open(os.path.join(HERE, 'vb8a.css')).read()
        ).replace('.vf-root:has(.vo-wrap) .vf-main,.vf-root:has(.vo-qwrap) .vf-main{max-width:1240px}', '').replace('.ds-opt.on:not(.ok) .vo-cbx', '.ds-opt.on .vo-cbx').replace('.vl-opts .ds-opt > span:not(.vl-ya)', '.vl-opts .ds-opt > span')
TICK, tagv = vb4.TICK, vb4.tagv
COURSE = 'Financial Management for Small Business Owners'
def emb(tone, icon, conf=False):
    return '<div class="ko-emb ko-v%s" aria-hidden="true">%s<span class="ko-halo"></span><span class="ko-disc">%s</span></div>' % ((' ' + tone) if tone else '', kit.conf() if conf else '', icon)
def out(e, pill, h1, sub, card, cta, links):
    return '<div class="id-out ra-out ob-in">%s%s<h1 class="vd-h1">%s</h1><p class="vd-sub">%s</p><div class="id-oc">%s</div><div class="id-cta">%s</div><p class="id-links">%s</p></div>' % (e, pill, h1, sub, card, cta, links)
def kv(rows): return '<dl class="ra-kv">%s</dl>' % ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % r for r in rows)
def noask(title, *a):
    h = focus(title, *a)
    return h.replace('<sc-if value="{{o_ask}}" hint-placeholder-val="{{ false }}"><div class="v-ov v-ov-ask">%s</div></sc-if>' % v5kit.ASK.replace('{{ctx}}', title), '')

# ================================================================ dashboard + Assignment Requests (shell)
def facts(rows):
    return '<div class="as-f">%s</div>' % ''.join('<div><small>%s</small><b>%s</b></div>' % r for r in rows)
DASH = head('Dashboard', 'Good evening, Ada', 'You have 2 validation invitations waiting for your response.', '<span class="ds-tag amber"><i class="vd-pul am"></i>2 invitations</span>') + '''
<section class="ds-card vd-focus as-inv ob-in2"><div class="as-ih">%s<div><span class="vd-k">New validation assignment</span><h2>%s</h2><small>Business &amp; Finance · Intermediate · case <span class="ws-nw">VAL-2026-0084</span></small></div><span class="ds-tag amber">Action required</span></div>
%s<div class="as-ia"><span class="as-cd">%s<span>Respond within <b>23 hours</b></span>%s</span>%s</div></section>
<div class="vd-two ob-in3"><section class="ds-card vd-card"><div class="vd-ch"><h3>Your validations</h3><a class="ds-link sm" href="#">My Validations</a></div><div class="as-emp">%s<div><b>No active cases yet</b><small>Accepted assignments appear in My Validations.</small></div></div></section>
<section class="ds-card vd-card"><div class="vd-ch"><h3>Readiness</h3>%s</div><ul class="as-rd"><li>%s<span>Identity verified</span></li><li>%s<span>Orientation complete</span></li><li>%s<span>Subject Matter · approved</span></li></ul></section></div>''' % (
    chip_ic('assigned'), COURSE, facts([('Your role', 'Subject Matter Validator'), ('Learning experience', '10 chapters · 50 lessons'), ('Review window', '10 days after the team is ready'), ('Review fee', '₦45,000')]),
    ic('clock', 15), tip('The response window is set by Credalio Operations and can change per case.'), btn('View assignment', 'ASG-002-Overview.dc.html'), chip_ic('layers'),
    tagv('All clear', 'green'), ck(10), ck(10), ck(10))

INV = [('VAL-2026-0084', COURSE, '', 'Subject Matter', '10 ch · 50 lessons', 'in 23 h', 'w'), ('VAL-2026-1058', 'Pricing for Service Businesses', 'Course update', 'Subject Matter', '5 ch · 18 lessons', 'in 46 h', 'w'),
       ('VAL-2026-0071', 'Retail Inventory Basics', '', 'Subject Matter', '6 ch · 24 lessons', 'Expired 14 Nov', 'x')]
LIST = head('Work', 'Assignment Requests', 'Invitations to validate. Review each one and respond before it expires.', '') + '''
<div class="ws-chips as-tabs ob-in2">%s</div>
<section class="ds-card ob-in3 as-lt as-il"><table class="ra-tb"><thead><tr><th>Case</th><th>Learning experience</th><th>Your role</th><th>Size</th><th>Respond by</th><th>Status</th><th><span class="ra-sr">Open</span></th></tr></thead><tbody>%s</tbody></table></section>
<p class="as-fn">%sExpired invitations stay here, read-only, for 30 days. Accepted assignments move to My Validations.</p>''' % (
    ''.join('<a class="ds-chip%s" href="#">%s</a>' % (' on' if i == 0 else '', t) for i, t in enumerate(['Awaiting response · 2', 'Accepted', 'Declined', 'Expired · 1'])),
    ''.join('<tr class="%s"><th scope="row">%s</th><td><b>%s</b>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td><a class="as-go" href="%s" aria-label="Open %s">%s</a></td></tr>' % (
        st, c, t, ('<span class="ds-tag line">%s</span>' % tg) if tg else '', r, z, d, '<span class="ds-tag amber"><i class="vd-pul am"></i>Awaiting response</span>' if st == 'w' else '<span class="ds-tag line">Expired</span>',
        'ASG-002h-Expired.dc.html' if st == 'x' else 'ASG-002-Overview.dc.html', c, ic('chev', 16)) for c, t, tg, r, z, d, st in INV), ic('help', 14))
IJS = SHELL_JS + '''class Component extends DCLogic {
  renderVals() {
    var v = {tone: this.props.tone || 'cb', rootCls: ''};
    shellVals(this, v);
    return v;
  }
}'''
write('InviteDash.dc.html', doc('Validator · dashboard with a new invitation', BASE, shell('Dashboard', {'Assignment Requests': '2', 'Discussions': '4'}, DASH, 'Dashboard'), IJS, (1440, 1000)))
write('Invites.dc.html', doc('Validator · Assignment Requests', BASE, shell('Assignment Requests', {'Assignment Requests': '2', 'Discussions': '4'}, LIST, 'Assignment Requests'), IJS, (1440, 1000)))

# ================================================================ the assignment flow (focus)
ROLE = {'smv': ('SMV', 'Subject Matter Validator', 'target', 'Verify the accuracy, depth and completeness of the subject knowledge being taught.', 'All 10 chapters · 50 videos · technical content',
                ['Review all 50 video lessons', 'Verify explanations, calculations and demonstrations', 'Evaluate subject depth and completeness', 'Check the technical accuracy of examples and practice activities', 'Record evidence-linked subject findings']),
        'ev': ('EV', 'Educational Validator', 'path', 'Evaluate how well the learning experience is structured to help learners reach its outcomes.', 'All 10 chapters · outcomes, sequencing and activities',
               ['Check that learning outcomes are clear and measurable', 'Review chapter sequencing, pacing and cognitive load', 'Confirm activities and practice support the stated outcomes', 'Assess learner guidance, accessibility and support', 'Record evidence-linked instructional findings']),
        'av': ('AV', 'Assessment Validator', 'quiz', 'Evaluate assessment design, fairness and alignment with what learners were taught.', '10 chapter assessments · 10 practice activities · answer keys and rubrics',
               ['Review every question, answer key and rubric', 'Check alignment between assessments and learning outcomes', 'Evaluate difficulty, clarity and fairness', 'Verify scoring rules and practice evaluation criteria', 'Record evidence-linked assessment findings'])}
CH = ['Understanding Business Costs', 'Cash-flow Basics', 'Income and Expense Tracking', 'Cash Flow Fundamentals', 'Financial Statements', 'Managing Business Costs',
      'Pricing and Profitability', 'Working Capital Management', 'Financial Forecasting', 'Practical Financial Planning']
L1 = ['What is a business cost?', 'Fixed vs variable costs', 'Tracking expenses', 'Recording costs consistently', 'Reading an expense log']

def phead(expired=False, role='smv'):
    return '''<div class="as-ph ob-in"><span class="vd-k">Assignment preview</span><h1 class="vd-h1">%s</h1><p class="vd-sub">Business &amp; Finance · Intermediate · case VAL-2026-%s · submission v1.0</p>
<div class="as-st">%s</div><div class="as-meta"><span class="as-m as-role">%s<span>Your role · %s</span></span><span class="as-m">%s<span>%s</span></span><span class="ws-creio">%s<span>Nova allowance · 300 Creio</span></span><span class="as-m">%s<span>Protected preview</span>%s</span></div></div>''' % (
        'Retail Inventory Basics' if expired else COURSE, '0071' if expired else '0084', ''.join('<div><b>%s</b><small>%s</small></div>' % r for r in ([('6', 'chapters'), ('24', 'videos'), ('6', 'tests'), ('6', 'practices')] if expired else [('10', 'chapters'), ('50', 'videos'), ('10', 'tests'), ('10', 'practices')])),
        ic(ROLE[role][2], 14), ROLE[role][1].replace(' Validator', ''), ic('clock', 14), 'Expired 14 Nov · 18:00' if expired else 'Review due 28 Nov', COIN('asp', 16), ic('lock', 13),
        tip('This preview shows assignment information only. Video lessons, questions, answer keys and resources open after you accept and are cleared.'))

def ptabs(on):
    return '<nav class="as-tb ob-in2" role="tablist">%s</nav>' % ''.join('<a class="%s" href="%s" role="tab" aria-selected="%s">%s</a>' % ('on' if k == on else '', h, 'true' if k == on else 'false', t) for k, t, h in [
        ('ov', 'Overview', 'ASG-002-Overview.dc.html'), ('ol', 'Course outline', 'ASG-002b-Outline.dc.html'), ('rs', 'My responsibilities', 'ASG-002c-RoleSMV.dc.html')])

OVERVIEW = '''<div class="as-two ob-in3"><section class="ds-card vd-card"><div class="vd-ch"><h3>About this learning experience</h3></div><p class="as-p">This learning experience introduces small business owners to budgeting, cash-flow management, financial statements, pricing and practical financial planning. Each chapter combines short video lessons with a practice activity and a chapter assessment, so learners apply each idea to their own business as they go.</p>
<span class="vd-k as-sk">Learning format</span><p class="as-p">Video lessons, practice activities and chapter assessments</p></section>
<section class="ds-card vd-card"><div class="vd-ch"><h3>What learners should achieve</h3></div><ul class="vo-learn as-ul">%s</ul></section></div>''' % ''.join('<li>%s<span>%s</span></li>' % (ck(12), t) for t in ['Prepare and monitor a basic business budget', 'Identify and manage business cash inflows and outflows', 'Interpret essential financial information', 'Apply financial planning techniques to business decisions'])

OV_RETAIL = '''<div class="as-two ob-in3"><section class="ds-card vd-card"><div class="vd-ch"><h3>About this learning experience</h3></div><p class="as-p">A practical course for small retailers on counting, valuing and reordering stock, so cash isn’t tied up on the shelf.</p></section>
<section class="ds-card vd-card"><div class="vd-ch"><h3>What learners should achieve</h3></div><ul class="vo-learn as-ul">%s</ul></section></div>''' % ''.join('<li>%s<span>%s</span></li>' % (ck(12), t) for t in ['Run a simple stock count', 'Value inventory consistently', 'Set reorder points'])
OUTLINE = '<section class="ds-card vd-card ob-in3 as-ol"><div class="vd-ch"><h3>Course structure</h3><span class="vd-k">Titles only %s</span></div><ol>%s</ol></section>' % (
    tip('Full instructional content stays protected until you accept and are cleared.'),
    ''.join('<li class="%s"><div class="as-oh"><i>%02d</i><div><b>%s</b><small>5 videos · 1 assessment · 1 practice</small></div>%s</div>%s</li>' % (
        'open' if i == 0 else '', i + 1, t, ic('chev', 16), ('<ul>%s<li>%s<span>Chapter assessment</span><small>Test</small></li><li>%s<span>Practice activity</span><small>Practice</small></li></ul>' % (
            ''.join('<li>%s<span>%d. %s</span><small>Video</small></li>' % (ic('play', 13), k + 1, l) for k, l in enumerate(L1)), ic('quiz', 13), ic('edit', 13))) if i == 0 else '') for i, t in enumerate(CH)))

def resp(r):
    C, T, icn, d, scope, items = ROLE[r]
    return '''<section class="ds-card vd-card ob-in3 as-rs"><div class="as-rh">%s<div><span class="vd-k">Your assigned role · set by Credalio</span><b>%s</b><small>%s</small></div></div>
<div class="as-sc"><span class="vd-k">Your review scope</span><b>%s</b></div><span class="vd-k as-sk">What you’ll be responsible for</span><ul class="vo-learn as-ul">%s</ul>
<p class="as-co">%s<span><b>Collaborative review.</b> You can record findings, ask the creator for clarification and consult your co-validators inside the secure workspace.</span></p></section>''' % (
        chip_ic(icn), T, d, scope, ''.join('<li>%s<span>%s</span></li>' % (ck(12), t) for t in items), ic('users', 16))

def pbar(disabled=False):
    if disabled:
        return '<div class="as-bar"><span class="as-bn">%sThis invitation can no longer be accepted.</span><span class="ds-btn sm2 ev-dis" aria-disabled="true"><span>Continue to acceptance</span></span></div>' % ic('lock', 14)
    return '<div class="as-bar"><span class="as-bn">%sRespond within 23 hours</span>%s%s</div>' % (ic('clock', 14), ghost('Decline', 'ASG-002f-DeclineDialog.dc.html', 'sm'), btn('Continue to acceptance', 'ASG-003-NotStarted.dc.html', 'sm2'))

def preview(tab, role='smv', expired=False):
    body = {'ov': OV_RETAIL if expired else OVERVIEW, 'ol': OUTLINE, 'rs': resp(role)}[tab]
    ban = '<div class="ws-ban gy as-xb"><span class="ra-bi">%s</span><span><b>This invitation expired on 14 Nov 2026 at 18:00.</b> It’s read-only now. A replacement validator may have been invited.</span></div>' % ic('clock', 16) if expired else ''
    return '<div class="as-pv">%s%s%s%s%s</div>' % (ban, phead(expired, role), ptabs(tab), body, pbar(expired))


DECLINE = '''<a class="ra-scrim" href="ASG-002-Overview.dc.html" aria-label="Close"></a><div class="ws-dlg as-dd" role="dialog" aria-modal="true" aria-label="Decline invitation"><div class="ws-dh"><h2>Decline this invitation?</h2><a class="ds-x sm" href="ASG-002-Overview.dc.html" aria-label="Close">%s</a></div>
<p class="as-p">Tell us why so we can match future assignments better. We’ll invite another validator.</p><div class="vl-opts" role="radiogroup">%s</div>
<label class="ws-fl2"><span>Anything else? <small>Optional</small></span><textarea class="ds-in ws-fd" rows="2" placeholder="Add details for the matching team"></textarea></label>
<p class="as-fn">%sDeclining doesn’t affect your standing. A conflict you mention is recorded for future matching.</p><div class="ws-da">%s%s</div></div>''' % (
    ic('x', 16), ''.join('<span class="ds-opt%s" role="radio" aria-checked="%s" tabindex="0"><span class="vo-cbx">%s</span><span>%s</span></span>' % (' on' if i == 0 else '', 'true' if i == 0 else 'false', ck(11), t) for i, t in enumerate(['I’m not available in this period', 'It’s outside my expertise', 'I have a conflict of interest', 'Other'])),
    ic('help', 14), ghost('Cancel', 'ASG-002-Overview.dc.html', 'sm'), btn('Decline invitation', 'ASG-002g-Declined.dc.html', 'sm2'))

DECLINED = out(emb('gy', ic('x', 28)), '<span class="ds-tag line lg">Declined</span>', 'Invitation declined', 'Thanks for letting us know. We’ll invite another validator for this case.',
               kv([('Case', 'VAL-2026-0084'), ('Reason recorded', 'Not available in this period')]), btn('Back to Assignment Requests', 'ASG-001b-Invitations.dc.html'), '')

# ---------------------------------------------------------------- declaration
QS = ['Do you have a personal, professional or financial relationship with the creator or their organization?', 'Do you offer, develop or have a commercial interest in substantially competing learning content?', 'Is there any other circumstance that could affect your independent judgement?']
AG = ['I have read and agree to the Validator Confidentiality &amp; Intellectual Property Agreement.', 'I will not copy, share, download, commercially reuse or process creator content outside authorized Credalio systems.']
PC = ['I have the expertise to perform this validation independently and fairly.', 'I can complete my assigned review within the stated timeframe.', 'My declarations are accurate, and I will report any new conflict during this assignment.']
def yn(i, val, err=False, conflict=False):
    seg = ''.join('<span class="%s" role="radio" aria-checked="%s" tabindex="0">%s</span>' % ('on' if val == v else '', 'true' if val == v else 'false', v) for v in ['No', 'Yes'])
    extra = ''
    if conflict:
        extra = '<label class="ws-fl2 as-cx"><span>Describe the relationship</span><textarea class="ds-in ws-fd" rows="3">I co-facilitated two finance workshops with the creator’s organization in 2025. I have no ongoing contract with them.</textarea></label><p class="as-ci">%sDisclosing doesn’t reject you. Credalio compliance reviews it confidentially; you can’t approve your own conflict.</p>' % ic('help', 14)
    return '<li class="%s"><div class="as-q"><p>%s</p><div class="as-yn" role="radiogroup">%s</div></div>%s%s</li>' % ('err' if err else '', QS[i], seg, ('<small class="as-er">%sAnswer this question</small>' % ic('warn', 12)) if err else '', extra)
def cb(t, on, err=False):
    return '<span class="ds-opt%s%s" role="checkbox" aria-checked="%s" tabindex="0"><span class="vo-cbx">%s</span><span>%s</span></span>' % (' on' if on else '', ' er' if err else '', 'true' if on else 'false', ck(11), t)
def declaration(state):
    """state: none | err | ready | conflict"""
    ready = state in ('ready', 'conflict')
    q = [('No' if ready or state == 'err' and i != 1 else None) for i in range(3)]
    if state == 'err': q = ['No', None, 'No']
    if state == 'none': q = [None] * 3
    if state == 'conflict': q = ['Yes', 'No', 'No']
    ag = [ready] * 2 if state != 'err' else [True, False]
    pc = [ready] * 3 if state != 'err' else [True, False, False]
    left = {'none': 8, 'err': 4, 'ready': 0, 'conflict': 0}[state]
    errh = '<div class="as-eb">%s<span><b>Some declarations are missing.</b> Complete the highlighted items to accept.</span></div>' % ic('warn', 16) if state == 'err' else ''
    if state == 'conflict':
        foot = '<div class="as-nb am">%s<span>A potential conflict was disclosed. Your answers go to compliance review, so the assignment isn’t accepted yet.</span></div>%s' % (ic('help', 15), btn('Submit declaration for review', 'ASG-003f-ConflictReview.dc.html'))
    elif ready:
        foot = '<div class="as-nb ok">%s<span>All declarations complete.</span></div>%s' % (ck(12), btn('Accept assignment', 'ASG-004-Accepted.dc.html'))
    else:
        foot = '<div class="as-nb">%s<span><b>%d items</b> left to complete</span></div><span class="ds-btn ev-dis" aria-disabled="true"><span>Accept assignment</span></span>' % (ic('lock', 14), left)
    mbar = foot.replace('as-nb', 'as-nb as-mn')
    return '''<div class="as-dc"><div class="as-dm"><div class="ob-in"><span class="vd-k">Before you accept</span><h1 class="vd-h1">Your declaration</h1><p class="vd-sub">Confirm your independence, confidentiality and availability for this assignment.</p></div>%s
<section class="ds-card vd-card ob-in2"><div class="as-sh"><i>1</i><div><h3>Professional independence</h3><small>Disclose any relationship or interest that could affect your impartiality. %s</small></div></div><ol class="as-qs">%s</ol></section>
<section class="ds-card vd-card ob-in3"><div class="as-sh"><i>2</i><div><h3>Confidentiality and creator protection</h3><small>The creator keeps ownership of their work. Your access is strictly for authorized validation.</small></div></div>
<a class="as-ag" href="ASG-003d-Agreement.dc.html">%s<div><b>Validator Confidentiality &amp; IP Agreement</b><small>Version 1.2 · 6 sections · about 4 min read</small></div><span class="ds-link sm">Read agreement</span></a><div class="as-cbs">%s</div>%s</section>
<section class="ds-card vd-card ob-in3"><div class="as-sh"><i>3</i><div><h3>Professional commitment</h3><small>Confirm you can carry out this review independently and on time.</small></div></div><div class="as-cbs">%s</div>%s</section></div>
<div class="as-mb">%s</div><aside class="ds-card as-sum ob-in2"><span class="vd-k">Your assignment</span><b class="as-ct">%s</b>%s%s<p class="as-fn">%sNothing protected opens until your declaration is cleared.</p>%s</aside></div>''' % (
        errh, tip('Teaching in the same subject area doesn’t automatically disqualify you.'), ''.join(yn(i, q[i], state == 'err' and q[i] is None, state == 'conflict' and i == 0) for i in range(3)), chip_ic('file'),
        ''.join(cb(t, ag[i], state == 'err' and not ag[i]) for i, t in enumerate(AG)), '<small class="as-er">%sAgree to both statements to continue</small>' % ic('warn', 12) if state == 'err' else '',
        ''.join(cb(t, pc[i], state == 'err' and not pc[i]) for i, t in enumerate(PC)), '<small class="as-er">%sConfirm all three statements to continue</small>' % ic('warn', 12) if state == 'err' else '',
        mbar, COURSE, kv([('Role', 'Subject Matter Validator'), ('Case', 'VAL-2026-0084'), ('Respond within', '23 hours')]), foot, ic('lock', 13), ghost('Back to preview', 'ASG-002-Overview.dc.html', 'sm'))

AGREE = [('Purpose', 'You are given access to the creator’s submitted learning experience only to carry out the validation you were assigned on Credalio.'), ('Ownership', 'The creator keeps all rights in their content. Nothing in this agreement transfers or licenses any of those rights to you.'),
         ('What you must not do', 'Copy, record, screenshot, download, share, summarise for others, or reuse any part of the content outside Credalio’s authorized systems, including sending it to AI tools Credalio hasn’t approved.'),
         ('Watermarks and logging', 'Protected views carry a watermark that identifies you and your session. Access is logged and may be reviewed.'), ('After the assignment', 'Your access ends when the case closes. Any notes you keep must not reproduce protected material.'),
         ('Breaches', 'A breach can lead to removal from Credalio and legal action by the creator or Credalio.')]
AGREEMENT = declaration('none') + '''<a class="ra-scrim" href="ASG-003-NotStarted.dc.html" aria-label="Close"></a><div class="ws-dlg as-doc" role="dialog" aria-modal="true" aria-label="Agreement"><div class="ws-dh"><div><span class="vd-k">Agreement · version 1.2</span><h2>Validator Confidentiality &amp; IP Agreement</h2></div><a class="ds-x sm" href="ASG-003-NotStarted.dc.html" aria-label="Close">%s</a></div>
<div class="as-dt">%s</div><div class="as-df"><small>%sThe version you accept is recorded with your declaration.</small><div class="ws-da">%s%s</div></div></div>''' % (
    ic('x', 16), ''.join('<section><h3><span>%d</span>%s</h3><p>%s</p></section>' % (i + 1, t, p) for i, (t, p) in enumerate(AGREE)), ic('lock', 12), ghost('Close', 'ASG-003-NotStarted.dc.html', 'sm'), btn('Agree and close', 'ASG-003c-Ready.dc.html', 'sm2'))

CREVIEW = out(emb('gy', ic('clock', 28)), '<span class="ds-tag line lg"><i class="vd-pul gy"></i>Pending conflict review</span>', 'Declaration sent for review',
              'You disclosed a potential conflict. A Credalio compliance officer will review it confidentially before this assignment can go ahead.',
              kv([('Declaration', 'Submitted 20 Nov · 21:52'), ('Assignment', 'Not accepted yet'), ('Expected decision', 'Within 24 hours')]) + '<p class="as-fn as-c">%sIf the conflict is cleared, you’ll be asked to confirm acceptance. If not, the case returns to matching. This doesn’t count against you.</p>' % ic('help', 14),
              btn('Back to dashboard', 'ASG-001-NewAssignment.dc.html'), '<a href="ASG-001b-Invitations.dc.html">Assignment Requests</a>')

TL = [('Acceptance recorded', '21:52', 'd'), ('Security and eligibility checks', 'Done', 'd'), ('Educational Validator cleared', 'Done', 'd'), ('Assessment Validator cleared', 'Pending', 'n'), ('Secure workspace ready', 'Next', '')]
ACCEPTED = out(emb('cb', ic('clock', 28)), '<span class="ds-tag blue lg"><i class="vd-pul"></i>Awaiting team readiness</span>', 'Assignment accepted',
               'Your acceptance is recorded. We’ll notify you when your validation team and secure workspace are ready.',
               '<ol class="as-tl">%s</ol><p class="as-fn as-c">No action is needed unless a declaration or qualification check needs your attention.</p>' % ''.join(
                   '<li class="%s"><i>%s</i><span>%s</span><small>%s</small></li>' % (s, ck(10) if s == 'd' else '', t, d) for t, d, s in TL),
               btn('Back to dashboard', 'ASG-001-NewAssignment.dc.html'), '<a href="ASG-001b-Invitations.dc.html">Assignment Requests</a>')
TEAMREADY = out(emb('', TICK, True), '<span class="ds-tag green lg">%sTeam ready</span>' % ck(12), 'Your team is ready',
                'All three validators are cleared and your secure workspace is open.',
                kv([('Your role', 'Subject Matter Validator'), ('Case Lead', 'Grace Bello · Educational'), ('Review due', '28 Nov 2026 · in 8 days')]), btn('Meet your team', 'ASG-005-Team.dc.html'), '<a href="WS-01-Video.dc.html">Go straight to the workspace</a>')
WITHDRAWN = out(emb('gy', ic('x', 28)), '<span class="ds-tag line lg">Withdrawn</span>', 'This assignment was withdrawn',
                'The creator withdrew the submission, so this assignment has ended. No protected content was opened.',
                kv([('Case', 'VAL-2026-0084'), ('Reason', 'The creator withdrew the submission')]) + '<p class="as-fn as-c">%sThis doesn’t affect your standing or your record.</p>' % ic('help', 14),
                btn('Back to dashboard', 'ASG-001-NewAssignment.dc.html'), '<a href="#">Contact Help &amp; Support</a>')

PEOPLE = [('Grace Bello', F1, 'Senior Validator', 'Educational', 'Learning structure, outcomes and instructional quality', 'path', True, False),
          ('Ada Ononuju', ME, 'Principal Validator', 'Subject Matter', 'Subject accuracy, completeness and expertise', 'target', False, True),
          ('Femi Adeyemi', M1, 'Senior Validator', 'Assessment', 'Assessment design, fairness and learning alignment', 'quiz', False, False)]
TEAMPG = '''<div class="as-tm"><div class="ob-in as-tmh"><h1 class="vd-h1">Meet your validation team</h1><p class="vd-sub">Three specialists. One trusted learning experience.</p></div>
<div class="as-pp ob-in2">%s</div>
<section class="ds-card vd-card ob-in3"><div class="vd-ch"><h3>How you’ll talk</h3></div><div class="as-ch3"><div>%s<b>Team</b><small>The three of you only. Never visible to the creator.</small></div><div>%s<b>Clarification</b><small>Formal questions to the creator, kept with the case record.</small></div><div>%s<b>Case chat</b><small>General updates with the creator and the team.</small></div></div>
<p class="as-fn">%sThe Case Lead coordinates coverage. They don’t get access to other roles’ restricted material.</p></section><div class="ws-acts ob-in4">%s</div></div>''' % (
    ''.join('<article class="as-pc%s"><img src="%s" alt=""><div class="as-pt">%s%s</div><b>%s</b><small>%s · %s</small><p>%s</p><span class="as-v">%sBusiness &amp; Finance · verified</span></article>' % (
        ' me' if me else '', a, '<span class="ds-tag blue">Case Lead</span>' if lead else '', '<span class="ds-tag line">You</span>' if me else '', n, lvl, r, d, ck(10)) for n, a, lvl, r, d, i, lead, me in PEOPLE),
    chip_ic('lock'), chip_ic('chat'), chip_ic('users'), ic('help', 14), btn('Enter secure workspace', 'WS-01-Video.dc.html'))

AS = [('ov', preview('ov')), ('ol', preview('ol')), ('smv', preview('rs', 'smv')), ('ev', preview('rs', 'ev')), ('av', preview('rs', 'av')), ('decline', preview('ov') + DECLINE),
      ('declined', DECLINED), ('expired', preview('ov', expired=True)), ('none', declaration('none')), ('err', declaration('err')), ('ready', declaration('ready')),
      ('agree', AGREEMENT), ('conflict', declaration('conflict')), ('creview', CREVIEW), ('accepted', ACCEPTED), ('teamready', TEAMREADY), ('withdrawn', WITHDRAWN), ('team', TEAMPG)]
STEP = {'ov': 2, 'ol': 2, 'smv': 2, 'ev': 2, 'av': 2, 'decline': 2, 'declined': 2, 'expired': 2, 'none': 3, 'err': 3, 'ready': 3, 'agree': 3, 'conflict': 3, 'creview': 3, 'accepted': 4, 'teamready': 4, 'withdrawn': 4, 'team': 4}
AJS = SHELL_JS + '''var AS = %s, ST = %s;
class Component extends DCLogic {
  renderVals() {
    var a = this.props.a || 'ov', v = {};
    AS.forEach(function (k) { v['a_'.concat(k)] = k === a; });
    var s = ST[a];
    for (var k = 1; k <= 5; k++) { v['b'.concat(k)] = k < s ? 'd' : (k === s ? 'n' : ''); }
    v.aSub = ['', 'Invitation', 'Step 2 of 5 · preview', 'Step 3 of 5 · declaration', 'Step 4 of 5 · team', 'Step 5 of 5 · workspace'][s];
    if (/declined|expired|withdrawn|creview/.test(a)) { v.aSub = 'Assignment invitation'; v.bpCls = 'vo-bp hid'; } else { v.bpCls = 'vo-bp'; }
    v.tone = {accepted: 'ok', teamready: 'ok', declined: 'gy', withdrawn: 'gy', creview: 'gy', expired: 'gy', err: 'am', conflict: 'am'}[a] || 'cb'; v.rootCls = '';
    shellVals(this, v);
    return v;
  }
}''' % (json.dumps([k for k, _ in AS]), json.dumps(STEP))
APROG = '<span class="{{bpCls}}" aria-label="Assignment steps: invitation, preview, declaration, team, workspace">%s</span>' % ''.join('<i class="{{b%d}}"></i>' % k for k in range(1, 6))
write('Assignment.dc.html', doc('Validator · assignment invitation flow · shared source', BASE, noask('Validation assignment', '{{aSub}}', '', ''.join(
    '<sc-if value="{{a_%s}}" hint-placeholder-val="{{ %s }}">%s</sc-if>' % (k, 'true' if k == 'ov' else 'false', h) for k, h in AS), APROG, 'ASG-001b-Invitations.dc.html'), AJS, (1440, 1000)))

B = [('ASG-001-NewAssignment', 'Dashboard · new assignment invitation', 'InviteDash', {'tone': 'am'}), ('ASG-001b-Invitations', 'Assignment Requests', 'Invites', {}),
     ('ASG-002-Overview', 'Assignment preview · overview', 'Assignment', {'a': 'ov'}), ('ASG-002b-Outline', 'Assignment preview · course outline', 'Assignment', {'a': 'ol'}),
     ('ASG-002c-RoleSMV', 'Assignment preview · responsibilities (Subject Matter)', 'Assignment', {'a': 'smv'}), ('ASG-002d-RoleEV', 'Assignment preview · responsibilities (Educational)', 'Assignment', {'a': 'ev'}),
     ('ASG-002e-RoleAV', 'Assignment preview · responsibilities (Assessment)', 'Assignment', {'a': 'av'}), ('ASG-002f-DeclineDialog', 'Decline invitation', 'Assignment', {'a': 'decline'}),
     ('ASG-002g-Declined', 'Invitation declined', 'Assignment', {'a': 'declined'}), ('ASG-002h-Expired', 'Invitation expired', 'Assignment', {'a': 'expired'}),
     ('ASG-003-NotStarted', 'Declaration · not started', 'Assignment', {'a': 'none'}), ('ASG-003b-Incomplete', 'Declaration · items missing', 'Assignment', {'a': 'err'}),
     ('ASG-003c-Ready', 'Declaration · ready to accept', 'Assignment', {'a': 'ready'}), ('ASG-003d-Agreement', 'Declaration · agreement open', 'Assignment', {'a': 'agree'}),
     ('ASG-003e-ConflictYes', 'Declaration · conflict disclosed', 'Assignment', {'a': 'conflict'}), ('ASG-003f-ConflictReview', 'Declaration · pending conflict review', 'Assignment', {'a': 'creview'}),
     ('ASG-004-Accepted', 'Assignment accepted', 'Assignment', {'a': 'accepted'}), ('ASG-004b-TeamReady', 'Team ready', 'Assignment', {'a': 'teamready'}),
     ('ASG-004c-Withdrawn', 'Assignment withdrawn', 'Assignment', {'a': 'withdrawn'}), ('ASG-005-Team', 'Meet your validation team', 'Assignment', {'a': 'team'})]
H = json.load(open(os.path.join(HERE, 'vb8a_h.json'))) if os.path.exists(os.path.join(HERE, 'vb8a_h.json')) else {}
for code_, title, target, props in B:
    write(code_ + '.dc.html', wrapper(title + ' · Desktop', target, props, 1440, H.get(code_ + '.dc.html', 1000)))
    write(code_ + '-Mobile.dc.html', wrapper(title + ' · Mobile', target, props, 390, H.get(code_ + '-Mobile.dc.html', 1600)))
json.dump([[c, t, p] for c, t, _, p in B], open(os.path.join(HERE, 'vb8a_boards.json'), 'w'))
print('ok', len(B), 'boards')
