"""Link 5 · Batch 12: account — Validator Profile (VP-*), Settings (SET-*), Your Assistant / Creio (YA-*), and the help,
earnings and terms pages (HLP, EAR, LEG). Link 5B canvas.

Profile.dc.html    prop v — overview, public preview, edit basics, expertise, qualifications & roles, exit role, role exited,
                   saved, unsaved changes
Settings.dc.html   prop t — account & Validator ID (+ copied, ID card, saved, suspended), security (+ 2FA setup, 2FA on),
                   notifications (+ saved), availability (+ pause, paused), privacy (+ deactivate)
Assistant.dc.html  prop y — home, history, usage detail, allowance detail, choose pack, review, complete, not enough Credits,
                   running low, used up, consent, new validator
Support.dc.html    prop s — help & support, terms & policies · Earnings.dc.html — earnings & payout
"""
import json, os, sys, zlib
os.environ['V5_CANVAS'] = '5b'
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.environ['V5_NOWRITE'] = '1'
import vb4
del os.environ['V5_NOWRITE']
from v5kit import *
import v5kit

BASE = (vb4.BASE + open(os.path.join(HERE, 'vb5.css')).read() + open(os.path.join(HERE, 'vb6.css')).read() + open(os.path.join(HERE, 'vb7.css')).read()
        + open(os.path.join(HERE, 'vb8a.css')).read() + open(os.path.join(HERE, 'vb9.css')).read() + open(os.path.join(HERE, 'vb10.css')).read() + open(os.path.join(HERE, 'vb11.css')).read()
        + open(os.path.join(HERE, 'vb12.css')).read()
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
def dlg(icon, tone, title, text, acts, extra='', backh='#', after=''):
    return '<a class="ra-scrim" href="%s" aria-label="Close"></a><div class="ra-dlg" role="dialog" aria-modal="true" aria-label="%s"><span class="ra-di %s">%s</span><h2>%s</h2><p>%s</p>%s<div class="ra-da">%s</div>%s</div>' % (backh, title, tone, icon, title, text, extra, acts, after)
def wdlg(title, body, acts, backh):
    return '<a class="ra-scrim" href="%s" aria-label="Close"></a><div class="ws-dlg pf-dlg" role="dialog" aria-modal="true" aria-label="%s"><div class="ws-dh"><h2>%s</h2><a class="ds-x sm" href="%s" aria-label="Close">%s</a></div>%s<div class="ws-da">%s</div></div>' % (backh, title, title, backh, ic('x', 16), body, acts)
CR = kit.credit()
def toast(t): return '<div class="vx-toast ws-toast">%s<span>%s</span></div>' % (ck(13), t)
def tog(on): return '<span class="cal-tg%s" role="switch" aria-checked="%s" tabindex="0"><i></i></span>' % (' on' if on else '', 'true' if on else 'false')
def sjs(prop, keys, default, tones, root='', after=''):
    return (SHELL_JS + '''var KS = %s;
class Component extends DCLogic {
  renderVals() {
    var s = this.props.%s || '%s', v = {};
    KS.forEach(function (k) { v['s_'.concat(k)] = k === s; });
    v.tone = %s[s] || 'cb'; v.rootCls = '';
    /*ROOT*/
    shellVals(this, v);
    /*AFTER*/
    return v;
  }
}''' % (json.dumps(keys), prop, default, json.dumps(tones))).replace('/*ROOT*/', root).replace('/*AFTER*/', after)
def states(S, default):
    return ''.join('<sc-if value="{{s_%s}}" hint-placeholder-val="{{ %s }}">%s</sc-if>' % (k, 'true' if k == default else 'false', h) for k, h in S)
def tabs(items, on): return '<nav class="as-tb pf-tb vt-tb ob-in" role="tablist">%s</nav>' % ''.join('<a class="%s" href="%s" role="tab">%s</a>' % ('on' if k == on else '', h, t) for k, t, h in items)
def creio(n, cls=''): return '<span class="ya-c %s">%s<b>%s</b><small>Creio</small></span>' % (cls, COIN('yac%d' % (zlib.crc32((str(n) + cls).encode()) % 9973), 18), n)

# ================================================================ Validator Profile
VTABS = [('ov', 'Overview', 'VP-01-Overview.dc.html'), ('ed', 'Edit basics', 'VP-03-EditBasics.dc.html'), ('ex', 'Expertise &amp; areas', 'VP-04-Expertise.dc.html'), ('qu', 'Qualifications &amp; roles', 'VP-08-Qualifications.dc.html')]
def vphead(on, strip=None):
    return head('Validator', 'Validator Profile', 'How creators see you on their validation cases.', strip if strip is not None else ghost('Preview as creator', 'VP-02-PublicPreview.dc.html', 'sm')) + tabs(VTABS, on)
ROLES_V = [('Subject Matter · Financial Management', 'Business &amp; Finance → Financial Management', 'Advanced', tagv('Authorized', 'green'), '30 Dec 2027'),
           ('Subject Matter · Data &amp; Analytics', 'Technology → Data &amp; Analytics', 'Intermediate', tagv('Authorized', 'green'), '30 Jun 2027'),
           ('Subject Matter · Corporate Finance', 'Business &amp; Finance → Corporate Finance', 'Intermediate', '<span class="ds-tag line"><i class="vd-pul gy"></i>In review</span>', 'Decision by 27 Nov'),
           ('Educational · Business Education', 'Education → Business Education', 'Foundation', '<span class="ds-tag amber">Expired</span>', '31 Oct 2026')]
def vhero(done=False):
    return '''<section class="ds-card vd-focus vp-hero ob-in2"><img class="vp-av" src="%s" alt=""><div class="vp-hi"><h2>Ada O.</h2><p>Finance and data lead · 8+ years · Lagos, Nigeria (WAT)</p><div class="vp-tg"><span class="ds-tag green">%sPrincipal Validator</span><span class="ds-tag line">Subject Matter</span><span class="ds-tag line">Financial Management</span><span class="ds-tag line">Data &amp; Analytics</span></div></div>
<div class="vp-pc">%s<div><b>Profile %s</b><small>%s</small></div></div></section>''' % (ME, ck(10), ring(100 if done else 80, '100%' if done else '80%', 'complete', 'vpr%s' % done, 92, done), 'complete' if done else 'completeness', 'Creators see your full profile' if done else 'Add a bio to reach 100%')
BADGESL = [('badge', 'Identity verified', 'Earned 20 Nov 2025', True), ('play', 'Orientation complete', 'Earned 24 Nov 2025', True), ('badge', 'Principal Validator', 'Reached 12 Nov 2026', True), ('target', '100 validations', '162 completed', True)]
def vp_overview(done=False, t=''):
    bio = '<p class="as-p">I review finance and data courses for accuracy and real-world relevance. I focus on whether learners can actually use what they’re taught.</p>' if done else \
        '<div class="vp-emp">%s<span>No bio yet. Tell creators what you focus on when you review.</span>%s</div>' % (ic('edit', 16), ghost('Add a bio', 'VP-03-EditBasics.dc.html', 'xs'))
    return vphead('ov') + vhero(done) + '''<div class="vd-two ob-in3">%s%s</div><div class="vd-two ob-in3">%s%s</div><div class="ob-in4">%s</div>%s''' % (
        card('About', bio + kv([('Languages', 'English (fluent) · Yoruba (native)'), ('Time zone', 'Africa/Lagos · WAT')]), '<a class="ds-link sm" href="VP-03-EditBasics.dc.html">Edit</a>', 'vp-ab'),
        card('Badges', '<ul class="vp-bg">%s</ul>' % ''.join('<li>%s<div><b>%s</b><small>%s</small></div></li>' % (chip_ic(i, 'ok'), a, b) for i, a, b, e in BADGESL), '<span class="vd-k">4 earned · shown to creators</span>'),
        card('Expertise &amp; areas', kv([('Industries', 'Business &amp; Finance · Technology'), ('Domains', 'Financial Management · Data &amp; Analytics'), ('Skills', 'Budgeting · SQL · BI dashboards · Data storytelling'), ('Experience', '8+ years')]), '<a class="ds-link sm" href="VP-04-Expertise.dc.html">Edit</a>'),
        card('Credentials', '<ul class="qu-ce">%s</ul>' % ''.join('<li>%s<div><b>%s</b><small>%s</small></div></li>' % (chip_ic('cert'), a, b) for a, b in [('ACCA · Financial Management (F9)', 'ACCA · 2019'), ('BSc Statistics', 'University of Lagos · 2014'), ('Google Data Analytics Certificate', 'Google · 2021')]), '<a class="ds-link sm" href="QUAL-004-Evidence.dc.html">Manage</a>'),
        card('Qualifications &amp; roles', '<ul class="vp-rl vp-rl2">%s</ul>' % ''.join('<li><b>%s</b><span>%s · %s</span>%s</li>' % (r, d, l, s) for r, d, l, s, v in ROLES_V), '<a class="ds-link sm" href="VP-08-Qualifications.dc.html">View all</a>'), t)
PREVIEW = '''<div class="ws-ban cb vp-pb ob-in"><span class="ra-bi">%s</span><span><b>Preview</b> · this is what creators see on their validation case.</span>%s</div>
<section class="ds-card vp-pub ob-in2"><img class="vp-av lg" src="%s" alt=""><h2>Ada O.</h2><p>Finance and data lead · 8+ years · English, Yoruba</p><div class="vp-tg c"><span class="ds-tag green">%sPrincipal Validator</span><span class="ds-tag line">Credalio Validator</span></div>
<div class="vp-st"><div><b>162</b><small>Validations completed</small></div><div><b>5 of 5</b><small>Career rank</small></div><div><b>4</b><small>Badges earned</small></div></div>
<div class="vp-sk"><span class="vd-k">Authorized areas</span><div>%s</div><span class="vd-k">Skills</span><div>%s</div></div></section>
<p class="as-fn ob-in3">%sNot shown to creators: legal name, email, phone, ID documents, earnings and roles still in review.</p>''' % (
    ic('play', 16), ghost('Exit preview', 'VP-01-Overview.dc.html', 'xs'), ME, ck(10), ''.join('<span class="ds-tag line">%s</span>' % a for a in ['Subject Matter · Financial Management', 'Subject Matter · Data &amp; Analytics']),
    ''.join('<span class="ds-tag line">%s</span>' % a for a in ['Budgeting', 'SQL', 'BI dashboards', 'Data storytelling']), ic('lock', 13))
EDIT = vphead('ed', '') + '''<div class="pf-ce ob-in2"><div class="pf-cm"><section class="ds-card vd-card"><div class="vd-ch"><h3>Basics</h3></div>
<label class="ws-fl2"><span>Display name <small>Shown to creators</small></span><input class="ds-in" value="Ada O."></label>
<label class="ws-fl2"><span>Headline <small>Up to 60 characters</small></span><input class="ds-in" value="Finance and data lead"></label>
<label class="ws-fl2"><span>Bio</span><textarea class="ds-in ws-fd" rows="4">I review finance and data courses for accuracy and real-world relevance. I focus on whether learners can actually use what they’re taught.</textarea><span class="ra-saf"><span>Tell creators what you focus on</span><b>142 / 400</b></span></label>
<div class="ws-da">%s%s</div></section></div><aside class="pf-side">%s</aside></div>''' % (ghost('Cancel', 'VP-10-Unsaved.dc.html', 'sm'), btn('Save changes', 'VP-09-Saved.dc.html', 'sm2'),
    card('Private', kv([('Legal name', 'Ada Ononuju'), ('Email', 'a•••@ononuju.com'), ('Identity', 'Verified 20 Nov 2025')]) + '<p class="as-fn">%sChange these in <a class="ds-link sm" href="SET-001-Account.dc.html">Settings → Account</a>.</p>' % ic('lock', 13)))
EXPERT = vphead('ex', '') + '''%s<div class="vd-two ob-in2">%s%s</div>''' % (
    '<div class="ws-seg vp-seg ob-in2"><a class="on" href="#">Subject Matter</a><a href="#">Educational</a></div>',
    card('Approved scope', '<ul class="qu-ae">%s</ul><a class="ws-add" href="QUAL-002-Expand.dc.html">%s<span>Add a domain</span></a>' % (''.join('<li class="ok">%s<b>%s</b><small>%s</small></li>' % (ck(10), a, b) for a, b in [('Financial Management', 'Business &amp; Finance · Advanced'), ('Data &amp; Analytics', 'Technology · Intermediate')]), ic('plus', 14)), '<span class="vd-k">Changes go to review %s</span>' % tip('New domains or roles change what you’re approved to review, so they go to review first. Skills and years save straight away.')),
    card('Skills and experience', '<div class="vp-skl">%s</div><a class="ws-add" href="#">%s<span>Add a skill</span></a><label class="ws-fl2 vp-yr"><span>Years of experience</span><span class="ra-sel nt">8+ years%s</span></label>' % (''.join('<span class="ds-tag line">%s%s</span>' % (a, ic('x', 10)) for a in ['Budgeting', 'SQL', 'BI dashboards', 'Data storytelling']), ic('plus', 14), ic('chev', 14)))) + '<div class="ws-acts ob-in3">%s%s</div>' % (ghost('Cancel', 'VP-01-Overview.dc.html', 'sm'), btn('Save changes', 'VP-09-Saved.dc.html'))
def quals(exiting=False): return vphead('qu', btn('Add a role', 'QUAL-002-Expand.dc.html', 'sm2')) + '''<section class="ds-card ob-in2 as-lt"><table class="ra-tb pf-t"><thead><tr><th>Role and domain %s</th><th>Level</th><th>Valid until</th><th>Status</th></tr></thead><tbody>%s</tbody></table></section>
''' % (
    tip('Update role changes the domains, areas or level a role covers; it goes to review and your current approval stays active. Exit role stops new offers for that role; you finish work you’ve already accepted.'),
    ''.join('<tr><th scope="row"><b>%s</b><small class="vp-sm">%s</small><span class="vp-ac">%s</span></th><td data-l="Level">%s</td><td data-l="Valid until">%s</td><td>%s</td></tr>' % (
        r, d, ('' if (exiting and 'Data' in r) else '<a class="ds-link sm" href="QUAL-006-Verification.dc.html">Track request</a>' if 'In review' in s else '<a class="ds-link sm" href="QUAL-004d-Renew.dc.html">Renew</a>' if 'Expired' in s else '<a class="ds-link sm" href="QUAL-002-Expand.dc.html">Update role</a><a class="ds-link sm" href="VP-08b-ExitRole.dc.html">Exit role</a>'), l, '—' if (exiting and 'Data' in r) else v,
        '<span class="ds-tag line">Exited · 25 Nov</span>' if (exiting and 'Data' in r) else s) for r, d, l, s, v in ROLES_V))
EXIT = quals() + wdlg('Exit Subject Matter · Data &amp; Analytics?', '''<p class="as-p">Here’s what happens when you exit this role:</p><ul class="ws-nx vp-ex">%s</ul>
<label class="ws-fl2"><span>Why are you leaving? <small>Optional</small></span><span class="ra-sel nt">Choose a reason%s</span></label>
<span class="ds-opt on pf-cf" role="checkbox" aria-checked="true" tabindex="0"><span class="vo-cbx">%s</span><span>I understand I’ll need to reapply to validate in this role again.</span></span>''' % (
    ''.join('<li>%s<span>%s</span></li>' % (ic('arrowr', 11), t) for t in ['You have no active cases in this role, so the exit takes effect straight away.', 'You won’t get new offers for this role from now on. Your other roles aren’t affected.', 'To rejoin later you reapply: readiness review, role training and the workspace assessment.']), ic('chev', 14), ck(11)),
    ghost('Keep role', 'VP-08-Qualifications.dc.html', 'sm') + '<a class="vx-danger" href="VP-08c-RoleExited.dc.html">Exit role</a>', 'VP-08-Qualifications.dc.html')
EXITED = quals(True) + toast('You’ve exited Subject Matter · Data &amp; Analytics. Your other roles aren’t affected.')
UNSAVED = EDIT + dlg(ic('edit', 22), 'cb', 'Leave without saving?', 'You have unsaved changes to your basics.', ghost('Keep editing', 'VP-03-EditBasics.dc.html', 'sm') + btn('Save &amp; leave', 'VP-09-Saved.dc.html', 'sm2'), '', 'VP-03-EditBasics.dc.html', '<p class="id-links vp-dl"><a href="VP-01-Overview.dc.html">Discard changes</a></p>')
VS = [('ov', vp_overview()), ('prev', PREVIEW), ('ed', EDIT), ('ex', EXPERT), ('qu', quals()), ('exit', EXIT), ('exited', EXITED), ('saved', vp_overview(True, toast('Profile saved'))), ('unsaved', UNSAVED)]
write('Profile.dc.html', doc('Validator · Validator Profile · shared source', BASE, shell('Validator Profile', BADGES, states(VS, 'ov'), 'Validator Profile'), sjs('v', [k for k, _ in VS], 'ov', {'saved': 'ok'}), (1440, 1100)))

# ================================================================ Settings
STABS = [('acc', 'Account &amp; Validator ID', 'SET-001-Account.dc.html'), ('sec', 'Security', 'SET-002-Security.dc.html'), ('not', 'Notifications', 'SET-003-Notifications.dc.html'), ('av', 'Availability', 'SET-004-Availability.dc.html'), ('pri', 'Privacy &amp; data', 'SET-005-Privacy.dc.html')]
def sthead(on): return head('Account', 'Settings', 'Manage your account, security and how you work on Credalio.', '') + tabs(STABS, on)
QR = '<svg class="st-qr" viewBox="0 0 21 21" aria-hidden="true">%s</svg>' % ''.join('<rect x="%d" y="%d" width="1" height="1"></rect>' % (x, y) for x in range(21) for y in range(21) if ((x * 7 + y * 13 + x * y) % 5 < 2) or (x < 7 and y < 7 and (x in (0, 6) or y in (0, 6) or (2 <= x <= 4 and 2 <= y <= 4))) or (x > 13 and y < 7 and (x in (14, 20) or y in (0, 6) or (16 <= x <= 18 and 2 <= y <= 4))) or (x < 7 and y > 13 and (x in (0, 6) or y in (14, 20) or (2 <= x <= 4 and 16 <= y <= 18))))
def idcard(susp=False):
    return '''<section class="st-id%s ob-in2"><div class="st-idh"><img src="/_blob/13cdc66fd9f8426167a28a70ae01eb0b" alt="" class="st-mk"><span>Credalio Validator ID %s</span>%s</div>
<div class="st-idb"><img class="vp-av" src="%s" alt=""><div><b class="st-no">CRV-4F2K-91QA</b><span>Ada Ononuju · Principal Validator</span><small>Subject Matter · Financial Management (Advanced) · Data &amp; Analytics (Intermediate)</small></div>%s</div>
<div class="st-ida">%s%s%s</div></section>''' % (' sp' if susp else '', tip('Printed on every report and decision you sign, used on the public verification page, and quoted when you contact Support. It never changes with your rank, roles or name.'), '<span class="ds-tag line">Under review</span>' if susp else tagv('Active · verified', 'green'), ME, QR,
        btn('Copy ID', 'SET-001b-Copied.dc.html', 'sm2'), ghost('View ID card', 'SET-001c-IDCard.dc.html', 'sm'), ghost('Download PDF', '#', 'sm'))
def account(t='', susp=False):
    top = ban('gy', 'lock', '<b>Your Validator ID is temporarily suspended</b> while a compliance review is open. Public verification shows “Under review”. Your ID number doesn’t change.', ghost('What this means', '#', 'xs')) if susp else ''
    return sthead('acc') + top + idcard(susp) + '''<div class="ob-in3">%s</div>%s''' % (
        card('Personal details', '<div class="st-kv2">%s%s</div>' % (kv([('Full legal name', 'Ada Ononuju ' + tip('Locked after your identity check on 20 Nov 2025. Request a change below.')), ('Phone', '+234 803 ••• 4417'), ('Email', 'a•••@ononuju.com')]), kv([('Language', 'English (UK)'), ('Time zone', 'Africa/Lagos · WAT (UTC+1)'), ('Member since', 'Sep 2025')])) + '<div class="mv-ln"><a class="ds-link sm" href="SET-001d-Saved.dc.html">Edit details</a><a class="ds-link sm" href="#">Request a legal name change</a></div>'), t)
IDCARD = account() + wdlg('Your Validator ID card', '''<div class="st-card"><div class="st-idh"><img src="/_blob/13cdc66fd9f8426167a28a70ae01eb0b" alt="" class="st-mk"><span>Credalio Validator</span></div><div class="st-cb"><img class="vp-av" src="%s" alt=""><div><b>Ada Ononuju</b><span>Principal Validator</span><b class="st-no">CRV-4F2K-91QA</b></div>%s</div>%s</div>
<p class="as-fn">%sAnyone with the ID or QR code can confirm you’re an active Credalio validator and see your rank and authorized areas, never your personal details or performance scores.</p>''' % (ME, QR, kv([('Status', 'Active · verified'), ('Issued', '20 Nov 2025'), ('Public verification', '<span class="st-url">credalio.com/verify/CRV-4F2K-91QA</span>')]), ic('lock', 13)),
    ghost('Copy verification link', 'SET-001b-Copied.dc.html', 'sm') + btn('Download PDF', '#', 'sm2'), 'SET-001-Account.dc.html')
SESS = [('Chrome · macOS · Lagos', 'This device · active now', True), ('Credalio app · iPhone · Lagos', 'Last active 2 hours ago', False), ('Edge · Windows · Abuja', 'Last active 9 Nov 2026', False)]
def security(on=False):
    rows = [('Email sign-in code', 'Codes go to a•••@ononuju.com', tagv('On', 'green'), ''), ('Two-step verification', 'Authenticator app · required for Principal Validators' if on else 'Add an authenticator app for extra protection', tagv('On', 'green') if on else '<span class="ds-tag amber">Required for your rank</span>', '' if on else btn('Set up', 'SET-002b-2FA.dc.html', 'sm2')),
            ('Recovery codes', '8 single-use codes', '' if on else '<span class="ds-tag line">After setup</span>', ghost('View codes', '#', 'xs') if on else '')]
    return sthead('sec') + (toast('Two-step verification is on. Save your recovery codes.') if on else '') + '''%s%s''' % (
        card('Sign-in', '<ul class="st-ls">%s</ul>' % ''.join('<li><div><b>%s</b><small>%s</small></div>%s%s</li>' % r for r in rows), tip('Secure workspaces sign you out after 30 minutes of inactivity to protect creator content.'), 'ob-in2'),
        card('Active sessions', '<ul class="st-ls">%s</ul>' % ''.join('<li>%s<div><b>%s</b><small>%s</small></div>%s</li>' % (chip_ic('user' if 'app' in a else 'dash'), a, b, '<span class="ds-tag line">Current</span>' if c else ghost('Sign out', '#', 'xs')) for a, b, c in SESS), ghost('Sign out all other sessions', '#', 'xs'), 'ob-in3'))
TWOFA = security() + wdlg('Set up two-step verification', '''<div class="st-2fa"><div><span class="vd-k">1 · Scan with your authenticator app</span><div class="st-qrb">%s</div><small>Can’t scan? Enter key: <b>JBSW Y3DP EHPK 3PXP</b></small></div>
<div><span class="vd-k">2 · Enter the 6-digit code</span><div class="st-code">%s</div></div></div>''' % (QR, ''.join('<span class="%s">%s</span>' % ('f' if d else '', d) for d in ['4', '8', '2', '9', '', ''])),
    ghost('Cancel', 'SET-002-Security.dc.html', 'sm') + '<span class="ds-btn sm2 ev-dis" aria-disabled="true"><span>Verify and turn on</span></span>', 'SET-002-Security.dc.html')
NOTS = [('New assignment invitations', 1, 1, 1), ('Deadlines and reminders', 1, 1, 1), ('Creator replies and corrections', 1, 1, 0), ('Team chat and @mentions', 1, 0, 1), ('Feedback and quality reviews', 1, 1, 0),
        ('Review and dispute updates', 1, 1, 0), ('Career and qualification changes', 1, 1, 0), ('Nova and Creio allowance alerts', 1, 0, 0), ('Credalio news and tips', 0, 1, 0)]
def notifs(saved=False):
    return sthead('not') + '''<section class="ds-card ob-in2 as-lt st-nt"><table class="ra-tb"><thead><tr><th>Notify me about</th><th>In-app</th><th>Email</th><th>Push</th></tr></thead><tbody>%s</tbody></table><p class="as-fn">%sSecurity alerts and required compliance notices can’t be turned off.</p></section>
%s<div class="as-bar cal-sb"><span class="as-bn">%sChanges apply to all your cases.</span>%s</div>%s''' % (
        ''.join('<tr><th scope="row">%s</th>%s</tr>' % (n, ''.join('<td data-l="%s">%s</td>' % (l, tog(v)) for l, v in zip(['In-app', 'Email', 'Push'], vals))) for n, *vals in NOTS), ic('lock', 13),
        card('Quiet hours', '<div class="st-qh"><label class="ws-fl2"><span>From</span><span class="ra-sel nt">21:00%s</span></label><label class="ws-fl2"><span>To</span><span class="ra-sel nt">07:00%s</span></label><label class="ws-fl2"><span>Applies to</span><span class="ra-sel nt">Email and push%s</span></label></div><p class="as-fn">%sUrgent deadline and security alerts still come through.</p>' % (ic('chev', 14), ic('chev', 14), ic('chev', 14), ic('help', 13)), '', 'ob-in3'),
        ic('help', 14), '<span class="ds-btn sm2 ev-dis" aria-disabled="true"><span>Saved</span></span>' if saved else btn('Save preferences', 'SET-003b-Saved.dc.html', 'sm2'), toast('Notification preferences saved').replace('ws-toast', 'ws-toast cal-tt') if saved else '')
def avail(paused=False):
    top = '<section class="ds-card mv-due st-ps ob-in2">%s<div><b>New assignments paused until 5 Jan 2027</b><small>Your active cases continue as normal.</small></div>%s</section>' % (chip_ic('clock', 'am'), btn('Resume now', 'SET-004-Availability.dc.html', 'sm2')) if paused else \
        '<section class="ds-card st-av ob-in2">%s<div><b>Accepting new assignments</b><small>You’re visible for invitations that match your authorizations.</small></div>%s%s</section>' % (chip_ic('check', 'ok'), tagv('Available', 'green'), ghost('Pause new assignments', 'SET-004b-Pause.dc.html', 'sm'))
    return sthead('av') + top + '''<div class="vd-two ob-in3">%s%s</div>''' % (
        card('Capacity', kv([('Maximum active cases', '4 · 3 in use'), ('Hours per week', '10–15 hours')]) + '<span class="vd-k st-wd">Working days</span><div class="st-days">%s</div>' % (''.join('<span class="%s">%s</span>' % ('on' if d not in ('Sat', 'Sun') else '', d) for d in ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'])), '<span class="vd-k">%s<a class="ds-link sm" href="#">Edit</a></span>' % tip('We won’t invite you beyond this. Course updates count as a case.')),
        card('Preferences', kv([('Preferred services', 'Standard validation · course updates'), ('Case Lead', 'Willing to lead'), ('Mentoring', 'Open to mentor new validators'), ('Unavailable dates', '22 Dec 2026 – 4 Jan 2027 · holiday')]) + '<div class="mv-ln"><a class="ds-link sm" href="QUAL-001-MyQualifications.dc.html">My Qualifications</a></div>', '<span class="vd-k">%s<a class="ds-link sm" href="#">Edit</a></span>' % tip('Preferences guide invitations; they don’t widen what you’re authorized to review.')))
PAUSE = avail() + wdlg('Pause new assignments', '''<p class="as-p">You won’t receive new invitations while paused. Your <b>3 active cases</b> and their deadlines aren’t affected.</p>
<div class="st-qh st-q2"><label class="ws-fl2"><span>Pause until</span><span class="ra-sel nt">5 Jan 2027%s</span></label><label class="ws-fl2"><span>Reason <small>Optional</small></span><span class="ra-sel nt">Holiday%s</span></label></div><p class="as-fn">%sPausing doesn’t affect your Validator Performance Score or career progression.</p>''' % (ic('chev', 14), ic('chev', 14), ic('help', 13)),
    ghost('Cancel', 'SET-004-Availability.dc.html', 'sm') + btn('Pause', 'SET-004c-Paused.dc.html', 'sm2'), 'SET-004-Availability.dc.html')
PRIV = [('Show my Validator Profile to creators on my cases', 'Name, rank, badges and authorized areas', True), ('Show my name on public verification', 'If off, verification shows your Validator ID and rank only', True), ('Let Credalio feature my recognition', 'Only with your approval each time', False)]
def privacy():
    return sthead('pri') + '''%s%s<section class="ds-card vd-card st-dz ob-in4"><div class="vd-ch"><h3>Deactivate account</h3></div><p class="as-p">You can deactivate once you have no active cases. Signed reports and audit records are kept as required, linked to your Validator ID.</p>%s</section>''' % (
        card('Profile visibility', '<ul class="st-ls">%s</ul>' % ''.join('<li><div><b>%s</b><small>%s</small></div>%s</li>' % (a, b, tog(o)) for a, b, o in PRIV), '', 'ob-in2'),
        card('Your data', '<ul class="st-ls"><li><div><b>Download my data</b><small>Profile, case history, feedback and performance records (JSON + PDF)</small></div>%s</li><li><div><b>Privacy policy</b><small>How Credalio handles your information</small></div>%s</li></ul>' % (ghost('Request download', '#', 'xs'), ghost('Read', 'LEG-001-Terms.dc.html', 'xs')), '', 'ob-in3'),
        '<div class="st-dla"><a class="ds-ghost sm st-dl" href="SET-005b-Deactivate.dc.html"><span>Deactivate account</span></a><span class="vd-k">Not available while you have 3 active cases</span></div>')
DEACT = privacy() + dlg(ic('warn', 22), 'am', 'You have 3 active cases', 'Finish or hand them back before deactivating. When you deactivate, your Validator ID shows as “Inactive” on verification; signed reports stay on record.',
    ghost('Not now', 'SET-005-Privacy.dc.html', 'sm') + btn('Go to My Validations', 'MV-001-Active.dc.html', 'sm2'),
    '<ul class="st-cs">%s</ul>' % ''.join('<li><b>%s</b><small class="%s">%s</small></li>' % r for r in [('VAL-2026-0084', 'am', 'Due 28 Nov'), ('VAL-2026-0161', 'cb', 'Due 3 Dec'), ('VAL-2026-0152', 'gy', 'Waiting for the team')]), 'SET-005-Privacy.dc.html')
TS = [('acc', account()), ('copied', account(toast('Validator ID CRV-4F2K-91QA copied'))), ('idcard', IDCARD), ('saved', account(toast('Account details saved'))), ('susp', account('', True)),
      ('sec', security()), ('twofa', TWOFA), ('twofaon', security(True)), ('not', notifs()), ('notsaved', notifs(True)), ('av', avail()), ('pause', PAUSE), ('paused', avail(True)), ('pri', privacy()), ('deact', DEACT)]
write('Settings.dc.html', doc('Validator · Settings · shared source', BASE, shell('Settings', BADGES, states(TS, 'acc'), 'Settings'), sjs('t', [k for k, _ in TS], 'acc', {'susp': 'gy', 'paused': 'gy', 'twofaon': 'ok'}), (1440, 1100)))

# ================================================================ Your Assistant (Creio)
YACASES = [('VAL-2026-0084', 'Financial Management for Small Business Owners · Subject Matter', 120, 300), ('VAL-2026-0161', 'Course update · Financial Management · Subject Matter', 140, 150)]
USE = {'ok': [('Lesson summaries', 42), ('AI insights', 64), ('Ask Nova', 58), ('Finding drafts', 36)], 'low': [('Lesson summaries', 62), ('AI insights', 96), ('Ask Nova', 84), ('Finding drafts', 54)], 'used': [('Lesson summaries', 68), ('AI insights', 104), ('Ask Nova', 90), ('Finding drafts', 58)]}
USEN = {'ok': ('200', '190 from case allowances · 10 personal'), 'low': ('296', '286 from case allowances · 10 personal'), 'used': ('320', '310 from case allowances · 10 personal')}
ACT = [('Ask Nova', 'VAL-2026-0084 · Lesson 1.3 · 20 Nov · 22:10', 'Case allowance', '−2'), ('Case allowance granted', 'VAL-2026-0161 · on acceptance · 20 Nov · 21:00', 'Case allowance', '+150'),
       ('AI insights', 'VAL-2026-0084 · Lesson 1.2 · 20 Nov · 20:41', 'Case allowance', '−4'), ('Bought 600 Creio', 'Paid with ' + CR + '50 Credits · 18 Nov · 09:42', 'Personal', '+600')]
def yahead(strip=''): return head('Validator', 'Your Assistant', 'Nova helps you understand content and write clearer findings. Decisions stay yours.', strip)
def novacard():
    return '<section class="ds-card nova-card ya-nv ob-in2">%s<div><span class="vd-k">Your Copilot</span><b>Nova · Validation Copilot</b><small>Explains content and points to evidence. Never scores.</small></div>%s</section>' % (nova_av('lg'), ghost('Ask Nova', '#', 'sm'))
def casebar(c, t, n, tot, low=False, used=False):
    pct = round(n * 100.0 / tot)
    st = '<span class="ds-tag amber">Used up</span>' if used else ('<span class="ds-tag amber">Running low</span>' if low else '')
    return '<a class="ya-cs%s" href="YA-04-AllowanceDetail.dc.html"><div><span class="vd-k">%s</span><b>%s</b></div><div class="ya-cb"><span class="ya-bar"><i style="width: %d%%"></i></span><small><b>%d</b> left of %d Creio</small></div>%s%s</a>' % (
        ' lo' if (low or used) else '', c, t, pct, n, tot, st, ic('chev', 16))
def home(state='ok'):
    a0 = {'ok': 120, 'low': 24, 'used': 0}[state]
    top = {'ok': '', 'low': ban('am', 'warn', '<b>VAL-2026-0084 allowance is running low:</b> 24 Creio left (8%). Nova still works until it’s used up.', ghost('See details', 'YA-04-AllowanceDetail.dc.html', 'xs')),
           'used': '''<section class="ds-card vd-card ya-used ob-in2"><div class="vd-ch"><h3>VAL-2026-0084 allowance is used up</h3><span class="ds-tag amber">0 of 300 Creio</span></div><p class="as-p">You can finish this review without Nova. What would you like to do?</p>
<div class="ya-ch">%s</div></section>''' % ''.join('<a class="ya-o" href="%s">%s<b>%s</b><small>%s</small><span class="ya-go">%s%s</span></a>' % (h, i, a, b, t, ic('arrowr', 14)) for h, i, a, b, t in [
               ('WS-01-Video.dc.html', chip_ic('play'), 'Continue manually', 'Keep reviewing without Nova. Nothing changes about your assignment.', 'Back to the case'), ('YA-11-Consent.dc.html', creio('1,240'), 'Use personal Creio', 'You’ll confirm the cost before each request.', 'Use my Creio'), ('YA-05-ChoosePack.dc.html', chip_ic('plus'), 'Optional top-up', 'Buy personal Creio with Credits.', 'See packs')])}[state]
    return yahead(ghost('Creio history', 'YA-02-History.dc.html', 'sm')) + top + novacard() + '''
<div class="ya-g ob-in3"><section class="ds-card vd-card"><div class="vd-ch"><h3>Free case Creio</h3><span class="vd-k">Credalio-funded %s</span></div><div class="ya-cl">%s%s</div></section>
<section class="ds-card vd-card ya-pc"><div class="vd-ch"><h3>Personal Creio</h3>%s</div>%s<small>Purchased balance · used only with your consent</small><a class="ds-link sm" href="YA-05-ChoosePack.dc.html">Optional top-up</a></section></div>
<div class="vd-two ob-in4">%s%s</div>''' % (
        tip('One allowance per assigned case, sized by course length, complexity and your role. Unused case Creio expires when the case closes.'),
        casebar(*YACASES[0][:2], a0, 300, state == 'low', state == 'used'), casebar(*YACASES[1]), tip('Optional. Your assignment never requires a purchase, and buying never affects your scores, eligibility or what you can see.'), creio('1,240', 'lg'),
        card('This month’s usage', '<ul class="ya-us">%s</ul>' % ''.join('<li><span>%s</span><span class="pf-db"><i style="width: %d%%"></i></span><b>%d</b></li>' % (a, n * 100 // 104, n) for a, n in USE[state]), '<span class="vd-k">%s Creio %s</span>' % (USEN[state][0], tip('November: %s.' % USEN[state][1]))),
        card('Recent activity', '<ul class="ya-ac">%s</ul>' % ''.join('<li><a href="YA-03-UsageDetail.dc.html"><div><b>%s</b><small>%s</small></div><span class="ds-tag line">%s</span><b class="ya-amt%s">%s</b></a></li>' % (a, b, c, ' up' if d.startswith('+') else '', d) for a, b, c, d in ACT), '<a class="ds-link sm" href="YA-02-History.dc.html">View all</a>'))
HIST = [('20 Nov · 22:10', 'Ask Nova', 'VAL-2026-0084 · Lesson 1.3', 'Case allowance', '−2'), ('20 Nov · 21:00', 'Case allowance granted', 'VAL-2026-0161 · on acceptance', 'Case allowance', '+150'),
        ('20 Nov · 20:41', 'AI insights', 'VAL-2026-0084 · Lesson 1.2', 'Case allowance', '−4'), ('18 Nov · 09:42', 'Bought 600 Creio', 'Paid with ' + CR + '50 Credits', 'Personal', '+600'),
        ('17 Nov · 16:05', 'Draft a finding', 'VAL-2026-0071 · with your consent', 'Personal', '−6'), ('16 Nov · 18:00', 'Case allowance expired', 'VAL-2026-0071 · case closed', 'Case allowance', '−38')]
HISTORY = back('YA-01-Home.dc.html', 'Your Assistant') + head('', 'Creio history', 'Case allowances, Nova usage and personal purchases.', '') + '''<div class="ws-chips mv-fl ob-in2">%s</div>
<section class="ds-card ob-in3 as-lt"><table class="ra-tb pf-t"><thead><tr><th>Activity</th><th>When</th><th>Paid from</th><th>Creio</th></tr></thead><tbody>%s</tbody></table></section>''' % (
    ''.join('<a class="ds-chip%s" href="#">%s</a>' % (' on' if i == 0 else '', t) for i, t in enumerate(['All', 'Used', 'Purchased', 'Allowances'])),
    ''.join('<tr><th scope="row"><b>%s</b><small class="vp-sm">%s</small></th><td data-l="When">%s</td><td data-l="Paid from">%s</td><td><b class="ya-amt%s">%s</b></td></tr>' % (a, c, w, p, ' up' if v.startswith('+') else '', v) for w, a, c, p, v in HIST))
def drawer(title, kind, body, acts, closeh='YA-01-Home.dc.html'):
    return '<a class="ra-scrim" href="%s" aria-label="Close"></a><aside class="pf-drw" role="dialog" aria-modal="true" aria-label="%s"><div class="ws-dh"><div><span class="vd-k">%s</span><h2>%s</h2></div><a class="ds-x sm" href="%s" aria-label="Close">%s</a></div>%s<div class="ws-da">%s</div></aside>' % (closeh, title, kind, title, closeh, ic('x', 16), body, acts)
USAGE = HISTORY + drawer('Ask Nova · Lesson 1.3', 'Nova usage', '<div class="ya-qa"><div class="ya-qq"><span class="vd-k">You asked</span><p>Is a loan principal repayment ever an operating expense?</p></div><div class="ya-qn">%s<div><span class="vd-k">Nova</span><p>No. Principal repayments reduce a liability, so they sit in financing activities. Only the interest is an expense. Lesson 1.3 at 04:12 lists the principal under operating costs, which is worth checking in your finding.</p></div></div></div>' % nova_av('sm')
    + kv([('Case', 'VAL-2026-0084 · Lesson 1.3'), ('Paid from', 'VAL-2026-0084 case allowance'), ('Cost', creio('2')), ('Date', '20 Nov 2026 · 22:10 WAT')]), ghost('Close', 'YA-02-History.dc.html', 'sm') + btn('Open in the workspace', 'WS-08-NovaAnswer.dc.html', 'sm2'), 'YA-02-History.dc.html')
ALLOW = home() + drawer('VAL-2026-0084', 'Free case Creio', '<div class="ya-ab">%s<div><span class="ya-bar"><i style="width: 40%%"></i></span><small>120 of 300 Creio left</small></div></div>' % creio('120', 'lg') + kv([('Course', 'Financial Management for Small Business Owners'), ('Allocated', '300 Creio'), ('Sized by', '8 chapters · 6 h video · Subject Matter'), ('Expires', 'When the case closes')]) + '<span class="vd-k ya-dk">Used on this case %s</span><ul class="ya-us">%s</ul>' % (tip('Case Creio can only be used on this case and can’t be transferred.'), ''.join('<li><span>%s</span><span class="pf-db"><i style="width: %d%%"></i></span><b>%d</b></li>' % (a, n * 100 // 64, n) for a, n in [('Lesson summaries', 38), ('AI insights', 64), ('Ask Nova', 50), ('Finding drafts', 28)])),
    ghost('Close', 'YA-01-Home.dc.html', 'sm') + btn('Open the case', 'WS-01-Video.dc.html', 'sm2'))
PACKS = [('Small', '250', '25', ''), ('Standard', '600', '50', 'Most used'), ('Large', '1,500', '110', '')]
def packs(sel=1, short=False):
    note = ban('am', 'warn', '<b>Not enough Credits for the Large pack.</b> Add Credits in your Credit Wallet, or choose a smaller pack.', ghost('Add Credits', '#', 'xs')) if short else ''
    return back('YA-01-Home.dc.html', 'Your Assistant') + head('Optional top-up', 'Choose a Creio pack', 'Personal Creio for extra Nova help, paid from your Credit Wallet.', '') + note + '''
<p class="as-nb pf-pn ob-in2">%s<span>You can complete every assigned review without Nova, and buying never affects your scores or eligibility.</span></p>
<div class="ya-pk ob-in2">%s</div><div class="as-bar cal-sb"><span class="as-bn">%sCredit Wallet balance <b>%s80 Credits</b></span>%s</div>''' % (ic('help', 15),
        ''.join('<span class="ya-p%s%s" role="radio" aria-checked="%s" tabindex="0">%s<b>%s</b><span>%s%s Creio</span><small>%s%s Credits</small>%s</span>' % (' on' if i == sel else '', ' dis' if (short and i == 2) else '', 'true' if i == sel else 'false', ('<em>%s</em>' % tg) if tg else '', n, COIN('yap%d' % i, 22), c, CR, p, ('<i class="ya-sel">%sSelected</i>' % ck(10)) if i == sel else '') for i, (n, c, p, tg) in enumerate(PACKS)),
        ic('wallet', 14), CR, '<span class="ds-btn sm2 ev-dis" aria-disabled="true"><span>Continue</span></span>' if short else btn('Continue', 'YA-06-Review.dc.html', 'sm2'))
REVIEW = back('YA-05-ChoosePack.dc.html', 'Choose a pack') + '''<div class="ya-rv"><div class="ob-in"><span class="vd-k">Optional top-up</span><h1 class="vd-h1">Review your top-up</h1></div>
<section class="ds-card vd-card ya-rs ob-in2"><div class="ya-rh">%s<div><span class="vd-k">Standard pack</span><small>Paid from your Credit Wallet</small></div><b class="ya-rp">%s50 Credits</b></div>%s<div class="as-cbs">%s</div><div class="ws-acts ya-ra">%s%s</div></section>
<div class="as-mb ya-mb">%s</div></div>''' % (
    creio('600', 'lg'), CR, kv([('Credits after', CR + '30 Credits'), ('Personal Creio after', creio('1,840'))]),
    ''.join('<span class="ds-opt on" role="checkbox" aria-checked="true" tabindex="0"><span class="vo-cbx">%s</span><span>%s</span></span>' % (ck(11), t) for t in ['I understand this purchase is optional and isn’t needed to complete any assigned review.', 'Personal Creio is only used when I confirm each time.']),
    ghost('Back', 'YA-05-ChoosePack.dc.html', 'sm'), btn('Confirm purchase', 'YA-07-Complete.dc.html'), btn('Confirm purchase', 'YA-07-Complete.dc.html'))
COMPLETE = out(emb('', TICK, True), '<span class="ds-tag green lg">%sPersonal Creio added</span>' % ck(12), '600 Creio added', 'It’s only used when you confirm, request by request.',
               '<div class="ya-cbal"><span class="vd-k">Personal balance</span>%s</div>' % creio('1,840', 'lg') + kv([('Reference', 'CP-20261125-0412'), ('Paid', CR + '50 Credits'), ('Credits left', CR + '30 Credits')]), btn('Back to Your Assistant', 'YA-01-Home.dc.html'), '<a href="YA-02-History.dc.html">View history</a>')
CONSENT = home('used') + dlg(nova_av('sm'), 'cb', 'Use personal Creio?', 'Your free allowance for VAL-2026-0084 is used up. This Nova request will use your own Creio.', ghost('Not now', 'YA-10-AllowanceUsed.dc.html', 'sm') + btn('Use 2 Creio', 'WS-08-NovaAnswer.dc.html', 'sm2'),
    kv([('Request', 'Ask Nova · Lesson 1.3'), ('Cost', creio('2')), ('Personal balance after', creio('1,238'))]) + '<span class="ds-opt pf-cf ya-dn" role="checkbox" aria-checked="false" tabindex="0"><span class="vo-cbx">%s</span><span>Don’t ask again for this case</span></span>' % ck(11), 'YA-10-AllowanceUsed.dc.html')
NEWV = yahead() + '''<section class="ds-card nova-card ya-nv ob-in2">%s<div><span class="vd-k">Your Copilot</span><b>Meet Nova, your validation copilot</b><small>Ask Nova about any orientation lesson. It’s free.</small></div>%s</section>
<div class="ya-g ob-in3"><section class="ds-card vd-card"><div class="vd-ch"><h3>Free case Creio</h3></div><div class="vp-emp">%s<span>No active cases yet. Your first allowance arrives when you accept an assignment.</span></div></section>
<section class="ds-card vd-card ya-pc"><div class="vd-ch"><h3>Personal Creio</h3></div>%s<small>Starter gift · used only with your consent</small></section></div>''' % (nova_av('lg'), ghost('Ask Nova', '#', 'sm'), ic('layers', 16), creio('200', 'lg'))
YS = [('home', home()), ('hist', HISTORY), ('usage', USAGE), ('allow', ALLOW), ('pack', packs()), ('review', REVIEW), ('done', COMPLETE), ('short', packs(2, True)), ('low', home('low')), ('used', home('used')), ('consent', CONSENT), ('new', NEWV)]
YJS = sjs('y', [k for k, _ in YS], 'home', {'done': 'ok', 'low': 'am', 'used': 'am', 'short': 'am'}, "if (s === 'new') { v.rootCls = 'v-app'; }", "if (s === 'done') { v.creioV = '1,840'; }")
write('Assistant.dc.html', doc('Validator · Your Assistant · shared source', BASE, shell('Your Assistant', BADGES, states(YS, 'home'), 'Your Assistant'), YJS, (1440, 1100)))

# ================================================================ help, earnings, terms
TOPQ = [('How are my case Creio allowances sized?', 'YA-04-AllowanceDetail.dc.html'), ('When can I request a review of a decision?', 'PER-006-Requests.dc.html'), ('How do I pause new assignments?', 'SET-004-Availability.dc.html'), ('What counts as a qualifying validation?', 'PRO-004c-QualifyingCases.dc.html')]
HELP = head('', 'Help &amp; Support', 'Answers for validators, and a real person when you need one.', '') + '''<label class="sp-sr ob-in2">%s<input class="ds-in" placeholder="Search guides, e.g. “re-review” or “payout date”"></label>
<div class="vc-gl ob-in2 sp-g">%s</div>
<div class="vd-two ob-in3"><section class="ds-card vd-card"><div class="vd-ch"><h3>Popular answers</h3></div><ul class="sp-q">%s</ul><section class="nova-card sp-nv">%s<div><b>Ask Nova</b><small>Quick answers about how Credalio works. Free.</small></div>%s</section></section>
<section class="ds-card vd-card"><div class="vd-ch"><h3>Contact the validator team</h3>%s</div><label class="ws-fl2"><span>Topic</span><span class="ra-sel nt">Choose a topic%s</span></label>
<label class="ws-fl2"><span>Message</span><textarea class="ds-in ws-fd" rows="4" placeholder="Describe what you need help with. Add a case ID if it’s about a case."></textarea></label><div class="ws-da">%s</div></section></div>''' % (
    ic('search', 18), ''.join('<a class="vc-gd" href="#"><span class="vc-gi">%s</span><b>%s</b><span class="vd-k">%s</span>%s</a>' % (ic(i, 20), t, k, ic('arrowr', 15)) for t, k, i in [('Getting started', '12 guides · readiness, role training', 'path'), ('Validation workspace', '18 guides · scoring, evidence, findings', 'layers'), ('Payments &amp; account', '9 guides · earnings, payouts, settings', 'wallet')]),
    ''.join('<li><a href="%s"><span>%s</span>%s</a></li>' % (h, q, ic('chev', 15)) for q, h in TOPQ), nova_av('sm'), ghost('Ask Nova', '#', 'xs'), tip('We reply within 2 working days. Quote your Validator ID CRV-4F2K-91QA.'), ic('chev', 14), btn('Send message', '#', 'sm2'))
DOCS = [('Validator Terms', 'Version 1.2 · 1 Sep 2026', 'ok'), ('Privacy notice', 'Version 2.0 · 1 Sep 2026', 'new'), ('Code of Conduct &amp; independence', 'Version 1.1 · 1 Jul 2026', 'ok'),
        ('Confidentiality of creator content', 'Version 1.2 · 1 Sep 2026', 'ok'), ('Use of AI · Nova explains, never decides', 'Version 1.0 · 1 Jul 2026', 'ok')]
TERMS = head('', 'Terms &amp; policies', 'The agreements you accepted as a validator, and what changed since.', '') + ban('am', 'file', '<b>The Privacy notice changed on 1 Sep 2026.</b> Read what’s new and accept it to keep working on new cases.', btn('Review changes', '#', 'sm2')) + '''<section class="ds-card vd-card ob-in3"><ul class="st-ls">%s</ul></section>''' % ''.join(
    '<li>%s<div><b>%s</b><small>%s</small></div>%s%s</li>' % (chip_ic('file', 'am' if st == 'new' else 'cb'), a, b, '<span class="ds-tag amber">Changed since you accepted</span>' if st == 'new' else tagv('Accepted 20 Nov 2025', 'green'), ghost('Read', '#', 'xs')) for a, b, st in DOCS)
SS = [('help', HELP), ('terms', TERMS)]
NOSCRIM = BASE.replace('.v-main:has(.ra-scrim){isolation:auto}', '')
write('Support.dc.html', doc('Validator · help and terms · shared source', NOSCRIM, shell('Help', BADGES, states(SS, 'help'), 'Help'), sjs('s', [k for k, _ in SS], 'help', {}), (1440, 1000)))
ERN = [('VAL-2026-0148 · Budgeting Fundamentals', 'Subject Matter review', 'Closed 18 Nov', tagv('Available', 'green'), '₦45,000'), ('VAL-2026-0071 · Retail Inventory Basics', 'Complex case', 'Closed 16 Nov', tagv('Available', 'green'), '₦60,000'),
       ('VAL-2026-0063 · Spreadsheet Skills for Retail Teams', 'Case Lead', 'Closed 2 Nov', tagv('Available', 'green'), '₦39,500'), ('VAL-2026-0049 · Pricing for Makers', 'Subject Matter review', 'Closed 30 Oct', tagv('Available', 'green'), '₦40,000'),
       ('VAL-2026-0084 · Financial Management for Small Business Owners', 'Your review · due 28 Nov', 'Paid after the case closes', '<span class="ds-tag blue">In progress</span>', '₦45,000'), ('VAL-2026-0161 · Course update · Financial Management', 'Your review · due 3 Dec', 'Paid after the case closes', '<span class="ds-tag blue">In progress</span>', '₦45,000'),
       ('Payout to GTBank ••4417', 'Bank transfer', '1 Nov 2026', '<span class="ds-tag line">Paid</span>', '₦210,000')]
EARN = head('Economy', 'Earnings &amp; Payout', 'What you’ve earned from validation work and when it’s paid.', '') + '''
<section class="ds-card vd-focus ea-hero ob-in2"><div class="ea-m"><span class="vd-k">Available to pay out</span><b>₦184,500</b><small>From 4 closed cases · paid automatically on 1 Dec to GTBank ••4417</small></div><div class="ea-s"><div><small>In progress</small><b>₦90,000</b></div><div><small>Paid this year</small><b>₦1,260,000</b></div></div>%s</section>
<section class="ds-card ob-in3 as-lt"><table class="ra-tb pf-t"><thead><tr><th>Item</th><th>When</th><th>Status</th><th>Amount</th></tr></thead><tbody>%s</tbody></table></section>''' % (btn('Pay out now', '#'), ''.join(
    '<tr><th scope="row"><b>%s</b><small class="vp-sm">%s</small></th><td data-l="When">%s</td><td>%s</td><td><b>%s</b></td></tr>' % r for r in ERN))
write('Earnings.dc.html', doc('Validator · Earnings & Payout', NOSCRIM, shell('Earnings & Payout', BADGES, EARN, 'Earnings & Payout'), sjs('e', ['x'], 'x', {}), (1440, 1000)))

B = [('VP-01-Overview', 'Validator Profile · overview', 'Profile', {'v': 'ov'}), ('VP-02-PublicPreview', 'Validator Profile · public preview', 'Profile', {'v': 'prev'}), ('VP-03-EditBasics', 'Validator Profile · edit basics', 'Profile', {'v': 'ed'}),
     ('VP-04-Expertise', 'Validator Profile · expertise and areas', 'Profile', {'v': 'ex'}), ('VP-08-Qualifications', 'Validator Profile · qualifications and roles', 'Profile', {'v': 'qu'}),
     ('VP-08b-ExitRole', 'Validator Profile · exit a role', 'Profile', {'v': 'exit'}), ('VP-08c-RoleExited', 'Validator Profile · role exited', 'Profile', {'v': 'exited'}),
     ('VP-09-Saved', 'Validator Profile · saved, profile complete', 'Profile', {'v': 'saved'}), ('VP-10-Unsaved', 'Validator Profile · unsaved changes', 'Profile', {'v': 'unsaved'}),
     ('SET-001-Account', 'Settings · account and Validator ID', 'Settings', {'t': 'acc'}), ('SET-001b-Copied', 'Settings · ID copied', 'Settings', {'t': 'copied'}), ('SET-001c-IDCard', 'Settings · Validator ID card', 'Settings', {'t': 'idcard'}),
     ('SET-001d-Saved', 'Settings · details saved', 'Settings', {'t': 'saved'}), ('SET-001e-Suspended', 'Settings · ID suspended', 'Settings', {'t': 'susp'}),
     ('SET-002-Security', 'Settings · security', 'Settings', {'t': 'sec'}), ('SET-002b-2FA', 'Settings · set up two-step verification', 'Settings', {'t': 'twofa'}), ('SET-002c-2FAOn', 'Settings · two-step verification on', 'Settings', {'t': 'twofaon'}),
     ('SET-003-Notifications', 'Settings · notifications', 'Settings', {'t': 'not'}), ('SET-003b-Saved', 'Settings · notifications saved', 'Settings', {'t': 'notsaved'}),
     ('SET-004-Availability', 'Settings · availability and capacity', 'Settings', {'t': 'av'}), ('SET-004b-Pause', 'Settings · pause new assignments', 'Settings', {'t': 'pause'}), ('SET-004c-Paused', 'Settings · assignments paused', 'Settings', {'t': 'paused'}),
     ('SET-005-Privacy', 'Settings · privacy and data', 'Settings', {'t': 'pri'}), ('SET-005b-Deactivate', 'Settings · deactivate blocked', 'Settings', {'t': 'deact'}),
     ('YA-01-Home', 'Your Assistant · home', 'Assistant', {'y': 'home'}), ('YA-02-History', 'Your Assistant · Creio history', 'Assistant', {'y': 'hist'}), ('YA-03-UsageDetail', 'Your Assistant · usage detail', 'Assistant', {'y': 'usage'}),
     ('YA-04-AllowanceDetail', 'Your Assistant · case allowance', 'Assistant', {'y': 'allow'}), ('YA-05-ChoosePack', 'Optional top-up · choose a pack', 'Assistant', {'y': 'pack'}), ('YA-06-Review', 'Optional top-up · review', 'Assistant', {'y': 'review'}),
     ('YA-07-Complete', 'Optional top-up · complete', 'Assistant', {'y': 'done'}), ('YA-08-NotEnoughCredits', 'Optional top-up · not enough Credits', 'Assistant', {'y': 'short'}),
     ('YA-09-RunningLow', 'Your Assistant · allowance running low', 'Assistant', {'y': 'low'}), ('YA-10-AllowanceUsed', 'Your Assistant · allowance used up', 'Assistant', {'y': 'used'}),
     ('YA-11-Consent', 'Your Assistant · consent for personal Creio', 'Assistant', {'y': 'consent'}), ('YA-12-NewValidator', 'Your Assistant · new validator', 'Assistant', {'y': 'new'}),
     ('HLP-001-HelpSupport', 'Help &amp; Support', 'Support', {'s': 'help'}), ('EAR-001-Earnings', 'Earnings &amp; Payout', 'Earnings', {}), ('LEG-001-Terms', 'Terms &amp; policies', 'Support', {'s': 'terms'})]
H = json.load(open(os.path.join(HERE, 'vb12_h.json'))) if os.path.exists(os.path.join(HERE, 'vb12_h.json')) else {}
for code_, title, target, props in B:
    t = title.replace('&amp;', '&')
    write(code_ + '.dc.html', wrapper(t + ' · Desktop', target, props, 1440, H.get(code_ + '.dc.html', 1100)))
    write(code_ + '-Mobile.dc.html', wrapper(t + ' · Mobile', target, props, 390, H.get(code_ + '-Mobile.dc.html', 1600)))
json.dump([[c, t.replace('&amp;', '&'), p] for c, t, _, p in B], open(os.path.join(HERE, 'vb12_boards.json'), 'w'))
print('ok', len(B), 'boards')
