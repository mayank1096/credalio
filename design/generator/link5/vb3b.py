"""Link 5 · Batch 3: credentials & evidence.

Evidence.dc.html     prop e: choose | empty | list | edu | ready      (R-08, R-08a, R-10, R-10b, R-10c) — validator shell
Certificate.dc.html  prop c: upload | expfound | noexp | expask | expmiss | areas | areaerr | experience | review | edit
                     (R-09 … R-09j) — focus mode: live certificate preview on the left, step card on the right.
Client content kept; layouts designed from scratch.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from v5kit import *
from l4kit import field, sel

BASE = kit.KIT_CSS + '\n' + dash.DASH_CSS + l4kit.BASE_CSS + SHELL_CSS + FOCUS_CSS + open(os.path.join(HERE, 'vb1.css')).read() + open(os.path.join(HERE, 'vb3.css')).read().replace('SCENE', SCENE).replace('.vf-main:has(.id-out){min-height:calc(100vh - 68px);box-sizing:border-box}', '').replace('.vf-root:has(.id-out) .vf-main{position:static}', '').replace('.vf-root:has(.id-out) .id-scene{height:min(18vh,14vw)}', '') + open(os.path.join(HERE, 'vb3b.css')).read()
def tagv(t, tone=''):
    return '<span class="ds-tag %s">%s%s</span>' % (tone, ck(11) if tone == 'green' else '', t)

SM_AREAS = ['Data Analysis', 'SQL', 'Business Intelligence']
EV_AREAS = ['Teaching data analysis', 'Curriculum design for data courses']
CERTS = [('Microsoft Certified: Power BI Data Analyst Associate', 'Microsoft · Mar 2024 · Senior Data Analyst since 2019', ['Data Analysis', 'Business Intelligence'], tagv('Valid to 14 Mar 2027', 'green'), 'MS'),
         ('BSc Statistics', 'University of Lagos · 2014 · 10 years in analytics roles', ['Data Analysis'], tagv('No expiry'), 'BS')]
SQLCERT = ('Oracle Database SQL Certified Associate', 'Oracle · Jun 2022 · SQL modelling for sales reporting', ['SQL'], '<span class="ds-tag amber">Expires 30 Dec</span>', 'OR')

def coverage(areas, counts):
    return '<ul class="ev-cov">%s</ul>' % ''.join('<li class="%s"><span class="ev-cd">%s</span><b>%s</b><small>%s</small></li>' % (
        'ok' if n else 'no', ck(11) if n else '', a, ('%d certificate%s' % (n, '' if n == 1 else 's')) if n else 'No certificate yet') for a, n in zip(areas, counts))

def cert_card(t, d, sup, tg, ini):
    return '<li class="ev-cert"><span class="ev-ci">%s</span><div class="ev-cb"><b>%s</b><small>%s</small><div class="ev-sup"><span class="vd-k">Supports</span>%s</div></div><div class="ev-cr">%s%s</div></li>' % (
        ini, t, d, ''.join('<span class="ds-tag blue">%s</span>' % s for s in sup), tg, ghost('Edit', 'R-09j-EditCertificate.dc.html', 'xs'))

def roletabs(on, sm='2', ev='0', smg='am', evg='am'):
    return '<div class="vq-tabs ev-tabs ob-in" role="tablist">%s</div>' % ''.join('<a role="tab" aria-selected="%s" class="%s" href="%s">%s%s<i class="ev-n">%s</i></a>' % (
        'true' if k == on else 'false', 'on' if k == on else '', h, '<i class="vq-dot %s"></i>' % gap, t, n) for k, t, n, h, gap in [('sm', 'Subject Matter', sm, 'R-10-EvidenceList.dc.html', smg), ('ev', 'Educational', ev, 'R-10b-EvidenceEducational.dc.html', evg)])

HOW = ['Pick a role', 'Upload a certificate', 'Tell us if it expires', 'Tick the areas it proves', 'Add your experience']
EHEAD = lambda strip: head('Readiness', 'Credentials &amp; evidence', 'Link each certificate to the areas of expertise it proves. Every area needs at least one.%s' % tip('One certificate can cover more than one area. Grey areas don’t have a certificate yet.'), strip)

def role_pick(icon, t, areas, href, prim):
    return '''<article class="ev-role">%s<div class="ev-rt"><b>%s</b><small>Data &amp; Analytics · 0 certificates</small></div>%s
<div class="ev-ach">%s</div><div class="ev-rf"><div class="ev-mini"><i style="width: 0%%"></i></div><small>0 of %d areas covered</small></div>%s</article>''' % (
        chip_ic(icon), t, '<span class="ds-tag">Not started</span>', ''.join('<span class="ev-ar">%s</span>' % a for a in areas), len(areas),
        btn('Add certificates', href, 'sm2') if prim else ghost('Add certificates', href, 'sm'))

CHOOSE = EHEAD('<span class="ds-tag">Not started</span>') + '''%s
<h2 class="ev-q ob-in2">Which role are you adding credentials for?%s</h2>
<div class="ev-roles ob-in2">%s%s</div>
%s''' % ('', tip('For each certificate: upload it, tell us if it expires, tick the areas it proves and add your related experience.'),
         role_pick('target', 'Subject Matter Validator', SM_AREAS, 'R-08a-RoleEmpty.dc.html', True), role_pick('path', 'Educational Validator', EV_AREAS, 'R-10b-EvidenceEducational.dc.html', False),
         '<section class="ds-card nova-card vd-nova ob-in4">%s<div class="vd-nova-b"><span class="vd-k">Your Copilot</span><p><b>Nova</b> can tell you which of your certificates fits each area, before you upload.</p></div><div class="vd-nova-a">%s</div></section>' % (nova_av('lg'), ghost('Ask Nova', '#', 'sm')))

def role_page(on, areas, counts, certs, note, cta, strip, sm='2', ev='0', smg='am', evg='am'):
    body = ('<ul class="ev-certs">%s</ul>' % ''.join(cert_card(*c) for c in certs)) if certs else (
        '<div class="ev-empty"><div class="vx-ev" aria-hidden="true"><i></i><i></i><span>%s</span></div><b>No certificates yet</b><p>Upload a certificate, then tick the areas it proves. One certificate can cover more than one area.</p>%s<p class="rq-nl">%s<span><b>Nova</b> can tell you which certificate fits each area.</span></p></div>' % (ic('file', 22), btn('Add a certificate', 'R-09-EvidenceAdd.dc.html', 'sm2'), nova_av('xs')))
    done = sum(1 for n in counts if n)
    return EHEAD(strip) + roletabs(on, sm, ev, smg, evg) + '''
<div class="ev-grid ob-in2">
<section class="ds-card vd-card ev-main"><div class="vd-ch"><h3>Certificates</h3>%s</div>%s%s</section>
<aside class="ds-card vd-card ev-side"><div class="ev-ring">%s<div><b>%d of %d areas covered</b><small>%s</small></div></div>%s
<p class="ev-exp">%s<span>We remind you 30 days before a certificate <span class="nw">expires.%s</span></span></p></aside>
</div>
%s''' % ((ghost('Add a certificate', 'R-09-EvidenceAdd.dc.html', 'xs') if certs else ''), body, note,
         ring(100.0 * done / len(areas), '%d/%d' % (done, len(areas)), 'areas', 'evr' + on + str(done), 96, done == len(areas)), done, len(areas),
         'In this role · every area needs one' if done < len(areas) else 'This role is ready', coverage(areas, counts), ic('clock', 14),
         tip('An expired certificate stops counting for its areas until you upload the renewed one.'), cta)

EMPTY = role_page('sm', SM_AREAS, [0, 0, 0], [], '', '', '<span class="ds-tag">Not started</span>', '0', '0')
LIST = role_page('sm', SM_AREAS, [2, 0, 1], CERTS,
    '<p class="ev-gap">%s<span><b>SQL</b> has no certificate yet. Add one, or tick SQL on a certificate that covers it.</span>%s</p>' % (ic('warn', 16), ghost('Add for SQL', 'R-09-EvidenceAdd.dc.html', 'xs')),
    '<p class="ev-lock ob-in3">%s3 areas still need a certificate: 1 here and 2 in Educational. Your Readiness updates as soon as they’re covered.</p>' % ic('lock', 14),
    '<span class="ds-tag blue"><i class="vd-pul"></i>2 of 5 areas covered</span>')
EDU = role_page('ev', EV_AREAS, [0, 0], [], '', '', '<span class="ds-tag blue"><i class="vd-pul"></i>2 of 5 areas covered</span>')
READY = role_page('sm', SM_AREAS, [2, 1, 1], CERTS + [SQLCERT], '',
    '<div class="ev-foot ok ob-in3"><span class="ev-fn">%sEvery area in both roles is covered · next: verify your identity</span>%s</div>' % (ck(13), btn('Back to Readiness', 'R-01-Readiness.dc.html', 'sm2')),
    '<span class="ds-tag green">%sAll 5 areas covered</span>' % ck(12), '3', '2', 'ok', 'ok')

ESTATES = [('choose', CHOOSE), ('empty', EMPTY), ('list', LIST), ('edu', EDU), ('ready', READY)]
EJS = Toggles().js() + SHELL_JS + '''var ES = %s;
class Component extends DCLogic {
  renderVals() {
    var e = this.props.e || 'choose', v = togVals(this);
    ES.forEach(function (k) { v['e_'.concat(k)] = k === e; });
    v.tone = e === 'ready' ? 'ok' : 'cb'; v.rootCls = 'v-app';
    shellVals(this, v);
    return v;
  }
}''' % json.dumps([k for k, _ in ESTATES])
write('Evidence.dc.html', doc('Validator · credentials and evidence · shared source', BASE, shell('Readiness', {}, ''.join(
    '<sc-if value="{{e_%s}}" hint-placeholder-val="{{ %s }}">%s</sc-if>' % (k, 'true' if k == 'choose' else 'false', h) for k, h in ESTATES), 'Credentials & evidence'), EJS, (1440, 1300)))

# ================================================================ add a certificate (focus mode)
T = Toggles()
CSTEPS = ['Upload', 'Expiry', 'Areas', 'Experience', 'Review']
def cstepper(n):
    return '<ol class="id-steps" aria-label="Step %d of 5">%s</ol>' % (n + 1, ''.join(
        '<li class="%s"><span>%s</span>%s</li>' % ('d' if i < n else ('n' if i == n else ''), ck(11) if i < n else i + 1, t) for i, t in enumerate(CSTEPS)))

def preview(level, exp='Valid to 14 Mar 2027', areas=('Data Analysis', 'Business Intelligence'), step=0):
    """Live certificate preview that fills in step by step."""
    rows = [('Title', 'Microsoft Certified: Power BI Data Analyst Associate'), ('Issued by', 'Microsoft · Mar 2024')]
    ex = '<div class="cp-r"><span>Expiry</span><b>%s</b></div>' % exp if level >= 2 else '<div class="cp-r ph"><span>Expiry</span><i></i></div>'
    ar = ('<div class="cp-r"><span>Proves</span><div class="cp-ch">%s</div></div>' % ''.join('<span class="ds-tag blue">%s</span>' % a for a in areas)) if level >= 3 else '<div class="cp-r ph"><span>Proves</span><i></i></div>'
    xp = '<div class="cp-r"><span>Experience</span><b>Senior Data Analyst · 5 years</b></div>' if level >= 4 else '<div class="cp-r ph"><span>Experience</span><i></i></div>'
    return '''<aside class="cp ob-in"><span class="vd-k">Adding a certificate for</span><div class="cp-role">%s<b>Subject Matter Validator</b>%s</div>
<div class="cp-card"><span class="vd-k">How it will look</span><div class="cp-file"><span class="ev-ci">MS</span><div><b>Microsoft Certified: Power BI Data Analyst Associate</b><small>Microsoft · Mar 2024</small></div></div>%s%s%s</div></aside>''' % (
        chip_ic('target'), '<a class="ds-link sm" href="R-08-Evidence.dc.html">Change role</a>' if step == 0 else '', ex, ar, xp)

def cflow(n, h2, sub, card, acts, level, **kw):
    return '<div class="id-wrap cw%s">%s<section class="id-card ob-in2">%s<div class="cw-h"><h2>%s</h2><p>%s</p></div>%s<div class="id-acts">%s</div></section></div>' % (
        ' rv' if n == 4 else '', preview(level, step=n, **kw), cstepper(n), h2, sub, card, acts)
NAV = lambda nxt, first=False: '%s<span style="flex-grow: 1"></span>%s' % ('' if first else ghost('Back', '#', 'sm'), btn('Continue', nxt, 'sm2'))

UPLOAD = cflow(0, 'Upload your certificate', 'PDF, JPG or PNG, up to 10 MB. Your name and the issuer must be readable.',
    '''<div class="id-upm cw-up">%s<div><b>pl300_certificate_ada_ononuju.pdf</b><small>0.8 MB · uploaded</small></div><a class="ds-link sm" href="#">Replace</a></div>
<div class="jn-g2">%s%s</div><div class="jn-g2">%s%s</div>''' % (tagv('Uploaded', 'green'),
        field('Certificate title', '<input class="ds-in" value="Microsoft Certified: Power BI Data Analyst Associate" aria-label="Certificate title">'),
        field('Issued by', '<input class="ds-in" value="Microsoft" aria-label="Issued by">'),
        field('Date issued', '<input class="ds-in" value="12 Mar 2024" aria-label="Date issued">'),
        field('Credential ID or link <i class="vq-opt">optional</i>', '<input class="ds-in" value="" placeholder="e.g. 7A9F-21C3" aria-label="Credential ID">', '', 'Helps reviewers check it faster.')),
    NAV('R-09b-ExpiryFound.dc.html', True), 1)

def exp_step(mode):
    if mode == 'found':
        body = '<div class="cw-found">%s<div><b>We found an expiry date: 14 Mar 2027</b><small>Read from your certificate. If it’s wrong, change it below.</small></div></div>%s' % (chip_ic('cal', 'ok'), field('Expiry date', '<input class="ds-in" value="14 Mar 2027" aria-label="Expiry date">', '', 'We’ll remind you 30 days before it expires.'))
        sub = 'We read your certificate to check.'
    elif mode == 'none':
        body = '<div class="cw-found">%s<div><b>This certificate doesn’t expire</b><small>Degrees and most diplomas don’t expire.</small></div></div><div class="cw-opts">%s%s</div>' % (
            chip_ic('check', 'ok'), T.opt('<span class="id-dt"><b>Doesn’t expire</b><small>Confirmed from the certificate</small></span>', True, 'nx'), T.opt('<span class="id-dt"><b>It expires</b><small>Add the date</small></span>', False, 'nx'))
        sub = 'We read your certificate to check.'
    else:
        err = mode == 'missing'
        body = '<div class="cw-opts">%s%s</div>%s' % (T.opt('<span class="id-dt"><b>Yes, it expires</b><small>You’ll add the date</small></span>', not err, 'ea' + mode),
            T.opt('<span class="id-dt"><b>No, it doesn’t expire</b></span>', False, 'ea' + mode),
            field('Expiry date', '<input class="ds-in%s" value="" placeholder="DD MMM YYYY" aria-label="Expiry date"%s>' % (' err' if err else '', ' aria-invalid="true"' if err else '') +
                  (('<small class="vx-ferr">%s Add the expiry date to continue.</small>' % ic('warn', 13)) if err else ''), '' if err else 'Required for certificates that expire'))
        sub = 'We couldn’t find an expiry date on your certificate, so please tell us.'
    return cflow(1, 'Does this certificate expire?', sub, body, NAV('R-09f-MapAreas.dc.html'), 2 if mode != 'ask' and mode != 'missing' else 1)
EXPFOUND, NOEXP, EXPASK, EXPMISS = exp_step('found'), exp_step('none'), exp_step('ask'), exp_step('missing')

def areas_step(err):
    rows = ''.join(T.opt('%s<span class="id-dt"><b>%s</b><small>Covered by %s so far</small></span>' % (chip_ic('target' if i == 0 else ('quiz' if i == 1 else 'analytics')), a, c), on and not err, None)
                   for i, (a, c, on) in enumerate([('Data Analysis', '1 certificate', True), ('SQL', 'no certificates', False), ('Business Intelligence', 'no certificates', True)]))
    msg = ('<p class="jn-err">%s<span>Tick at least one area this certificate supports.</span></p>' % ic('warn', 15)) if err else ''
    return cflow(2, 'Which areas does this certificate prove?', 'Tick every area it’s evidence for. These are the areas you chose for this role at sign-up.',
        '%s<div class="cw-opts%s">%s</div><a class="ds-link sm" href="#">An area is missing? Edit your areas of expertise</a>' % (msg, ' bad' if err else '', rows),
        NAV('R-09h-Experience.dc.html'), 3 if not err else 2)
AREAS, AREAERR = areas_step(False), areas_step(True)

EXPERIENCE = cflow(3, 'Your relevant experience', 'Tell reviewers how you’ve used what this certificate covers. It helps them judge your level.',
    '''<div class="jn-g2">%s%s</div><div class="jn-g2">%s%s</div>%s
<div class="fl"><span class="fl-l">Supporting documents <i class="vq-opt">optional</i>%s</span><div class="id-upm cw-up sm">%s<div><b>reference_letter.pdf</b><small>0.3 MB · uploaded</small></div><a class="ds-link sm" href="#">Replace</a></div>
<button type="button" class="jn-add">%s<span>Add another document</span></button></div>''' % (
        field('Your role or title', '<input class="ds-in" value="Senior Data Analyst" aria-label="Role">'), field('Organization', '<input class="ds-in" value="Kora Retail Group" aria-label="Organization">'),
        field('From', '<input class="ds-in" value="Jan 2019" aria-label="From">'), field('To', '<input class="ds-in" value="Present" aria-label="To">'),
        field('What you did <i class="vq-opt">212 / 600</i>', '<textarea class="ds-in cw-ta" rows="3" aria-label="What you did">Built and maintained Power BI dashboards for regional sales and finance teams. Wrote SQL to model sales data, defined KPIs with stakeholders and trained 12 analysts to use the reports.</textarea>'),
        tip('For example a reference letter, a work sample or a project report. Remove private client data first.'), chip_ic('file'), ic('plus', 15)),
    NAV('R-09i-Review.dc.html'), 4)

def review_rows(edit=False):
    rows = [('Certificate', 'Microsoft Certified: Power BI Data Analyst Associate', 'Microsoft · issued Mar 2024 · pl300_certificate_ada_ononuju.pdf'),
            ('Expiry', 'Valid to 14 Mar 2027', 'We’ll remind you on 12 Feb 2027'),
            ('Areas of expertise', '<span class="ds-tag blue">Data Analysis</span> <span class="ds-tag blue">Business Intelligence</span>', ''),
            ('Relevant experience', 'Senior Data Analyst · Kora Retail Group', 'Jan 2019 – present · 1 supporting document')]
    return '<ul class="jn-sum cw-sum">%s</ul>' % ''.join('<li><div><span class="vd-k">%s</span><b>%s</b>%s</div><a class="ds-link sm" href="#">Edit</a></li>' % (a, b, ('<small>%s</small>' % c) if c else '') for a, b, c in rows)
REVIEW = cflow(4, 'Check and save', 'Make sure everything is right. You can edit it later, until reviewers start.', review_rows(),
    '%s<span style="flex-grow: 1"></span>%s' % (ghost('Back', '#', 'sm'), btn('Save certificate', 'R-10-EvidenceList.dc.html', 'sm2')), 4)
EDIT = '<div class="id-wrap cw">%s<section class="id-card ob-in2"><div class="cw-h"><h2>Edit certificate</h2><p>Change any part, then save. Reviewers see the latest version.</p></div>%s<div class="id-acts"><a class="cw-del" href="#">%sDelete certificate</a><span style="flex-grow: 1"></span>%s</div></section></div>' % (
    preview(4, step=4), review_rows(True), ic('x', 14), btn('Save changes', 'R-10-EvidenceList.dc.html', 'sm2'))

CSTATES = [('upload', UPLOAD), ('expfound', EXPFOUND), ('noexp', NOEXP), ('expask', EXPASK), ('expmiss', EXPMISS), ('areas', AREAS), ('areaerr', AREAERR), ('experience', EXPERIENCE), ('review', REVIEW), ('edit', EDIT)]
CJS = T.js() + SHELL_JS + '''var CS = %s;
class Component extends DCLogic {
  renderVals() {
    var c = this.props.c || 'upload', v = togVals(this);
    CS.forEach(function (k) { v['c_'.concat(k)] = k === c; });
    v.tone = (c === 'expmiss' || c === 'areaerr') ? 'am' : 'cb'; v.rootCls = 'v-app';
    var st = {upload: 1, expfound: 2, noexp: 2, expask: 2, expmiss: 2, areas: 3, areaerr: 3, experience: 4, review: 5}[c];
    v.cSub = st ? 'Step '.concat(st, ' of 5 · Subject Matter') : 'Subject Matter';
    shellVals(this, v);
    return v;
  }
}''' % json.dumps([k for k, _ in CSTATES])
write('Certificate.dc.html', doc('Validator · add a certificate · shared source', BASE, focus('Add a certificate', '{{cSub}}', '<span class="id-pw">%sSaved as you go</span>' % ck(12), ''.join(
    '<sc-if value="{{c_%s}}" hint-placeholder-val="{{ %s }}">%s</sc-if>' % (k, 'true' if k == 'upload' else 'false', h) for k, h in CSTATES) + '<div class="id-scene" aria-hidden="true"></div>', '', 'R-10-EvidenceList.dc.html'), CJS, (1440, 900)))

BOARDS = [('R-08-Evidence', 'Credentials & evidence · choose a role', 'Evidence', {'e': 'choose'}),
          ('R-08a-RoleEmpty', 'Credentials & evidence · role chosen, none yet', 'Evidence', {'e': 'empty'}),
          ('R-09-EvidenceAdd', 'Add certificate · 1 upload', 'Certificate', {'c': 'upload'}),
          ('R-09b-ExpiryFound', 'Add certificate · 2 expiry found', 'Certificate', {'c': 'expfound'}),
          ('R-09c-NoExpiryFound', 'Add certificate · 2 no expiry', 'Certificate', {'c': 'noexp'}),
          ('R-09d-ExpiryAsk', 'Add certificate · 2 expiry asked', 'Certificate', {'c': 'expask'}),
          ('R-09e-ExpiryMissing', 'Add certificate · 2 expiry missing', 'Certificate', {'c': 'expmiss'}),
          ('R-09f-MapAreas', 'Add certificate · 3 areas', 'Certificate', {'c': 'areas'}),
          ('R-09g-MapError', 'Add certificate · 3 no area ticked', 'Certificate', {'c': 'areaerr'}),
          ('R-09h-Experience', 'Add certificate · 4 experience', 'Certificate', {'c': 'experience'}),
          ('R-09i-Review', 'Add certificate · 5 review and save', 'Certificate', {'c': 'review'}),
          ('R-09j-EditCertificate', 'Edit certificate', 'Certificate', {'c': 'edit'}),
          ('R-10-EvidenceList', 'Credentials & evidence · one area not covered', 'Evidence', {'e': 'list'}),
          ('R-10b-EvidenceEducational', 'Credentials & evidence · Educational', 'Evidence', {'e': 'edu'}),
          ('R-10c-EvidenceReady', 'Credentials & evidence · all covered', 'Evidence', {'e': 'ready'})]
H = json.load(open(os.path.join(HERE, 'vb3b_h.json'))) if os.path.exists(os.path.join(HERE, 'vb3b_h.json')) else {}
for code, title, target, props in BOARDS:
    write(code + '.dc.html', wrapper(title + ' · Desktop', target, props, 1440, H.get(code + '.dc.html', 1300 if target == 'Evidence' else 900)))
    write(code + '-Mobile.dc.html', wrapper(title + ' · Mobile', target, props, 390, H.get(code + '-Mobile.dc.html', 1600)))
json.dump([[c, t, p] for c, t, _, p in BOARDS], open(os.path.join(HERE, 'vb3b_boards.json'), 'w'))
print('ok', len(BOARDS) * 2 + 2, 'files')
