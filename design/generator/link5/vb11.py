"""Link 5 · Batch 11: growth — Career Progression (PRO-*) and My Qualifications (QUAL-*). Link 5B canvas.

Career.dc.html  prop k — overview (Principal), in progress (Associate example), verification pending, restricted, data unavailable,
                requirements (Associate → Professional), path to Principal (Senior example), qualifying cases (+ report dialog),
                advanced, rank history
Quals.dc.html   prop q — my qualifications, expand, requirements, evidence (+ add certificate, updated, renew), assessment
                intro / question / passed / not passed, verification (+ more evidence), approved / limited / not authorized,
                authorization details, history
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
_w = v5kit.write
v5kit.write = lambda *a, **k: None
import vb6
v5kit.write = _w

BASE = (vb4.BASE + open(os.path.join(HERE, 'vb5.css')).read() + open(os.path.join(HERE, 'vb6.css')).read() + open(os.path.join(HERE, 'vb7.css')).read()
        + open(os.path.join(HERE, 'vb8a.css')).read() + open(os.path.join(HERE, 'vb9.css')).read() + open(os.path.join(HERE, 'vb10.css')).read() + open(os.path.join(HERE, 'vb11.css')).read()
        ).replace('.vf-root:has(.vo-wrap) .vf-main,.vf-root:has(.vo-qwrap) .vf-main{max-width:1240px}', '').replace('.ds-opt.on:not(.ok) .vo-cbx', '.ds-opt.on .vo-cbx').replace('.vl-opts .ds-opt > span:not(.vl-ya)', '.vl-opts .ds-opt > span')
TICK, tagv = vb4.TICK, vb4.tagv
BADGES = {'Assignment Requests': '2', 'My Validations': '3', 'Discussions': '2'}
def emb(tone, icon, conf=False):
    return '<div class="ko-emb ko-v%s" aria-hidden="true">%s<span class="ko-halo"></span><span class="ko-disc">%s</span></div>' % ((' ' + tone) if tone else '', kit.conf() if conf else '', icon)
def out(e, pill, h1, sub, card_, cta, links):
    return '<div class="id-out ra-out ob-in">%s%s<h1 class="vd-h1">%s</h1><p class="vd-sub">%s</p><div class="id-oc">%s</div><div class="id-cta">%s</div><p class="id-links">%s</p></div>' % (e, pill, h1, sub, card_, cta, links)
def kv(rows): return '<dl class="ra-kv">%s</dl>' % ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % r for r in rows)
def card(title, body, k='', cls=''): return '<section class="ds-card vd-card %s"><div class="vd-ch"><h3>%s</h3>%s</div>%s</section>' % (cls, title, k, body)
def back(h, t): return '<a class="mv-back ob-in" href="%s">%s<span>%s</span></a>' % (h, ic('back', 14), t)
def ban(tone, icon, html, act=''): return '<div class="ws-ban %s pf-ban ob-in2"><span class="ra-bi">%s</span><span>%s</span>%s</div>' % (tone, ic(icon, 16), html, act)
def wdlg(title, body, acts, backh):
    return '<a class="ra-scrim" href="%s" aria-label="Close"></a><div class="ws-dlg pf-dlg" role="dialog" aria-modal="true" aria-label="%s"><div class="ws-dh"><h2>%s</h2><a class="ds-x sm" href="%s" aria-label="Close">%s</a></div>%s<div class="ws-da">%s</div></div>' % (backh, title, title, backh, ic('x', 16), body, acts)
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
def tl(rows): return '<ol class="as-tl mv-tl">%s</ol>' % ''.join('<li class="%s"><i>%s</i><span>%s</span><small>%s</small></li>' % (s, ck(10) if s == 'd' else '', t, d) for t, d, s in rows)

# ================================================================ Career Progression
RANKS = ['Junior', 'Associate', 'Professional', 'Senior', 'Principal']
def ladder(cur, pending=False):
    return '<ol class="cp-lad">%s</ol>' % ''.join('<li class="%s"><i>%s</i><b>%s</b></li>' % (
        'd' if i < cur else ('n%s' % (' pd' if pending else '') if i == cur else ''), ck(12) if i < cur or (i == cur and cur == 4) else i + 1, r) for i, r in enumerate(RANKS))
def req(name, val, need, note, met, pct=None, verifying=False):
    p = pct if pct is not None else min(100, round(val * 100.0 / need))
    return '<li class="%s"><div class="cp-rh"><b>%s</b>%s</div><div class="cp-rv"><b>%s</b><small>/ %s</small></div><span class="pf-db"><i style="width: %d%%"></i></span><small>%s</small></li>' % (
        'met' if met and not verifying else '', name, '<span class="ds-tag line"><i class="vd-pul gy"></i>Verifying</span>' if verifying else tagv('Met', 'green') if met else '<span class="ds-tag blue"><i class="vd-pul"></i>In progress</span>', val, need, p, note)
def cphead(strip=''): return head('Insight', 'Career Progression', 'Your growth as a Credalio validator.', strip)
def cp_principal(state='ok'):
    pill = {'ok': tagv('Principal rank achieved', 'green'), 'unavail': '<span class="ds-tag line">Last verified status</span>'}[state]
    top = {'ok': '', 'unavail': ban('am', 'warn', '<b>We can’t load your latest progress right now.</b> Showing your last verified status. No rank change happens from unverified data.', ghost('Try again', 'PRO-003-Overview.dc.html', 'xs'))}[state]
    return cphead(ghost('Rank history', 'PRO-005b-RankHistory.dc.html', 'sm')) + top + '''
<section class="ds-card vd-focus cp-hero ob-in2"><div class="cp-hh"><span class="cp-badge">%s</span><div><span class="vd-k">Current rank · 5 of 5</span><h2>Principal Validator</h2>%s</div></div>%s
<p class="cp-msg">You’ve reached the highest professional rank. Keep developing specialist qualifications, mentoring validators and contributing to quality standards.</p></section>
<section class="ds-card vd-card ob-in3"><div class="vd-ch"><h3>Principal requirements</h3><span class="vd-k">All verified %s</span></div><ul class="cp-req">%s</ul></section>
<div class="ws-acts ob-in4">%s%s</div>''' % (ic('badge', 26), pill, ladder(4),
        tip('Career rank is separate from what you’re authorized to review. Your roles and domains live in My Qualifications.'),
        req('Qualifying validations', 162, 150, 'Each case counted once', True) + req('Validator Performance Score', '90.0', 90, 'Calculated 20 Nov 2026', True, 100) + req('Complex cases', 44, 40, 'Tier 3–4 and specialist cases', True) + req('Mentorship contributions', 12, 10, 'Verified contributions', True),
        ghost('Qualifying cases', 'PRO-004c-QualifyingCases.dc.html', 'sm'), btn('My Qualifications', 'QUAL-001-MyQualifications.dc.html'))
EXAMPLE = ''
def cp_assoc(pending=False):
    cases = (30, 'All 30 met · 2 awaiting verification') if pending else (24, '6 more qualifying validations needed')
    pill = '<span class="ds-tag line lg"><i class="vd-pul gy"></i>Verification pending</span>' if pending else '<span class="ds-tag blue lg"><i class="vd-pul"></i>In progress</span>'
    note = ban('gy', 'clock', '<b>All thresholds met. Verifying records.</b> 2 recent cases are still being confirmed. Your rank updates automatically once they’re verified; nothing is needed from you.') if pending else ''
    return EXAMPLE + cphead(ghost('View requirements', 'PRO-004-Requirements.dc.html', 'sm')) + note + '''
<section class="ds-card vd-focus cp-hero ob-in2"><div class="cp-hh"><span class="cp-badge cb">%s</span><div><span class="vd-k">Current rank · 2 of 5 · next: Professional</span><h2>Associate Validator</h2>%s</div></div>%s</section>
<section class="ds-card vd-card ob-in3"><div class="vd-ch"><h3>Associate → Professional</h3><span class="vd-k">Automatic advancement %s</span></div><ul class="cp-req">%s</ul></section>''' % (
        ic('path', 26), pill, ladder(1, pending), tip('Your rank updates when every requirement is verified. No application is needed.'),
        req('Qualifying validations', cases[0], 30, cases[1], pending, None, pending) + req('Validator Performance Score', '82', 80, 'Performance requirement achieved', True, 100))
def cp_requirements():
    return EXAMPLE + back('PRO-003b-InProgress.dc.html', 'Career Progression') + head('Associate → Professional', 'Advancement requirements', 'Everything that’s checked before your rank changes.', '') + '''
<div class="ob-in2">%s</div>''' % (
        card('Requirements', '<ul class="cp-req">%s</ul>' % (req('Validator Performance Score', '82', 80, 'Required 80', True, 100) + req('Qualifying validations', 24, 30, '6 remaining', False)) +
             '<ul class="cp-ck">%s</ul>' % ''.join('<li class="%s">%s<div><b>%s</b><small>%s</small></div><span>%s</span></li>' % (c, ck(10) if c == 'ok' else ic('clock', 12), a, b, d) for a, b, d, c in [
                 ('Quality and conduct', 'Verified automatically before the rank changes', 'Good standing', 'ok'), ('Additional qualifications', 'Applicable assessments and competency', 'To verify', '')]) +
             '<div class="mv-ln"><a class="ds-link sm" href="PRO-004c-QualifyingCases.dc.html">See every counted case</a></div>',
             '<span class="vd-k">How cases are counted %s</span>' % tip('Only completed, accepted cases count. Each case counts once, whatever your role or correction rounds. A case still counts if the course was Not Approved, as long as your work met the standard.')))
def cp_hold():
    top = ban('gy', 'clock', '<b>Advancement is on hold while a formal review is open.</b> Your rank and current authorizations are unchanged, and you can keep accepting cases. You’ll be told the outcome.', ghost('How reviews work', 'PER-006i-PromotionHold.dc.html', 'xs'))
    return cphead(ghost('Rank history', 'PRO-005b-RankHistory.dc.html', 'sm')) + top + '''
<section class="ds-card vd-focus cp-hero ob-in2"><div class="cp-hh"><span class="cp-badge cb">%s</span><div><span class="vd-k">Current rank · 4 of 5 · next: Principal</span><h2>Senior Validator</h2><span class="ds-tag line lg">Advancement on hold</span></div></div>%s</section>
<section class="ds-card vd-card ob-in3"><div class="vd-ch"><h3>Senior → Principal</h3><span class="vd-k">Progress still counts while on hold</span></div><ul class="cp-req">%s</ul></section>''' % (
        ic('path', 26), ladder(3, True), req('Qualifying validations', 152, 150, 'Threshold met · paused for review', True, None, True) + req('Validator Performance Score', '91.2', 90, 'Calculated 20 Nov 2026', True, 100) + req('Complex cases', 41, 40, 'Tier 3–4 and specialist cases', True, None, True) + req('Mentorship contributions', 10, 10, 'Verified contributions', True, None, True))
def cp_path():
    return EXAMPLE + back('PRO-003-Overview.dc.html', 'Career Progression') + head('Senior → Principal', 'Your path to Principal', 'Four thresholds and two checks, all verified before your rank changes.', '<span class="ds-tag blue lg"><i class="vd-pul"></i>In progress</span>') + '''
<section class="ds-card mv-due cp-next ob-in2">%s<div><span class="vd-k">Your next milestone</span><b>Qualifying validations · 12 to go</b><small>138 of 150 counted.</small></div></section>
<section class="ds-card vd-card ob-in3"><ul class="cp-req">%s</ul><ul class="cp-ck">%s</ul></section>''' % (
        chip_ic('target'), req('Qualifying validations', 138, 150, '12 remaining', False) + req('Validator Performance Score', '92', 90, 'Complete', True, 100) + req('Complex cases', 36, 40, '4 remaining', False) + req('Mentorship contributions', 8, 10, '2 remaining', False),
        ''.join('<li class="ok">%s<div><b>%s</b><small>%s</small></div><span>%s</span></li>' % (ck(10), a, b, d) for a, b, d in [('Advanced competency', 'Checked in My Qualifications', 'Subject Matter · Financial Management'), ('Professional standing', 'Conduct and integrity', 'No open formal restriction')]))
CASES = [('VAL-2026-0084', 'Financial Management for Small Business Owners', 'SMV', 'In review', '<span class="ds-tag line">Not yet counted</span>'),
         ('VAL-2026-0071', 'Retail Inventory Basics', 'SMV', 'Closed 16 Nov', '<span class="ds-tag green">%sCounted · complex</span>' % ck(10)),
         ('VAL-2026-0063', 'Spreadsheet Skills for Retail Teams', 'SMV · Lead', 'Closed 2 Nov', '<span class="ds-tag green">%sCounted</span>' % ck(10)),
         ('VAL-2026-0058', 'Intro to Bookkeeping', 'SMV', 'Declined by you', '<span class="ds-tag line">Not counted · declined</span>'),
         ('VAL-2026-0049', 'Pricing for Makers', 'SMV', 'Closed · course not approved', '<span class="ds-tag green">%sCounted</span>' % ck(10))]
def cp_cases():
    return back('PRO-003-Overview.dc.html', 'Career Progression') + head('', 'Qualifying cases', 'Every case that counts toward your rank, and the ones that don’t.', ghost('Report an incorrect record', 'PRO-004d-ReportRecord.dc.html', 'sm')) + '''
<div class="ws-chips mv-fl ob-in2">%s</div>
<section class="ds-card ob-in3 as-lt"><table class="ra-tb pf-t"><thead><tr><th>Course</th><th>Role %s</th><th>Status</th><th>Counts?</th></tr></thead><tbody>%s</tbody></table><div class="mv-ln cp-more"><a class="ds-ghost sm" href="#">Show 25 more</a><span class="vd-k">Showing 5 of 166</span></div></section>''' % (
        ''.join('<a class="ds-chip%s" href="#">%s <b>%s</b></a>' % (' on' if i == 0 else '', a, b) for i, (a, b) in enumerate([('All', '166'), ('Counted', '162'), ('Complex', '44'), ('Not counted', '3'), ('Pending', '1')])),
        tip('SMV is the Subject Matter Validator role. Lead means you were the Case Lead.'),
        ''.join('<tr><th scope="row"><b>%s</b><span class="vd-k">%s</span></th><td data-l="Role">%s</td><td data-l="Status">%s</td><td>%s</td></tr>' % (t, c, r, s, x) for c, t, r, s, x in CASES))
REPORT = cp_cases() + wdlg('Report an incorrect record', '''<label class="ws-fl2"><span>Case</span><span class="ra-sel nt">VAL-2026-0058 · Intro to Bookkeeping%s</span></label><span class="ws-fl">What’s wrong?</span><div class="vl-opts pf-rs" role="radiogroup">%s</div>
<label class="ws-fl2"><span>Details</span><textarea class="ds-in ws-fd" rows="3">I completed and submitted this review before the case was withdrawn. It shows as declined.</textarea></label><p class="as-fn">%sRecords under review don’t change your rank until they’re confirmed.</p>''' % (
    ic('chev', 14), ''.join('<span class="ds-opt qu-rd%s" role="radio" aria-checked="%s" tabindex="0"><span class="qu-dot"></span><span>%s</span></span>' % (' on' if i == 0 else '', 'true' if i == 0 else 'false', t) for i, t in enumerate(['A case is missing or not counted', 'A case is counted twice', 'The complex classification is wrong', 'Other'])), ic('help', 13)),
    ghost('Cancel', 'PRO-004c-QualifyingCases.dc.html', 'sm') + btn('Send report', 'PRO-004c-QualifyingCases.dc.html', 'sm2'), 'PRO-004c-QualifyingCases.dc.html')
ADVANCED = out(emb('', TICK, True), '<span class="ds-tag green lg">%sRank 5 of 5 · 12 Nov 2026</span>' % ck(12), 'You’ve reached Principal',
               'Congratulations on reaching the highest professional rank.',
               '<section class="ds-card vd-card"><div class="vd-ch"><h3>What changes</h3></div><ul class="ws-nx">%s</ul></section>' % ''.join('<li>%s<span>%s</span></li>' % (ck(11), t) for t in ['Your new rank appears on your Validator Profile.', 'You may be eligible for more advanced assignments, subject to your verified expertise.', 'Your rank is considered when choosing the Case Lead.', 'Your active case teams stay the same; the new rank applies to future assignments.']),
               btn('View Career Progression', 'PRO-003-Overview.dc.html'), '<a href="VP-01-Overview.dc.html">View my profile</a>')
HIST = [('Principal Validator', '12 Nov 2026', 'From Senior · 162 cases · VPS 90.0 · 44 complex · 12 mentorship'), ('Senior Validator', '14 Jul 2026', 'From Professional · 75 cases · VPS 85.5'),
        ('Professional Validator', '3 Mar 2026', 'From Associate · 30 cases · VPS 81.2'), ('Associate Validator', '18 Nov 2025', 'From Junior · 10 cases · VPS 78.4'), ('Junior Validator', '2 Sep 2025', 'Qualified as a Subject Matter Validator')]
RANKHIST = back('PRO-003-Overview.dc.html', 'Career Progression') + head('', 'Rank history', 'Every rank change, with the evidence used.', '') + '''
<section class="ds-card vd-card ob-in2"><div class="vd-ch"><h3>5 rank changes</h3>%s</div><ol class="cp-rh2">%s</ol></section>''' % (tip('Ranks don’t drop automatically if your VPS dips. Serious conduct or competency issues follow a separate review.'),
    ''.join('<li class="%s"><i>%s</i><div><b>%s</b><small>%s</small></div><span>%s</span></li>' % ('n' if i == 0 else '', ic('badge', 14) if i == 0 else ck(11), r, e, d) for i, (r, d, e) in enumerate(HIST)))
KS = [('ov', cp_principal()), ('assoc', cp_assoc()), ('pending', cp_assoc(True)), ('restricted', cp_hold()), ('unavail', cp_principal('unavail')),
      ('req', cp_requirements()), ('path', cp_path()), ('cases', cp_cases()), ('report', REPORT), ('adv', ADVANCED), ('hist', RANKHIST)]
write('Career.dc.html', doc('Validator · Career Progression · shared source', BASE, shell('Career Progression', BADGES, states(KS, 'ov'), 'Career Progression'),
      sjs('k', [k for k, _ in KS], 'ov', {'ov': 'ok', 'adv': 'ok', 'restricted': 'gy', 'unavail': 'am', 'pending': 'gy'}), (1440, 1100)))

# ================================================================ My Qualifications
QA = [('Business &amp; Finance → Financial Management', 'Subject Matter Validator', '91', 'Up to Advanced', tagv('Authorized', 'green'), 'target', 'QUAL-008-Details.dc.html'),
      ('Technology → Data &amp; Analytics', 'Subject Matter Validator', '86', 'Up to Intermediate', tagv('Authorized', 'green'), 'target', '#')]
QP = [('Business &amp; Finance → Corporate Finance', 'Subject Matter Validator · requested', 'Pending', 'Intermediate', '<span class="ds-tag line"><i class="vd-pul gy"></i>Under verification</span>', 'target', 'QUAL-006-Verification.dc.html'),
      ('Education → Business Education', 'Educational Validator · was authorized', '78', 'Foundation', '<span class="ds-tag amber">Expired</span>', 'path', '#')]
def qrow(t, r, c, lvl, st, icn, h):
    return '<a class="qu-r" href="%s">%s<div><b>%s</b><small>%s</small></div><div class="qu-m"><small>Competency</small><b>%s%s</b></div><div class="qu-m"><small>Level</small><b>%s</b></div>%s%s</a>' % (
        h, chip_ic(icn), t, r, c, '' if c == 'Pending' else '<i>/100</i>', lvl, st, ic('chev', 16))
QLIST = head('Career Progression', 'My Qualifications', 'Your verified expertise and authorizations.', ghost('Qualification history', 'QUAL-009-History.dc.html', 'sm')) + '''
<section class="ds-card pf-career ob-in2">%s<div><span class="vd-k">Current career rank</span><b>Principal Validator · rank 5 of 5</b><small>Independent of your domain qualifications.</small></div><a class="ds-link sm" href="PRO-003-Overview.dc.html">Career Progression</a></section>
<section class="ds-card vd-card ob-in2"><div class="vd-ch"><h3>Authorized</h3><span class="vd-k">2 qualifications</span></div><div class="qu-l">%s</div></section>
<section class="ds-card vd-card ob-in3"><div class="vd-ch"><h3>Pending and inactive</h3>%s</div><div class="qu-l">%s</div></section>
<section class="ds-card mv-due cal-cn0 ob-in4">%s<div><b>Expand your qualifications</b><small>Add a validation role, domain or specialisation to qualify for more assignments. You won’t repeat onboarding.</small></div>%s</section>''' % (
    chip_ic('badge', 'ok'), ''.join(qrow(*q) for q in QA), tip('A request in progress doesn’t add to the cases you can be assigned.'), ''.join(qrow(*q) for q in QP), chip_ic('plus'), btn('Explore expansion', 'QUAL-002-Expand.dc.html', 'sm2'))
EXP = back('QUAL-001-MyQualifications.dc.html', 'My Qualifications') + '''<div class="as-dc"><div class="as-dm"><div class="ob-in"><span class="vd-k">Expand qualifications</span><h1 class="vd-h1">What would you like to add?</h1><p class="vd-sub">Options come from Credalio’s competency map. Combinations you already hold aren’t shown.</p></div>
<section class="ds-card vd-card ob-in2"><div class="as-sh"><i>1</i><div><h3>Type</h3></div></div><div class="qu-ty">%s</div></section>
<section class="ds-card vd-card ob-in3"><div class="as-sh"><i>2</i><div><h3>Details</h3></div></div><div class="qu-fd">%s</div></section></div>
<div class="as-mb"><span class="as-nb as-mn">Corporate Finance · Intermediate</span>%s</div><aside class="ds-card as-sum ob-in2"><span class="vd-k">Your request</span><b class="as-ct">Corporate Finance</b>%s%s%s</aside></div>''' % (
    ''.join('<span class="ds-opt qu-rd%s" role="radio" aria-checked="%s" tabindex="0"><span class="qu-dot"></span><span><b>%s</b><small>%s</small></span></span>' % (' on' if i == 1 else '', 'true' if i == 1 else 'false', a, b) for i, (a, b) in enumerate(
        [('New validation role', 'For example, a Subject Matter Validator also qualifies as an Assessment Validator.'), ('New domain or specialisation', 'For example, a Financial Management SMV adds Corporate Finance.'), ('Higher competency level', 'Review more advanced content in a domain you hold.')])),
    ''.join('<label class="ws-fl2"><span>%s</span><span class="ra-sel nt">%s%s</span></label>' % (a, b, ic('chev', 14)) for a, b in [('Validation role', 'Subject Matter Validator'), ('Industry / domain', 'Business &amp; Finance'), ('Specialisation', 'Corporate Finance'), ('Competency level', 'Intermediate')]),
    btn('See requirements', 'QUAL-003-Requirements.dc.html', 'sm2'), kv([('Role', 'Subject Matter Validator'), ('Domain', 'Business &amp; Finance'), ('Level', 'Intermediate')]), btn('See requirements', 'QUAL-003-Requirements.dc.html'), ghost('Save as draft', '#', 'sm'))
REQS = [('Identity verification', 'Previously completed', 'd'), ('Validator orientation', 'Previously completed', 'd'), ('Professional evidence', 'Relevant education, credentials or work experience · required', 'n'),
        ('Domain competency assessment', 'Corporate Finance knowledge and applied judgement · pass mark 70/100', ''), ('Specialist review', 'Final check of the requested scope · by Credalio', '')]
QREQ = back('QUAL-002-Expand.dc.html', 'Expand qualifications') + head('Corporate Finance · Subject Matter Validator · Business &amp; Finance · Intermediate', 'Qualification requirements', 'Already-verified items are reused, so you won’t redo them.', '<span class="ds-tag blue lg">New request</span>') + '''
<section class="ds-card vd-card ob-in2">%s</section><div class="ws-acts ob-in3">%s%s</div>''' % (tl(REQS), ghost('Back', 'QUAL-002-Expand.dc.html', 'sm'), btn('Start with evidence', 'QUAL-004-Evidence.dc.html'))
def evidence(updated=False):
    certs = [('ACCA · Financial Management (F9)', 'ACCA · 2019 · finance lead, retail group, 6 years', ['Financial reporting', 'Investment appraisal'], tagv('No expiry', 'green'), ghost('Edit', '#', 'xs')),
             ('CIMA Certificate in Budgeting', 'CIMA · 2021 · management accountant, Lagos FMCG', ['Budgeting &amp; forecasting'], '<span class="ds-tag amber">Expired Oct 2026</span>', ghost('Renew', 'QUAL-004d-Renew.dc.html', 'xs'))]
    if updated: certs.append(('ICAN Budgeting &amp; Forecasting', 'ICAN · Nov 2026 · FP&amp;A lead, Lagos FMCG, 3 years', ['Budgeting &amp; forecasting'], tagv('Valid to Nov 2029', 'green'), ghost('Edit', '#', 'xs')))
    areas = [('Financial reporting', '1 certificate', True), ('Budgeting &amp; forecasting', '1 certificate' if updated else 'Certificate expired', updated), ('Investment appraisal', '1 certificate', True)]
    return back('QUAL-003-Requirements.dc.html', 'Requirements') + head('Corporate Finance · SMV · Intermediate', 'Professional evidence', 'Certificates linked to the areas of expertise for this qualification.', '') + (
        ban('am', 'warn', '<b>Budgeting &amp; forecasting has no valid certificate.</b> Your CIMA certificate expired. Renew it, or add a different certificate.') if not updated else
        '<div class="vx-toast ws-toast">%s<span>ICAN certificate added and linked to Budgeting &amp; forecasting</span></div>' % ck(13)) + '''
<section class="ds-card vd-card qu-arw ob-in2"><div class="vd-ch"><h3>Areas of expertise</h3><span class="vd-k">%s</span></div>%s</section>
<section class="ds-card vd-card ob-in3"><div class="vd-ch"><h3>Your certificates</h3>%s</div><ul class="qu-ce">%s</ul><a class="ws-add" href="QUAL-004b-AddCertificate.dc.html">%s<span>Add a certificate</span></a></section>
<div class="ws-acts ob-in4">%s%s</div>''' % ('3 of 3 covered' if updated else '2 of 3 covered', '<div class="qu-ac">%s</div>' % ''.join('<span class="qu-a%s">%s<b>%s</b><small>%s</small></span>' % ('' if ok else ' x', ck(10) if ok else ic('warn', 11), a, b) for a, b, ok in areas),
        tip('Evidence is visible only to authorized qualification reviewers. A certificate supports your request but doesn’t authorize you on its own.'),
        ''.join('<li>%s<div><b>%s</b><small>%s</small><span class="qu-ar">%s</span></div><span class="qu-cs">%s%s</span></li>' % (chip_ic('cert'), t, s, ''.join('<span class="ds-tag line">%s</span>' % a for a in ars), st, act) for t, s, ars, st, act in certs), ic('plus', 14),
        ghost('Save draft', '#', 'sm'), btn('Continue to assessment', 'QUAL-005-AssessmentIntro.dc.html') if updated else '<span class="ds-btn ev-dis" aria-disabled="true"><span>Continue to assessment</span></span>')
ADDCERT = back('QUAL-004-Evidence.dc.html', 'Professional evidence') + '''<div class="as-dc"><div class="as-dm"><div class="ob-in"><span class="vd-k">Add a certificate · step 3 of 5</span><h1 class="vd-h1">Which areas does this certificate support?</h1><p class="vd-sub">Areas for Corporate Finance · Subject Matter Validator.</p></div>
<ol class="qu-steps ob-in2">%s</ol><section class="ds-card vd-card ob-in2"><div class="vl-opts qu-ty">%s</div></section></div>
<div class="as-mb"><span class="as-nb as-mn">1 area selected</span>%s</div><aside class="ds-card as-sum ob-in2"><span class="vd-k">Certificate</span><b class="as-ct">ICAN Budgeting &amp; Forecasting</b>%s%s</aside></div>''' % (
    ''.join('<li class="%s"><i>%s</i><span>%s</span></li>' % ('d' if i < 2 else ('n' if i == 2 else ''), ck(10) if i < 2 else i + 1, s) for i, s in enumerate(['Upload', 'Expiry', 'Areas of expertise', 'Experience', 'Review'])),
    ''.join('<span class="ds-opt%s" role="checkbox" aria-checked="%s" tabindex="0"><span class="vo-cbx">%s</span><span><b>%s</b><small>%s</small></span></span>' % (' on' if a == 'Budgeting &amp; forecasting' else '', 'true' if a == 'Budgeting &amp; forecasting' else 'false', ck(11), a, b) for a, b in [
        ('Financial reporting', '1 certificate so far'), ('Budgeting &amp; forecasting', 'No valid certificate yet'), ('Investment appraisal', '1 certificate so far')]),
    btn('Continue', 'QUAL-004c-Updated.dc.html', 'sm2'), kv([('Issuer', 'ICAN'), ('Issued', 'Nov 2026'), ('Valid to', 'Nov 2029')]), btn('Continue', 'QUAL-004c-Updated.dc.html'))
RENEW = evidence() + wdlg('Renew certificate', '''<p class="as-p">Upload the renewed version of <b>CIMA Certificate in Budgeting</b>. Its areas of expertise and experience stay linked.</p>
<div class="qu-file">%s<div><b>renewed_certificate.pdf</b><small>0.5 MB · uploaded</small></div>%s</div><p class="as-nb ok pf-ck">%s<span>We found a new expiry date: <b>31 Dec 2029</b>. Change it if it’s wrong.</span></p>
<label class="ws-fl2"><span>Expiry date</span><input class="ds-in" value="31 Dec 2029"></label>''' % (chip_ic('file'), ghost('Replace', '#', 'xs'), ck(12)),
    ghost('Cancel', 'QUAL-004-Evidence.dc.html', 'sm') + btn('Save renewal', 'QUAL-004-Evidence.dc.html', 'sm2'), 'QUAL-004-Evidence.dc.html')
AINTRO = back('QUAL-004c-Updated.dc.html', 'Professional evidence') + head('Subject Matter Validator · Intermediate', 'Corporate Finance competency assessment', 'Knowledge and applied-judgement questions, then a short practical review exercise.', '<span class="vl-pzc qu-pz">%s<span>Nova paused during assessments</span></span>' % nova_av('xs')) + '''
<div class="ra-facts qu-f ob-in2">%s</div>
<section class="ds-card vd-card ob-in3"><div class="vd-ch"><h3>Before you start</h3></div><ul class="ra-ru">%s</ul></section><div class="ws-acts ob-in4">%s%s</div>''' % (
    ''.join('<div><b>%s</b><span>%s</span><small>%s</small></div>' % f for f in [('24', 'questions', 'Knowledge + applied judgement'), ('45', 'minutes', 'Time limit'), ('70/100', 'to pass', 'Pass mark'), ('1', 'practical exercise', 'A short review task')]),
    ''.join('<li><span class="ra-ri">%s</span><span>%s</span></li>' % (ic(i, 16), t) for i, t in [('check', 'Permitted: a calculator and your own notes.'), ('lock', 'Not permitted: other people or AI tools.'), ('send', 'Your progress saves if you lose connection.'), ('clock', 'Retakes: after 14 days, up to 3 attempts.')]),
    ghost('Not now', 'QUAL-001-MyQualifications.dc.html', 'sm'), btn('Start assessment', 'QUAL-005b-Question.dc.html'))
QGRID = ''.join('<a class="ra-n%s" href="#" aria-label="Question %d">%d%s</a>' % ((' c' if k == 7 else (' a' if k < 7 and k != 4 else '')) + (' f' if k == 4 else ''), k, k, '<i></i>' if k == 4 else '') for k in range(1, 25))
QUESTION = '''<div class="ra-x"><section class="ds-card ra-q ob-in"><div class="ra-qh"><span class="vl-k">Question 7 of 24 · applied judgement</span></div><p class="ra-stem">A lesson’s worked example evaluates a $120,000 machine with cash inflows of $35,000 a year for 4 years, using a 12%% hurdle rate. The lesson concludes “Accept”. Which conclusion is technically correct?</p><p class="ra-hint">Select one answer</p>
<div class="vl-opts">%s</div><div class="ra-qf"><a class="ds-ghost sm" href="#">Previous</a><span class="ra-qt"><button type="button" class="ra-fl" aria-pressed="false">%s<span>Flag for review</span></button></span>%s</div></section>
<aside class="ds-card ra-nav ob-in2" aria-label="Questions"><div class="ra-nh"><b>Questions</b><small>5 of 24 answered · 1 flagged</small></div><div class="ra-bar"><i style="width: 21%%"></i></div><div class="ra-grid">%s</div><div class="ra-lg"><span><i class="a"></i>Answered</span><span><i class="f"></i>Flagged</span><span><i></i>Not answered</span></div><p class="ra-nova">%sNova is off during the assessment</p></aside></div>''' % (
    ''.join('<span class="ds-opt%s" role="radio" aria-checked="%s" tabindex="0"><b class="vl-l">%s</b><span>%s</span></span>' % (' on' if l == 'B' else '', 'true' if l == 'B' else 'false', l, t) for l, t in [
        ('A', 'Accept: the payback period is under 4 years'), ('B', 'Reject: the NPV at the 12% hurdle rate is negative'), ('C', 'Accept: the accounting rate of return exceeds 12%'), ('D', 'Defer: the IRR can’t be calculated from these figures')]),
    vb6.FLAG, btn('Next question', 'QUAL-005c-Result.dc.html', 'sm2'), QGRID, nova_av('xs'))
RESULT = out(emb('', TICK, True), '<span class="ds-tag green lg">%sAssessment passed</span>' % ck(12), 'You scored 86/100',
             'Your evidence and result now go to final verification. Passing doesn’t authorize you on its own.',
             '<div class="ra-sc2">%s<div class="ra-sci"><div><small>Pass mark</small><b>70</b></div><div><small>Practical</small><b>Passed</b></div><div><small>Next</small><b>Verification</b></div></div></div>' % ring(86, '86', '/ 100', 'qur', 112, True)
             + '<section class="ra-bd"><div class="ra-bdh"><b>How you did by topic</b></div><ul><li class="l3"><span class="ra-bt">Capital budgeting</span><span class="ra-mtr" aria-hidden="true"><i></i><i></i><i></i></span><span class="ra-bw">Strong</span></li><li class="l3"><span class="ra-bt">Working capital</span><span class="ra-mtr" aria-hidden="true"><i></i><i></i><i></i></span><span class="ra-bw">Strong</span></li><li class="l2"><span class="ra-bt">Cost of capital</span><span class="ra-mtr" aria-hidden="true"><i></i><i></i><i></i></span><span class="ra-bw">Good</span></li></ul></section>',
             btn('Track verification', 'QUAL-006-Verification.dc.html'), '')
RETAKE = out(emb('am', ic('quiz', 28)), '<span class="ds-tag amber lg">Not passed this time</span>', 'You scored 64/100',
             'You need 70 to pass. You can retake from 4 Dec 2026 · attempt 2 of 3.',
             '<section class="ra-bd"><div class="ra-bdh"><b>How you did by topic</b></div><ul><li class="l1"><span class="ra-bt">Capital budgeting</span><span class="ra-mtr" aria-hidden="true"><i></i><i></i><i></i></span><span class="ra-bw">Review recommended</span></li><li class="l3"><span class="ra-bt">Working capital</span><span class="ra-mtr" aria-hidden="true"><i></i><i></i><i></i></span><span class="ra-bw">Strong</span></li></ul></section>',
             btn('Back to My Qualifications', 'QUAL-001-MyQualifications.dc.html'), '<a href="#">Corporate Finance study guide</a><a href="QUAL-009-History.dc.html">Qualification history</a>')
VSTEPS = [('Qualification request submitted', '18 Nov', 'd'), ('Professional evidence verified', '19 Nov', 'd'), ('Competency assessment · 86/100', '20 Nov', 'd'), ('Final authorization verification', 'With the specialist reviewer · usually 3–5 working days', 'w')]
def verif(more=False):
    extra = '''%s<section class="ds-card vd-card ob-in3"><div class="vd-ch"><h3>Add evidence</h3></div><label class="ws-fl2"><span>Description</span><textarea class="ds-in ws-fd" rows="2">Capital investment appraisal for 3 new store sites (2023). Summary attached.</textarea></label><a class="ws-add" href="#">%s<span>Drop a file or browse</span></a><div class="ws-da">%s</div></section>''' % (
        ban('am', 'warn', '<b>The reviewer needs one more item:</b> evidence of investment appraisal work at Intermediate level, for example a project summary or reference letter. You won’t restart the request.'), ic('upload', 14), btn('Send evidence', 'QUAL-006-Verification.dc.html', 'sm2')) if more else ''
    return back('QUAL-001-MyQualifications.dc.html', 'My Qualifications') + head('Request QUAL-1042 · SMV · Business &amp; Finance · Intermediate', 'Corporate Finance verification', 'Expected decision by 27 Nov. You can keep accepting assignments within your existing authorizations meanwhile.',
        '<span class="ds-tag amber lg">More evidence needed</span>' if more else '<span class="ds-tag line lg"><i class="vd-pul gy"></i>Under verification</span>') + extra + '<section class="ds-card vd-card ob-in2">%s</section>' % tl(VSTEPS if not more else VSTEPS[:3] + [('Final authorization verification', 'Waiting for your evidence', 'am')])
def decision(kind):
    if kind == 'ok':
        return out(emb('', TICK, True), '<span class="ds-tag green lg">%sAuthorization approved</span>' % ck(12), 'Corporate Finance is approved', 'It’s now part of what you can be assigned.',
                   kv([('Domain', 'Business &amp; Finance → Corporate Finance'), ('Authorized level', 'Intermediate'), ('Career rank', 'Principal Validator (unchanged)')]) + '<p class="as-fn as-c">%sThis doesn’t include Advanced Corporate Finance or other finance specialisations.</p>' % ic('help', 13),
                   btn('View authorization details', 'QUAL-008-Details.dc.html'), '<a href="QUAL-001-MyQualifications.dc.html">My Qualifications</a>')
    if kind == 'lim':
        return out(emb('', TICK), '<span class="ds-tag green lg">%sApproved · limited scope</span>' % ck(12), 'Part of your request is approved', 'You can be assigned Corporate Finance cases within this scope.',
                   kv([('Authorized level', 'Foundation (requested Intermediate)'), ('Limits', 'Investment appraisal topics excluded until further evidence')]) + '<p class="as-nb am qu-ln">%s<span>To lift the limit, add investment appraisal evidence to this request.</span></p>' % ic('warn', 14), btn('View authorization details', 'QUAL-008-Details.dc.html'), '<a href="QUAL-001-MyQualifications.dc.html">My Qualifications</a>')
    return out(emb('gy', ic('x', 28)), '<span class="ds-tag line lg">Not authorized</span>', 'Not authorized this time', 'The evidence didn’t show applied Intermediate-level corporate finance work.',
               kv([('Existing authorizations', 'Unchanged'), ('Career rank', 'Unchanged'), ('Apply again', 'From 27 Dec 2026, with new evidence')]), btn('Back to My Qualifications', 'QUAL-001-MyQualifications.dc.html'), '<a href="#">See reviewer feedback</a><a href="PER-006b-NewRequest.dc.html">Request a review</a>')
DETAILS = back('QUAL-001-MyQualifications.dc.html', 'My Qualifications') + head('Subject Matter Validator · Business &amp; Finance', 'Financial Management authorization', 'What you can be assigned under this qualification.', tagv('Authorized', 'green')) + '''
%s<div class="ob-in2">%s</div><p class="as-fn ob-in3">%sYou may be considered for cases that match this authorization, subject to assignment requirements, availability and conflicts of interest.</p>''' % (
    ban('am', 'clock', '<b>Review due 30 Dec 2026.</b> We’ll ask for any updated evidence in December. Your authorization stays active until then.'),
    card('Authorization', kv([('Domain', 'Business &amp; Finance → Financial Management'), ('Role', 'Subject Matter Validator'), ('Levels', 'Up to Advanced'), ('Permitted services', 'Standard validation · course updates'), ('Review date', '30 Dec 2026')]), '<span class="qu-cp">Verified competency <b>91</b><i>/100</i></span>'), ic('help', 13))
QH = [('20 Nov 2026', 'Assessment · Corporate Finance · 86/100', tagv('Passed', 'green')), ('18 Nov 2026', 'Request · Corporate Finance · SMV · Intermediate', '<span class="ds-tag line">Under verification</span>'),
      ('31 Oct 2026', 'Business Education · EV · Foundation', '<span class="ds-tag amber">Expired</span>'), ('4 Jun 2026', 'Data &amp; Analytics · SMV · Intermediate', tagv('Authorized', 'green')),
      ('2 Mar 2026', 'Financial Management · SMV · Advanced', tagv('Level raised', 'green')), ('15 Jan 2026', 'Business Education · EV · Foundation', tagv('Authorized', 'green')),
      ('2 Sep 2025', 'Financial Management · SMV · Intermediate · initial qualification', tagv('Authorized', 'green'))]
QHIST = back('QUAL-001-MyQualifications.dc.html', 'My Qualifications') + head('', 'Qualification history', 'Requests, assessments, evidence reviews and decisions.', '') + '''
<section class="ds-card ob-in2 as-lt"><table class="ra-tb pf-t"><thead><tr><th>Event</th><th>Date</th><th>Outcome</th></tr></thead><tbody>%s</tbody></table></section><p class="as-fn ob-in3">%sRank changes are recorded separately in <a class="ds-link sm" href="PRO-005b-RankHistory.dc.html">Rank history</a>.</p>''' % (
    ''.join('<tr><th scope="row"><b>%s</b></th><td data-l="Date">%s</td><td>%s</td></tr>' % (e, d, o) for d, e, o in QH), ic('help', 13))
QS = [('list', QLIST), ('exp', EXP), ('req', QREQ), ('ev', evidence()), ('add', ADDCERT), ('upd', evidence(True)), ('renew', RENEW), ('aintro', AINTRO),
      ('verif', verif()), ('more', verif(True)), ('ok', decision('ok')), ('lim', decision('lim')), ('no', decision('no')), ('det', DETAILS), ('hist', QHIST)]
write('Quals.dc.html', doc('Validator · My Qualifications · shared source', BASE, shell('Career Progression', BADGES, states(QS, 'list'), 'My Qualifications'),
      sjs('q', [k for k, _ in QS], 'list', {'ok': 'ok', 'more': 'am', 'ev': 'am', 'no': 'gy', 'verif': 'gy'}), (1440, 1100)))

EXS = [('q', QUESTION), ('res', RESULT), ('retake', RETAKE)]
EXR = '<div class="ra-br"><span class="ra-sv">%sSaved</span><span class="ra-tm" role="timer" aria-label="Time left">%s<b>32:10</b><small>left</small></span></div>' % (ck(12), ic('clock', 15))
EXJS = sjs('q', [k for k, _ in EXS], 'q', {'res': 'ok', 'retake': 'am'}).replace("v.rootCls = '';", "v.rootCls = 'v-app' + (s === 'q' ? ' ra-exam' : '');")
write('QualExam.dc.html', doc('Validator · competency assessment · focus · shared source', (vb6.XBASE + open(os.path.join(HERE, 'vb7.css')).read() + open(os.path.join(HERE, 'vb8a.css')).read() + open(os.path.join(HERE, 'vb10.css')).read() + open(os.path.join(HERE, 'vb11.css')).read()).replace('.vf-main:has(.ra-scrim){isolation:auto}', ''),
      focus('Corporate Finance competency assessment', 'Subject Matter Validator · Intermediate · attempt 1 of 3', '<sc-if value="{{s_q}}" hint-placeholder-val="{{ true }}">%s</sc-if>' % EXR, states(EXS, 'q'), '<sc-if value="{{s_q}}" hint-placeholder-val="{{ true }}"><span class="ra-lk">%sCan’t leave until you submit</span></sc-if>' % ic('lock', 13), 'QUAL-001-MyQualifications.dc.html'), EXJS, (1440, 1000)))

B = [('PRO-003-Overview', 'Career Progression · Principal', 'Career', {'k': 'ov'}), ('PRO-003b-InProgress', 'Career Progression · in progress (Associate example)', 'Career', {'k': 'assoc'}),
     ('PRO-003c-VerificationPending', 'Career Progression · verification pending', 'Career', {'k': 'pending'}), ('PRO-003d-Restricted', 'Career Progression · advancement on hold (Senior example)', 'Career', {'k': 'restricted'}),
     ('PRO-003e-DataUnavailable', 'Career Progression · data unavailable', 'Career', {'k': 'unavail'}), ('PRO-004-Requirements', 'Advancement requirements', 'Career', {'k': 'req'}),
     ('PRO-004b-PrincipalPath', 'Path to Principal (Senior example)', 'Career', {'k': 'path'}), ('PRO-004c-QualifyingCases', 'Qualifying cases', 'Career', {'k': 'cases'}),
     ('PRO-004d-ReportRecord', 'Report an incorrect record', 'Career', {'k': 'report'}), ('PRO-005-Advanced', 'You’ve advanced', 'Career', {'k': 'adv'}), ('PRO-005b-RankHistory', 'Rank history', 'Career', {'k': 'hist'}),
     ('QUAL-001-MyQualifications', 'My Qualifications', 'Quals', {'q': 'list'}), ('QUAL-002-Expand', 'Expand qualifications', 'Quals', {'q': 'exp'}), ('QUAL-003-Requirements', 'Qualification requirements', 'Quals', {'q': 'req'}),
     ('QUAL-004-Evidence', 'Professional evidence · certificate expired', 'Quals', {'q': 'ev'}), ('QUAL-004b-AddCertificate', 'Add a certificate', 'Quals', {'q': 'add'}),
     ('QUAL-004c-Updated', 'Professional evidence · all areas covered', 'Quals', {'q': 'upd'}), ('QUAL-004d-Renew', 'Renew certificate', 'Quals', {'q': 'renew'}),
     ('QUAL-005-AssessmentIntro', 'Competency assessment · intro', 'Quals', {'q': 'aintro'}), ('QUAL-005b-Question', 'Competency assessment · question', 'QualExam', {'q': 'q'}),
     ('QUAL-005c-Result', 'Competency assessment · passed', 'QualExam', {'q': 'res'}), ('QUAL-005d-RetakeVariant', 'Competency assessment · not passed', 'QualExam', {'q': 'retake'}),
     ('QUAL-006-Verification', 'Verification status', 'Quals', {'q': 'verif'}), ('QUAL-006b-MoreEvidence', 'Verification · more evidence needed', 'Quals', {'q': 'more'}),
     ('QUAL-007-Approved', 'Authorization approved', 'Quals', {'q': 'ok'}), ('QUAL-007b-Limited', 'Approved with limited scope', 'Quals', {'q': 'lim'}), ('QUAL-007c-NotAuthorized', 'Not authorized', 'Quals', {'q': 'no'}),
     ('QUAL-008-Details', 'Authorization details', 'Quals', {'q': 'det'}), ('QUAL-009-History', 'Qualification history', 'Quals', {'q': 'hist'})]
H = json.load(open(os.path.join(HERE, 'vb11_h.json'))) if os.path.exists(os.path.join(HERE, 'vb11_h.json')) else {}
for code_, title, target, props in B:
    write(code_ + '.dc.html', wrapper(title + ' · Desktop', target, props, 1440, H.get(code_ + '.dc.html', 1100)))
    write(code_ + '-Mobile.dc.html', wrapper(title + ' · Mobile', target, props, 390, H.get(code_ + '-Mobile.dc.html', 1600)))
json.dump([[c, t, p] for c, t, _, p in B], open(os.path.join(HERE, 'vb11_boards.json'), 'w'))
print('ok', len(B), 'boards')
