"""Link 5 · Batch 3: Readiness.

Readiness.dc.html  prop r: hub | submitted | approved          (R-01, R-12, R-13) — validator shell
Identity.dc.html   prop i: start | upload | selfie | checking | failed | verified   (R-02 … R-07) — focus mode,
                   same anatomy as the Link 1 identity check (CR-KYC): left headline + tips, right step card.
Client content kept; layouts designed from scratch.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from v5kit import *
from l4kit import field, sel

BADGES = {}
BASE = kit.KIT_CSS + '\n' + dash.DASH_CSS + l4kit.BASE_CSS + SHELL_CSS + FOCUS_CSS + open(os.path.join(HERE, 'vb1.css')).read() + open(os.path.join(HERE, 'vb3.css')).read().replace('SCENE', SCENE)
TICK = '<svg class="ko-tick" width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12.5 4.5 4.5L19 7.5" pathLength="1"></path></svg>'

def tagv(t, tone=''):
    return '<span class="ds-tag %s">%s%s</span>' % (tone, ck(11) if tone == 'green' else '', t)

# ================================================================ Readiness hub (R-01, R-12, R-13)
def req(icon, t, d, status, act, tone='cb', cls=''):
    return '<li class="rq %s">%s<div class="rq-b"><b>%s</b><small>%s</small></div>%s%s</li>' % (cls, chip_ic(icon, tone), t, d, status, act)

def after(open_=False):
    steps = [('Orientation', '6 modules · about 45 min'), ('Role training', 'Your approved roles'), ('Workspace assessment', 'Practice, then the timed test'), ('Live', 'Assignments can arrive')]
    lis = ''.join('<li class="%s"><i>%s</i><b>%s</b><small>%s</small></li>' % ('now' if (open_ and n == 0) else '', n + 1, t, d) for n, (t, d) in enumerate(steps))
    go = ('<div class="rq-go2">%s<div><span class="vd-k">Up next</span><b>Validator orientation</b><small>6 short modules, each with a 5-question check</small></div>%s</div>' % (
        chip_ic('play'), btn('Start orientation', 'NOVA-015-Orientation.dc.html', 'sm2'))) if open_ else ''
    return '<section class="ds-card vd-card rq-after%s ob-in3"><div class="vd-ch"><h3>%s</h3><span class="vd-k">%s</span></div>%s<ol class="rq-mini">%s</ol></section>' % (
        ' open' if open_ else '', 'Your next steps' if open_ else 'After approval', 'Open now' if open_ else 'Opens once your application is approved', go, lis)

PAYOUT = '<section class="ds-card vd-card rq-pay ob-in4">%s<div><b>Payout details</b><small>Add them any time before your first payout</small></div>%s</section>' % (chip_ic('earn', 'gy'), ghost('Set up', '#', 'xs'))

def hub_head(sub, strip):
    return head('Stage 1 of 5 · Apply', 'Readiness', sub + tip('Creators trust Credalio because every validator is verified and qualified. Each role is checked separately, so you can be approved for one while the other is still in review.'), strip)

HUB = hub_head('Everything to finish before reviewers check your application. Your progress is saved.', '') + '''
<section class="ds-card vd-focus rq-top ob-in2">
<div class="rq-ring">%s<div><b>2 to go before review</b><small>About 45 minutes for your 2 roles</small></div></div>
<div class="rq-next"><span class="vd-k">Next for you</span><b>Verify your identity</b><small>Government ID and a selfie · about 5 min</small>%s<p class="rq-nl">%s<span><b>Nova</b> suggests doing this first, then adding evidence for each role.</span></p></div>
</section>
<section class="ds-card vd-card ob-in3"><div class="vd-ch"><h3>Your requirements</h3><span class="vd-k">4 items</span></div>
<ol class="rq-list">%s%s%s%s</ol></section>
%s''' % (ring(50, '2/4', 'done', 'rq1', 112), btn('Start identity check', 'R-02-IdStart.dc.html', 'sm2'), nova_av('xs'),
    req('user', 'Profile basics', 'Completed during sign-up · edit in Validator Profile', tagv('Complete', 'green'), ghost('Review', '#', 'xs'), 'ok', 'done'),
    req('quiz', 'Agreements &amp; declarations', 'Signed 20 Nov · includes conflict of interest', tagv('Complete', 'green'), ghost('Review', 'R-11-Declarations.dc.html', 'xs'), 'ok', 'done'),
    req('valid', 'Verify your identity', 'Government ID and a selfie · about 5 min', '<span class="ds-tag">Not started</span>', ghost('Start', 'R-02-IdStart.dc.html', 'xs'), 'cb', 'next'),
    req('file', 'Credentials &amp; evidence', 'Certificates and work samples · about 20 min per role', '<span class="ds-tag">Not started</span>', ghost('Start', 'R-08-Evidence.dc.html', 'xs')),
    after())

SUBMITTED = hub_head('All set, Ada. Your application is with reviewers.', '') + '''
<section class="ds-card vd-focus rq-top ob-in2">
<div class="rq-ring gy">%s<div><b>Submitted for review</b><small>21 Nov · reviewers usually decide within 3–5 working days</small></div></div>
<div class="rq-next"><span class="vd-k">While you wait</span><b>Nothing you need to do</b><small>You can still edit your evidence until reviewers start.</small>%s<p class="rq-nl">%s<span><b>Nova</b> will tell you the moment there’s a decision.</span></p></div>
</section>
<section class="ds-card vd-card ob-in3"><div class="vd-ch"><h3>Your requirements</h3><span class="vd-k">4 of 4</span></div>
<ol class="rq-list">%s%s%s%s</ol></section>
%s''' % (ring(100, '4/4', 'sent', 'rq2', 112), ghost('Go to dashboard', 'D-03-UnderReview.dc.html', 'sm'), nova_av('xs'),
    req('user', 'Profile basics', 'Completed during sign-up', tagv('Complete', 'green'), ghost('Review', '#', 'xs'), 'ok', 'done'),
    req('quiz', 'Agreements &amp; declarations', 'Signed 20 Nov', tagv('Complete', 'green'), ghost('Review', 'R-11-Declarations.dc.html', 'xs'), 'ok', 'done'),
    req('valid', 'Verify your identity', 'Verified 20 Nov', tagv('Verified', 'green'), '', 'ok', 'done'),
    req('file', 'Credentials &amp; evidence', '5 items · editable until reviewers start', '<span class="ds-tag"><i class="vd-pul gy"></i>Submitted</span>', ghost('Review', 'R-10c-EvidenceReady.dc.html', 'xs'), 'ok', 'done'),
    after())

APPROVED = '<div class="vd-cele" aria-hidden="true">%s</div>' % kit.conf() + head('<span class="vd-seal">%s</span><span class="ds-tag green vd-stp">%sApplication approved</span>' % (ck(26, 3), ck(12)),
    'You’re approved, Ada.', 'Reviewers approved your application on 23 Nov. Your training is open now.', '', 'out') + '''
%s
<details class="ds-card vd-card rq-acc ob-in4"><summary><b>Your requirements</b><span class="vd-k">4 of 4 · reviewed 23 Nov</span>%s</summary>
<ol class="rq-list">%s%s%s%s</ol></details>
%s''' % (after(True), ic('down', 16),
    req('user', 'Profile basics', 'Completed during sign-up', tagv('Complete', 'green'), '', 'ok', 'done'),
    req('quiz', 'Agreements &amp; declarations', 'Signed 20 Nov', tagv('Complete', 'green'), '', 'ok', 'done'),
    req('valid', 'Verify your identity', 'Verified 20 Nov', tagv('Verified', 'green'), '', 'ok', 'done'),
    req('file', 'Credentials &amp; evidence', 'Reviewed 23 Nov', tagv('Approved', 'green'), '', 'ok', 'done'),
    PAYOUT)

RSTATES = [('hub', HUB, 'cb'), ('submitted', SUBMITTED, 'gy'), ('approved', APPROVED, 'ok')]
RJS = Toggles().js() + SHELL_JS + '''var TONES = %s;
class Component extends DCLogic {
  renderVals() {
    var r = this.props.r || 'hub', v = togVals(this);
    Object.keys(TONES).forEach(function (k) { v['r_'.concat(k)] = k === r; });
    v.tone = TONES[r]; v.rootCls = 'v-app';
    shellVals(this, v);
    return v;
  }
}''' % json.dumps({k: t for k, _, t in RSTATES})
write('Readiness.dc.html', doc('Validator · Readiness · shared source', BASE, shell('Readiness', BADGES, ''.join(
    '<sc-if value="{{r_%s}}" hint-placeholder-val="{{ %s }}">%s</sc-if>' % (k, 'true' if k == 'hub' else 'false', h) for k, h, _ in RSTATES), 'Readiness'), RJS, (1440, 1300)))

# ================================================================ Identity check (R-02 … R-07), focus mode
T = Toggles()
ISTEPS = ['Document', 'Photos', 'Liveness', 'Submit']
def stepper(n):
    return '<ol class="id-steps" aria-label="Step %d of 4">%s</ol>' % (n + 1, ''.join(
        '<li class="%s"><span>%s</span>%s</li>' % ('d' if i < n else ('n' if i == n else ''), ck(11) if i < n else i + 1, t) for i, t in enumerate(ISTEPS)))
def tips(title, rows):
    return '<div class="id-tips"><span class="vd-k">%s</span><ul>%s</ul></div>' % (title, ''.join('<li>%s<span>%s</span></li>' % (ck(12), r) for r in rows))
def flow(n, h1, sub, left, card, acts):
    return '''<div class="id-wrap"><div class="id-l ob-in"><span class="vd-k">About 5 minutes</span><h1 class="vd-h1">%s</h1><p class="vd-sub">%s</p>%s</div>
<section class="id-card ob-in2">%s%s<div class="id-acts">%s</div></section></div>''' % (h1, sub, left, stepper(n), card, acts)
BACK = ghost('Back', '#', 'sm')
DOCS = [('Passport', 'Photo page only', True), ('National ID card', 'Front and back', False), ('Driver’s licence', 'Front and back', False), ('Residence permit', 'Front and back', False)]
START = flow(0, 'Pick the ID you’ll use', 'It must be valid and show your full legal name.',
    tips('You’ll need', ['Your document and a well-lit room', 'A phone or laptop camera for the selfie', 'About 5 minutes']),
    '<h2>Choose your document</h2>%s<div class="fl"><span class="fl-l">Document type</span><div class="id-docs">%s</div></div>' % (
        field('Country that issued it', sel('Nigeria', 'Country')), ''.join(T.opt('%s<span class="id-dt"><b>%s</b><small>%s</small></span>' % (chip_ic('file'), a, b), on, 'doc') for a, b, on in DOCS)),
    ghost('Cancel', 'R-01-Readiness.dc.html', 'sm') + btn('Continue', 'R-03-IdUpload.dc.html', 'sm2'))
CONSENT = T.new(True)
START = START.replace('<div class="id-acts">', '<div class="jn-agree id-con {{c%s}}"><button type="button" class="jn-cb" role="checkbox" aria-checked="{{a%s}}" onClick="{{x%s}}" aria-label="I agree">%s</button><span>I agree to Credalio and our identity partner processing my ID and face data to verify me. <a href="#">Privacy Policy</a>%s</span></div><div class="id-acts">' % (
    CONSENT, CONSENT, CONSENT, ck(12), tip('Your documents are encrypted and only used to verify you. Your legal name is never shown to creators.')), 1)
UPLOAD = flow(1, 'Add your passport photo page', 'Take a photo, or upload a clear scan.',
    tips('Tips', ['All four corners visible', 'No glare, blur or fingers covering text', 'Not expired']),
    '''<h2>Photo page</h2><div class="id-up"><div class="id-pp" aria-hidden="true"><span class="id-pph"></span><i></i><i></i><i class="s"></i><span class="id-mrz"></span></div>
<div class="id-upm">%s<div><b>passport_photo_page.jpg</b><small>2.1 MB · readable</small></div><a class="ds-link sm" href="#">Replace</a></div></div>
<div class="id-two"><a class="ds-ghost sm" href="#">%s<span>Retake with camera</span></a><a class="ds-ghost sm" href="#">%s<span>Upload a file instead</span></a></div>''' % (
        tagv('Clear', 'green'), ic('image', 16), ic('upload', 16)),
    BACK + btn('Continue', 'R-04-IdSelfie.dc.html', 'sm2'))
SELFIE = flow(2, 'Take a selfie', 'We match it to your document photo. It’s never shown on your profile.',
    tips('Tips', ['Face the light, remove glasses and hats', 'Keep a neutral expression', 'Only you in the frame']),
    '<h2>Fit your face inside the oval</h2><div class="id-cam"><div class="id-oval"><span class="id-face">%s</span></div><span class="id-live"><i class="lv-d"></i>Camera on</span></div>' % av(ME, 'AO', 150),
    BACK + btn('Take photo &amp; submit', 'R-05-IdChecking.dc.html', 'sm2'))

def outcome(tone, emb, pill, h1, sub, cards, cta, links, conf=False):
    return '''<div class="id-out ob-in">%s<div class="ko-emb ko-v %s" aria-hidden="true">%s<span class="ko-halo"></span><span class="ko-disc">%s</span></div>%s<h1 class="vd-h1">%s</h1><p class="vd-sub">%s</p>
<div class="id-oc ob-in2">%s</div><div class="id-cta">%s</div><p class="id-links">%s</p></div>''' % (
        '', tone, kit.conf() if conf else '', emb, pill, h1, sub, cards, cta, links)
LINKS = '<a href="R-01-Readiness.dc.html">Back to Readiness</a><a href="D-01-NewJoined.dc.html">Go to dashboard</a>'
CHECKING = outcome('gy', '<i class="id-spin"></i>', '<span class="ds-tag"><i class="vd-pul gy"></i>Checking</span>', 'Checking your identity',
    'Usually under 2 minutes. You can leave this page, we’ll let you know when it’s done.',
    '<ul class="id-chk"><li class="d">%s<span>Document is readable and valid</span>%s</li><li class="n"><i class="jn-sp"></i><span>Selfie matches your document</span><span class="ds-tag">Checking</span></li><li><i class="id-w"></i><span>Details match your account</span><span class="ds-tag">Waiting</span></li></ul><div class="id-nt id-nf">%s<div><span class="vd-k">Next for you</span><b>Credentials &amp; evidence</b><small>About 20 minutes per role</small></div></div>' % (ck(12), tagv('Done', 'green'), chip_ic('file')),
    btn('Add evidence meanwhile', 'R-08-Evidence.dc.html'), '<a href="R-01-Readiness.dc.html">Back to Readiness</a>')
FAILED = outcome('am', ic('warn', 30), '<span class="ds-tag amber">Action needed</span>', 'Let’s retake your photo page',
    'Nothing’s wrong with your account. The photo just wasn’t clear enough to read.',
    '''<div class="id-fx"><div class="id-why"><span class="vd-k">What went wrong</span><div class="id-glare" aria-hidden="true"><span class="id-pph"></span><i></i><i></i><span class="id-g"></span></div><p>The photo page has glare over your date of birth.</p></div>
<div class="id-try"><span class="vd-k">Try this</span><ul><li>%s<span>Move away from windows and lamps</span></li><li>%s<span>Lay the document flat on a dark surface</span></li></ul>
<div class="id-att"><b>2 of 3</b> attempts left%s</div></div></div>''' % (ck(12), ck(12), tip('After 3 attempts, our support team reviews your documents by hand.')),
    btn('Retake photo page', 'R-03-IdUpload.dc.html'), '<a href="#">Contact support</a><a href="R-01-Readiness.dc.html">Back to Readiness</a>')
VERIFIED = outcome('', TICK, '<span class="ds-tag green">%sVerified</span>' % ck(12), 'Identity verified',
    'Thanks, Ada. One step left: add evidence for your roles.',
    '''<div class="id-badge">%s<div><b>Ada Ononuju</b><small>Passport · Nigeria · 20 Nov, 13:12</small></div>%s</div>
<div class="id-next"><div class="id-rb"><span class="vd-k">Readiness</span><b>3 of 4 done</b><div class="vd-bar"><i style="width: 75%%"></i></div></div>
<div class="id-nt">%s<div><span class="vd-k">Next for you</span><b>Credentials &amp; evidence</b><small>About 20 minutes</small></div></div></div>''' % (chip_ic('valid', 'ok'), '', chip_ic('file')),
    btn('Add evidence', 'R-08-Evidence.dc.html'), LINKS, True)

ISTATES = [('start', START), ('upload', UPLOAD), ('selfie', SELFIE), ('checking', CHECKING), ('failed', FAILED), ('verified', VERIFIED)]
IJS = T.js() + SHELL_JS + '''var IS = %s;
class Component extends DCLogic {
  renderVals() {
    var i = this.props.i || 'start', v = togVals(this);
    IS.forEach(function (k) { v['i_'.concat(k)] = k === i; });
    v.tone = {failed: 'am', verified: 'ok', checking: 'gy'}[i] || 'cb'; v.rootCls = 'v-app';
    v.fSub = i === 'verified' ? 'Readiness · 3 of 4 done' : 'Readiness · task 3 of 4';
    shellVals(this, v);
    return v;
  }
}''' % json.dumps([k for k, _ in ISTATES])
IBODY = ''.join('<sc-if value="{{i_%s}}" hint-placeholder-val="{{ %s }}">%s</sc-if>' % (k, 'true' if k == 'start' else 'false', h) for k, h in ISTATES) + '<div class="id-scene" aria-hidden="true"></div>'
write('Identity.dc.html', doc('Validator · identity check · shared source', BASE, focus('Verify your identity', '{{fSub}}', '<span class="id-pw">%sEncrypted</span>' % ic('lock', 13), IBODY, '', 'R-01-Readiness.dc.html'), IJS, (1440, 900)))

BOARDS = [('R-01-Readiness', 'Readiness · 2 of 4', 'Readiness', {'r': 'hub'}),
          ('R-02-IdStart', 'Identity · choose document', 'Identity', {'i': 'start'}),
          ('R-03-IdUpload', 'Identity · upload photos', 'Identity', {'i': 'upload'}),
          ('R-04-IdSelfie', 'Identity · selfie', 'Identity', {'i': 'selfie'}),
          ('R-05-IdChecking', 'Identity · checking', 'Identity', {'i': 'checking'}),
          ('R-06-IdFailed', 'Identity · couldn’t verify', 'Identity', {'i': 'failed'}),
          ('R-07-IdVerified', 'Identity · verified', 'Identity', {'i': 'verified'}),
          ('R-12-Readiness4', 'Readiness · 4 of 4, submitted', 'Readiness', {'r': 'submitted'}),
          ('R-13-ReadinessDone', 'Readiness · approved, orientation next', 'Readiness', {'r': 'approved'})]
H = json.load(open(os.path.join(HERE, 'vb3_h.json'))) if os.path.exists(os.path.join(HERE, 'vb3_h.json')) else {}
for code, title, target, props in BOARDS:
    write(code + '.dc.html', wrapper(title + ' · Desktop', target, props, 1440, H.get(code + '.dc.html', 1300 if target == 'Readiness' else 900)))
    write(code + '-Mobile.dc.html', wrapper(title + ' · Mobile', target, props, 390, H.get(code + '-Mobile.dc.html', 1800)))
json.dump([[c, t, p] for c, t, _, p in BOARDS], open(os.path.join(HERE, 'vb3_boards.json'), 'w'))
print('ok', len(BOARDS) * 2 + 2, 'files')
