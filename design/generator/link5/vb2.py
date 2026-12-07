"""Link 5 · Batch 2: becoming a validator (sign-up) and qualification status.

Join.dc.html  sign-up flow, same language as the Link 1 onboarding (logo bar, Back + 5-step track, centred column,
              campus scene) plus a live "validator pass" on desktop that fills in as Ada answers.
  prop step: start | expertise | roles | roledetail | areas | copilot   (cycle 2)
  prop role: sm | ev | av  (role details pop-up)
Client content kept; layouts designed from scratch.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from v5kit import *
from l4kit import field, sel
think = kit.think
INBOX = '/_blob/ccb164a0cb1992db026f30d31d99a2cc'

T = Toggles()
STEPS = ['About you', 'Expertise', 'Roles', 'Copilot', 'Review']
GOOGLE = '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path fill="#4285F4" d="M22.6 12.3c0-.8-.1-1.5-.2-2.3H12v4.3h6c-.3 1.4-1 2.5-2.2 3.3v2.8h3.6c2-1.9 3.2-4.7 3.2-8.1z"></path><path fill="#34A853" d="M12 23c3 0 5.5-1 7.3-2.7l-3.6-2.8c-1 .7-2.2 1.1-3.7 1.1-2.9 0-5.3-1.9-6.2-4.6H2.1v2.9C3.9 20.5 7.7 23 12 23z"></path><path fill="#FBBC05" d="M5.8 14c-.2-.7-.4-1.4-.4-2.1s.1-1.4.4-2.1V6.9H2.1C1.4 8.4 1 10.1 1 12s.4 3.6 1.1 5.1z"></path><path fill="#EA4335" d="M12 5.4c1.6 0 3.1.6 4.2 1.7l3.2-3.2C17.5 2.1 15 1 12 1 7.7 1 3.9 3.5 2.1 6.9L5.8 9.8C6.7 7.2 9.1 5.4 12 5.4z"></path></svg>'
APPLE = '<svg width="18" height="18" viewBox="0 0 24 24" fill="#0B1433" aria-hidden="true"><path d="M16.4 12.6c0-2.6 2.1-3.8 2.2-3.9-1.2-1.8-3.1-2-3.7-2-1.6-.2-3.1.9-3.9.9s-2-.9-3.4-.9c-1.7 0-3.3 1-4.2 2.6-1.8 3.1-.5 7.7 1.3 10.2.9 1.2 1.9 2.6 3.2 2.6s1.8-.8 3.3-.8 2 .8 3.4.8 2.3-1.3 3.1-2.5c1-1.4 1.4-2.8 1.4-2.9 0 0-2.7-1-2.7-4.1zM13.9 4.9c.7-.9 1.2-2 1.1-3.2-1 0-2.3.7-3 1.6-.7.8-1.2 2-1.1 3.1 1.1.1 2.3-.6 3-1.5z"></path></svg>'

def track(n, label):
    segs = ''.join('<i class="%s"></i>' % ('d' if i < n else ('n' if i == n else '')) for i in range(5))  # whole segments, the current one fills in
    return ('<div class="jn-track"><a class="ds-ghost sm jn-back" href="#">%s<span>Back</span></a>'
            '<div class="jn-steps" aria-label="Step %d of 5, %s"><div class="jn-bar">%s</div><span>Step %d of 5 · <b>%s</b></span></div></div>') % (ic('back', 16) if False else '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5"></path><path d="m11 6-6 6 6 6"></path></svg>', n + 1, label, segs, n + 1, label)

# ---------------------------------------------------------------- the validator pass (fills in as you go)
COPS = [('Nova', NOVA_IMG), ('Maya', MAYA), ('Alex', ALEX), ('Sage', SAGE)]
def vpass(level):
    """level 0 empty · 1 name + field · 2 + roles · 3 + Copilot"""
    name = ('<b class="jp-n">Ada Ononuju</b>' if level >= 0.5 else '<b class="jp-n ph">Your name</b>') + ('<small class="jp-f">Data &amp; Analytics · 8+ years</small>' if level >= 1 else '<small class="jp-f ph">Your field · years</small>')
    face = av(ME, 'AO', 64, 'jp-av') if level >= 0.5 else '<span class="jp-av q">?</span>'
    roles = ('<div class="jp-roles"><span class="ds-tag blue">Subject Matter</span><span class="ds-tag blue">Educational</span></div>' if level >= 2
             else '<div class="jp-ph">Roles appear here</div>')
    cop = ('<div class="jp-cop"><span class="nv-av sm"><img src="%s" alt=""></span><div><b>Nova</b><small>Your Copilot · Collaborative</small></div><span class="jp-rdy"><i class="lv-d"></i>Ready</span></div>' % NOVA_IMG if level >= 3
           else '<div class="jp-ph">Your Copilot appears here</div>')
    stamp = '<span class="jp-stamp">%sProfile created · Readiness 2 of 4</span>' % ck(11) if level >= 4 else ''
    pt = tip('It fills in as you go. Creators see your name, field and approved roles once you qualify.')
    return '''<aside class="jn-pass l%d" aria-label="Your validator pass preview"><div class="jp-top"><span class="lg-mark jp-mk"></span><span class="jp-k">Validator pass%s</span><span class="ds-tag glass">Applicant</span></div>
<div class="jp-body">%s<div class="jp-id">%s</div>%s%s%s</div>
</aside>''' % (int(level), pt, face, name, roles, cop, stamp)

# ---------------------------------------------------------------- OB-01 · start
START = '''<main class="jn-main start">
<span class="jn-eye ob-in">%sValidator Studio</span>
<h1 class="jn-h1 ob-in">Become a Credalio Validator</h1>
<p class="jn-sub ob-in2">Review learning in your field, help creators improve and earn for expert work.</p>
<ul class="jn-why ob-in2"><li>%s<span>About 5 minutes</span></li><li>%s<span>Qualify through training</span></li><li>%s<span>Your own AI Copilot</span></li></ul>
<div class="jn-auth ob-in3"><label class="jn-email"><span class="sr-only">Email address</span><input class="ds-in lg" placeholder="Your email address"></label>%s</div>
<div class="jn-or ob-in3"><span>or</span></div>
<div class="jn-sso ob-in3"><a class="ds-ghost" href="#">%s<span>Continue with Google</span></a><a class="ds-ghost" href="#">%s<span>Continue with Apple</span></a></div>
<p class="jn-terms ob-in3">By continuing, you agree to Credalio’s <a href="#">Terms</a> and <a href="#">Privacy Policy</a>.</p>

</main>''' % (ic('valid', 14), ic('clock', 16), ic('badge', 16), SPARK, btn('Continue with email', 'OB-04-Code.dc.html'), GOOGLE, APPLE)

# ---------------------------------------------------------------- OB-07 · expertise
SPEC = [('Data Analysis', True), ('SQL', True), ('Business Intelligence', True), ('Data Visualisation', False), ('Statistics', False), ('Machine Learning', False)]
EXPERTISE = track(1, 'Expertise') + '''<main class="jn-main">
<h1 class="jn-h1 ob-in">What’s your expertise?</h1>
<p class="jn-sub ob-in2">Tell us where you’re strongest. You can add more areas later.</p>
<div class="jn-form ob-in3">
<div class="jn-g2">%s%s</div>
%s
%s
</div>
%s
</main>''' % (field('Industry', sel('Technology', 'Industry')), field('Domain', sel('Data &amp; Analytics', 'Domain')),
             field('Specialisation <i class="jn-cnt">3 of 3</i>', '<div class="jn-chips full">%s</div>' % ''.join(T.chip(l, on) for l, on in SPEC), 'Pick up to 3. The first one leads your profile. Untick one to swap.'),
             field('Years in this field', T.seg(['Under 3', '3–7', '8+'], 2), '', 'What you add here is claimed, not approved yet. Evidence and assessments check it later.'),
             '<div class="jn-acts">%s</div>' % btn('Choose my roles', 'OB-08-Roles.dc.html'))

# ---------------------------------------------------------------- OB-08 · roles (+ OB-08b details pop-up)
ROLES = [('sm', 'Subject Matter Validator', 'Is the content accurate, current and deep enough?', 'target', True),
         ('ev', 'Educational Validator', 'Does the course help people learn: outcomes, structure, activities?', 'path', True),
         ('av', 'Assessment Validator', 'Do quizzes and projects really measure the outcomes?', 'quiz', False)]
def role_cards():
    h = ''
    for k, t, q, icn, on in ROLES:
        kk = T.new(on)
        h += ('<div class="jn-role {{c%s}}"><button type="button" class="jn-rsel" aria-pressed="{{a%s}}" onClick="{{x%s}}">%s<span class="jn-rt"><b>%s</b><small>%s</small></span><span class="ds-opt-ck">%s</span></button>'
              '<a class="jn-more" href="OB-08b-RoleDetails%s.dc.html">%s<span>What this role involves</span></a></div>') % (kk, kk, kk, chip_ic(icn), t, q, ck(12), {'sm': 'SMV', 'ev': 'EV', 'av': 'AV'}[k], ic('help', 15))
    return h
ROLES_P = track(2, 'Roles') + '''<main class="jn-main wide">
<h1 class="jn-h1 ob-in">Which roles do you want?</h1>
<p class="jn-sub ob-in2">Choose one or more. Each role is qualified <span class="nw">separately.%s</span></p>
<div class="jn-roles ob-in3">%s</div>
<div class="jn-also ob-in3"><span class="vd-k">Later, after you qualify in a core role</span><div class="jn-chips"><span class="ds-tag line lg">%sAI Review</span><span class="ds-tag line lg">%sSecurity &amp; Privacy Review</span></div></div>
<div class="jn-acts ob-in3">%s</div>
</main>''' % (tip('Who leads a case is decided per case by the roles assigned. It isn’t a role you pick here.'), role_cards(),
             ic('lock', 12), ic('lock', 12), btn('Set my areas', 'OB-09-RoleAreas.dc.html'))

RD = {'sm': ('Subject Matter Validator', 'Checks the course is accurate, current and deep enough for its level.', 'target',
             ['Facts, examples and terminology are correct and up to date', 'Depth matches the stated level and outcomes', 'Sources, tools and versions are current'],
             ['5+ years of hands-on work in the area', 'Evidence of recent practice: work samples, portfolio or publications', 'At least one credential or reference for the area'], '4–6 hours', '₦45,000'),
      'ev': ('Educational Validator', 'Checks the course helps people learn: clear outcomes, sensible structure, useful activities.', 'path',
             ['Learning outcomes are clear and measurable', 'Lessons build in a sensible order', 'Activities and examples help learners practise'],
             ['5+ years in training, facilitation or instructional design', 'Evidence of programmes you designed or delivered', 'A training qualification or reference (recommended)'], '3–5 hours', '₦40,000'),
      'av': ('Assessment Validator', 'Checks quizzes, assignments and projects really measure the outcomes.', 'quiz',
             ['Questions match the outcomes they claim to test', 'Marking criteria are fair and clear', 'Difficulty fits the level, with no trick questions'],
             ['5+ years writing or marking assessments', 'Examples of assessments or rubrics you created', 'An assessment or training credential (recommended)'], '3–4 hours', '₦40,000')}
CHOSEN = {'sm', 'ev'}
def role_detail(k):
    t, d, icn, rev, need, hrs, pay = RD[k]
    tabs = ''.join('<a href="OB-08b-RoleDetails%s.dc.html" class="%s" role="tab" aria-selected="%s">%s</a>' % ({'sm': 'SMV', 'ev': 'EV', 'av': 'AV'}[j], 'on' if j == k else '', 'true' if j == k else 'false', (ck(11) if j in CHOSEN else '') + {'sm': 'Subject Matter', 'ev': 'Educational', 'av': 'Assessment'}[j]) for j in ['sm', 'ev', 'av'])
    path = ''.join('<li><span class="jn-pn">%d</span><span>%s</span></li>' % (i + 1, s) for i, s in enumerate(['Application approved', 'Orientation', 'Role training', 'Workspace assessment']))
    return '''<a class="jn-scrim" href="OB-08-Roles.dc.html" aria-label="Close"></a>
<div class="jn-dlg" role="dialog" aria-modal="true" aria-label="%s">
<div class="jn-dh"><div class="jn-dtabs" role="tablist">%s</div><a class="ds-x sm" href="OB-08-Roles.dc.html" aria-label="Close">%s</a></div>
<div class="jn-dbody"><div class="jn-dhero">%s<div><h2>%s</h2><p>%s</p></div></div>
<div class="jn-dfacts"><div><span class="vd-k">Typical case</span><b>%s</b></div><div><span class="vd-k">Pay per case</span><b>%s</b></div><div><span class="vd-k">Pass mark</span><b>80%%</b></div></div>
<div class="jn-dgr"><section><h3>What you’ll review</h3><ul class="vd-chk">%s</ul></section><section><h3>What you’ll need to qualify</h3><ul class="jn-need">%s</ul></section></div>
<section class="jn-dpath"><h3>Before you get assignments</h3><ol>%s</ol></section></div>
<div class="jn-dacts">%s</div></div>''' % (t, tabs, ic('x', 16), chip_ic(icn), t, d, hrs, pay,
        ''.join('<li><span class="vd-dot"></span><div><b>%s</b></div></li>' % x for x in rev),
        ''.join('<li>%s<span>%s</span></li>' % (ic('file', 15), x) for x in need), path,
        ('<span class="ds-tag blue lg">%sSelected</span><a class="ds-link sm jn-rm" href="OB-08-Roles.dc.html">Remove this role</a>' % ck(12)) if k in CHOSEN else btn('Choose this role', 'OB-08-Roles.dc.html', 'sm2'))

# ---------------------------------------------------------------- OB-09 · areas per role
def area_card(t, icn):
    return '''<section class="jn-area"><div class="jn-ah">%s<b>%s</b><a class="ds-link sm" href="#">Edit</a></div>
<p class="jn-crumb">Technology %s Data &amp; Analytics · 8+ years</p>
<div class="jn-chips">%s%s%s</div>
<button type="button" class="jn-add">%s<span>Add another area</span></button></section>''' % (chip_ic(icn), t, ic('chev', 13), '<span class="ds-tag blue lg">Data Analysis</span>', '<span class="ds-tag blue lg">SQL</span>', '<span class="ds-tag blue lg">Business Intelligence</span>', ic('plus', 15))
AREAS = track(2, 'Roles · areas') + '''<main class="jn-main wide">
<h1 class="jn-h1 ob-in">Your areas for each role</h1>
<p class="jn-sub ob-in2">We copied your expertise to each role. Change any role on its <span class="nw">own.%s</span></p>
<div class="jn-areas ob-in3">%s%s</div>
<div class="jn-acts ob-in3">%s</div>
</main>''' % (tip('You might explain a topic well but assess it differently, so each role keeps its own areas.'), area_card('Subject Matter Validator', 'target'), area_card('Educational Validator', 'path'), btn('Choose my Copilot', 'OB-10-Copilot.dc.html'))

# ---------------------------------------------------------------- OB-10 · choose your Copilot
STYLES = [('Concise', 'Short, direct answers', 'bolt'), ('Collaborative', 'Thinks it through with you', 'chat'), ('Detailed', 'Explains the why', 'quiz'), ('Proactive', 'Flags gaps you can check', 'search')]
SICON = {'bolt': '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2 4 14h7l-1 8 9-12h-7z"></path></svg>',
         'search': '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="11" cy="11" r="7"></circle><path d="m20 20-3.5-3.5"></path></svg>'}
def cop_pick():
    h = ''
    for i, (n, img) in enumerate(COPS):
        k = T.new(i == 0, 'cop')
        h += '<button type="button" class="jn-cp {{c%s}}" aria-pressed="{{a%s}}" onClick="{{x%s}}"><span class="jn-cpi"><img src="%s" alt=""></span><b>%s</b><span class="jn-cpk">%s</span></button>' % (k, k, k, img, n, ck(11))
    return h
def style_opts():
    h = ''
    for i, (t, d, icn) in enumerate(STYLES):
        k = T.new(i == 1, 'sty')
        h += '<button type="button" class="jn-sty {{c%s}}" aria-pressed="{{a%s}}" onClick="{{x%s}}"><span class="jn-si">%s</span><span><b>%s</b><small>%s</small></span><span class="jn-sck">%s</span></button>' % (k, k, k, SICON.get(icn) or ic(icn, 18), t, d, ck(10))
    return h
COPILOT = track(3, 'Copilot') + '''<main class="jn-main wide">
<h1 class="jn-h1 ob-in">Choose your Copilot</h1>
<p class="jn-sub ob-in2">It explains and organises your work. Decisions are always yours.</p>
<div class="jn-cop ob-in3">
<div class="jn-cr">
<div class="jn-cps" role="radiogroup" aria-label="Copilot">%s</div>
<div class="jn-g2">%s<div class="fl"><span class="fl-l">Style</span><div class="jn-stys">%s</div></div></div>
<div class="jn-prev"><div class="jn-pb nova-card">%s%s<p>Hi Ada. Shall we look at what Subject Matter validators check first? I’ll keep notes as we go, and you decide what matters.</p><small>Preview only. No Creio used.</small></div></div>
<div class="jn-acts left row">%s<p class="jn-note">Same Copilot in every studio%s</p></div>
</div></div>
</main>''' % (cop_pick(), field('Name', '<input class="ds-in" value="Nova" maxlength="30" aria-label="Copilot name">', '', 'Up to 30 characters. Change it any time in Settings.'),
             style_opts(), nova_av('sm'), think('Nova is reading your roles…'), btn('Review and finish', 'OB-11-Review.dc.html'), tip('If you also create on Credalio, you can keep this Copilot or pick one just for validation.'))


# ---------------------------------------------------------------- OB-02/03 · email entered / already registered (states of the start step)
def start_state(mode):
    h = START
    if mode == 'email':
        h = h.replace('<input class="ds-in lg" placeholder="Your email address">', '<input class="ds-in lg ok" value="ada@ononuju.com" aria-label="Email address"><span class="jn-ok">%s</span>' % ck(12))
    else:
        h = h.replace('<div class="jn-auth ob-in3"><label class="jn-email"><span class="sr-only">Email address</span><input class="ds-in lg" placeholder="Your email address"></label>%s</div>' % btn('Continue with email', 'OB-04-Code.dc.html'),
                      '<div class="jn-auth ob-in3 ex"><label class="jn-email"><span class="sr-only">Email address</span><input class="ds-in lg info" value="ada@ononuju.com"></label></div>'
                      '<p class="jn-info">%s<span><b>You already have a Credalio account.</b> Log in and we’ll add Validator to it. One account for every studio.</span></p>'
                      '<div class="jn-exa">%s<a class="ds-link sm" href="OB-01-Start.dc.html">Use a different email</a></div>' % (ic('help', 16), btn('Log in to add Validator', '#')))
    return h
EMAIL = start_state('email')
EXISTS = start_state('exists')

# ---------------------------------------------------------------- OB-04/05 · check your email
def code_step(err):
    digits = ['4', '8', '1', '', '', ''] if not err else ['', '', '', '', '', '']
    boxes = ''.join('<span class="jn-dg%s">%s</span>' % ((' f' if c else (' cur' if (i == 3 and not err) or (i == 0 and err) else '')) + (' bad' if err else ''), c) for i, c in enumerate(digits))
    msg = ('<p class="jn-err c">%s<span>That code didn’t work. Type it again, or send a new one.</span></p>' % ic('warn', 15)) if err else ''
    return """<main class="jn-main code">
<img class="jn-inbox ob-in" src="%s" alt="">
<h1 class="jn-h1 ob-in">Check your email</h1>
<p class="jn-sub ob-in2">We sent a 6-digit code to <b>ada@ononuju.com</b>.</p>
<div class="jn-code ob-in3" role="group" aria-label="6-digit code">%s</div>
%s
<div class="jn-acts ob-in3"><span class="ds-btn jn-wait" aria-disabled="true"><span>Verifies when all 6 digits are in</span></span><p class="jn-resend">%s · <a href="OB-02-Email.dc.html">Change email</a></p></div>
</main>""" % (INBOX, boxes, msg, '<a href="#">Send a new code</a>' if err else 'New code in <b>0:42</b>')
CODE, CODEERR = code_step(False), code_step(True)

# ---------------------------------------------------------------- OB-06 · about you (step 1)
ABOUT = track(0, 'About you') + """<main class="jn-main">
<h1 class="jn-h1 ob-in">What should we call you?</h1>
<p class="jn-sub ob-in2">Only your display name is shown to creators.</p>
<div class="jn-form ob-in3">
<div class="jn-g2">%s%s</div>
<div class="jn-g2">%s%s</div>
%s
%s
</div>
<div class="jn-acts">%s</div>
</main>""" % (field('Full legal name <span class="jn-pv">%sPrivate</span>' % ic('lock', 11), '<input class="ds-in" value="Ada Ononuju" aria-label="Full legal name">', '', 'Used only to verify your identity. Never shown to creators.'),
             field('Display name', '<input class="ds-in" value="Ada O." aria-label="Display name">', '', 'Creators and teams see this name.'),
             field('Language', sel('English', 'Language')), field('Country', sel('Nigeria', 'Country')),
             field('Time zone', sel('Africa/Lagos · WAT (UTC+1)', 'Time zone'), '', 'Detected from your device. It sets your deadlines and meeting times.'),
             field('Do you also create courses on Credalio?', T.seg(['Yes', 'No'], 1), '', 'We use this to keep you off cases for your own courses.'),
             btn('Add my expertise', 'OB-07-Expertise.dc.html'))

# ---------------------------------------------------------------- OB-11 · review and agree (step 5) + OB-11b terms viewer
SUMMARY = [('user', 'About you', 'Ada Ononuju · English · Nigeria · WAT (UTC+1)', 'OB-06-About'), ('target', 'Expertise', 'Data &amp; Analytics · 8+ years · Data Analysis, SQL, BI', 'OB-07-Expertise'),
           ('users', 'Roles', 'Subject Matter · Educational', 'OB-08-Roles'), ('nova', 'Copilot', 'Nova · Collaborative', 'OB-10-Copilot')]
AGREE = T.new(True)
REVIEW = track(4, 'Review') + """<main class="jn-main">
<h1 class="jn-h1 ob-in">Almost there</h1>
<p class="jn-sub ob-in2">Check your details, then create your validator profile.</p>
<ul class="jn-sum ob-in3">%s</ul>
<div class="jn-agree {{c%s}} ob-in3"><button type="button" class="jn-cb" role="checkbox" aria-checked="{{a%s}}" onClick="{{x%s}}" aria-label="I agree">%s</button><span>I agree to the <a href="OB-11b-TermsView.dc.html">Validator Terms</a> and <a href="OB-11b-TermsView.dc.html">Code of Conduct</a>, and I’ve read the <a href="OB-11b-TermsView.dc.html">Privacy Policy</a>.</span></div>
<div class="jn-acts row c">%s<p class="jn-note">Nothing is sent for review yet%s</p></div>
</main>""" % (''.join('<li>%s<div><span class="vd-k">%s</span><b>%s</b></div><a class="ds-link sm" href="%s.dc.html">Edit</a></li>' % (chip_ic(i), a, b, l) for i, a, b, l in SUMMARY),
              AGREE, AGREE, AGREE, ck(12), btn('Create my validator profile', 'OB-12-Creating.dc.html'), tip('Next, your Readiness list has 4 items. Profile and agreements are done at sign-up; then your identity check and your evidence, at your own pace.'))
TERMS = [('Your role', 'You review independently, only within your approved roles and areas. Your recommendation is yours; the final decision is made by an authorised decision-maker.'),
         ('Confidentiality', 'Creator content and case data stay inside the secure workspace. You don’t copy, share or reuse them, during a case or after it.'),
         ('Conduct', 'You declare conflicts of interest before you accept a case, decline gifts from creators, and report anything that could affect a fair review.'),
         ('Your AI Copilot', 'Nova helps you understand and organise. It never makes or changes a validation decision, and it pauses during knowledge checks and assessments.'),
         ('Payment', 'Fees are set per case and shown before you accept. Earnings are paid out to your verified account; you’re responsible for your own taxes.')]
TERMSV = """<a class="jn-scrim" href="OB-11-Review.dc.html" aria-label="Close"></a>
<div class="jn-dlg doc" role="dialog" aria-modal="true" aria-label="Validator Terms">
<div class="jn-dh"><div class="jn-dtabs" role="tablist"><a class="on" role="tab" aria-selected="true" href="#">Validator Terms</a><a role="tab" aria-selected="false" href="#">Code of Conduct</a><a role="tab" aria-selected="false" href="#">Privacy Policy</a></div><a class="ds-x sm" href="OB-11-Review.dc.html" aria-label="Close">%s</a></div>
<div class="jn-dbody"><div class="jn-doch"><h2>Validator Terms</h2><span class="vd-k">v1.0 · 1 Nov 2026 · 4 min read</span></div>
<ol class="jn-terms-l">%s</ol></div>
<div class="jn-dacts"><span class="jn-rd">%sYou’ve reached the end</span>%s</div></div>""" % (ic('x', 16), ''.join('<li><b>%s</b><p>%s</p></li>' % (a, b) for a, b in TERMS), ck(12), ghost('Back to review', 'OB-11-Review.dc.html', 'sm'))

# ---------------------------------------------------------------- OB-12 · setting up
CREATING = """<main class="jn-main mid">
<div class="jn-orb ob-in"><span class="jn-ring"></span><span class="jn-ring b"></span><span class="nv-av lg"><img src="%s" alt=""></span></div>
<h1 class="jn-h1 ob-in2">Setting up your Validator Studio</h1>
<p class="jn-sub ob-in2">This takes a few seconds.</p>
<ul class="jn-setup ob-in3"><li class="d">%s<span>Creating your validator profile</span></li><li class="d">%s<span>Preparing your Readiness list</span></li><li class="n">%s</li></ul>
<p class="jn-note c ob-in3">You’ll go straight on when it’s ready.</p>
</main>""" % (NOVA_IMG, ck(12), ck(12), think('Waking up Nova…'))

# ---------------------------------------------------------------- OB-13 · you're in (ko outcome)
READY = [('user', 'Profile basics', 'Done at sign-up'), ('quiz', 'Agreements &amp; declarations', 'Signed just now'), ('valid', 'Verify your identity', 'About 5 min'), ('file', 'Credentials &amp; evidence', 'About 20 min per role')]
YOURE_IN = """<main class="jn-main out">
<div class="ko-emb ko-v ob-in" aria-hidden="true">%s<span class="ko-halo"></span><span class="ko-disc">%s</span></div>
<span class="ds-tag green lg jn-stp ob-in">%sProfile created</span>
<h1 class="jn-h1 ob-in2">Ada, you’re on your way to becoming a Validator.</h1>
<p class="jn-sub ob-in2">Your Readiness list shows what to finish before your application is reviewed.</p>
<div class="jn-in ob-in3">
<section class="jn-rl"><div class="jn-rlh"><b>Your Readiness list</b><span class="vd-k">2 of 4 done · about 45 min to go</span></div><ol>%s</ol></section>
<section class="jn-gift"><span class="jn-gc">%s</span><div><span class="vd-k">Starter gift</span><b>200 Creio</b></div><small>For your work with Nova. The cost is always shown first.</small></section>
</div>
<div class="jn-acts">%s<p class="jn-note">You can explore now. Assignments start once you’re qualified.</p></div>
</main>""" % (kit.conf(), '<svg class="ko-tick" width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12.5 4.5 4.5L19 7.5" pathLength="1"></path></svg>',
             ck(12), ''.join('<li class="%s"><span class="jn-n">%s</span>%s<div><b>%s</b><small>%s</small></div></li>' % ('d' if n < 2 else '', ck(11) if n < 2 else n + 1, chip_ic(i, 'ok' if n < 2 else 'cb'), a, b) for n, (i, a, b) in enumerate(READY)),
             COIN('jgift', 34), btn('Enter Validator Studio', 'D-01-NewJoined.dc.html'))

STEPS_P = [('start', START, 0), ('email', EMAIL, 0), ('exists', EXISTS, 0), ('code', CODE, 0), ('codeerr', CODEERR, 0), ('about', ABOUT, 0.5), ('expertise', EXPERTISE, 1), ('roles', ROLES_P, 2), ('areas', AREAS, 2), ('copilot', COPILOT, 3), ('review', REVIEW, 3), ('creating', CREATING, 3), ('in', YOURE_IN, 4)]
RD_P = ''.join('<sc-if value="{{r_%s}}" hint-placeholder-val="{{ false }}">%s</sc-if>' % (k, role_detail(k)) for k in ['sm', 'ev', 'av'])

def body():
    blocks = ''.join('<sc-if value="{{s_%s}}" hint-placeholder-val="{{ %s }}"><div class="jn-page %s">%s%s</div></sc-if>\n' % (k, 'true' if k == 'start' else 'false', k, h, vpass(lv)) for k, h, lv in STEPS_P)
    return '''<div class="jn-root">
<header class="jn-head"><a class="jn-logo" href="#" aria-label="Credalio"><span class="lg-word"></span></a><span class="jn-hq">Already have an account?</span><a class="ds-ghost sm jn-login" href="#">Log in</a></header>
%s
<sc-if value="{{s_roledetail}}" hint-placeholder-val="{{ false }}"><div class="jn-page roles">%s%s</div>%s</sc-if>
<sc-if value="{{s_terms}}" hint-placeholder-val="{{ false }}"><div class="jn-page review">%s%s</div>%s</sc-if>
<div class="jn-scene" aria-hidden="true"></div>
</div>''' % (blocks, ROLES_P, vpass(2), RD_P, REVIEW, vpass(3), TERMSV)

JS = T.js() + '''var ST = %s;
class Component extends DCLogic {
  renderVals() {
    var s = this.props.step || 'start', r = this.props.role || 'sm', v = togVals(this);
    ST.forEach(function (k) { v['s_'.concat(k)] = k === s; });
    ['sm', 'ev', 'av'].forEach(function (k) { v['r_'.concat(k)] = k === r; });
    return v;
  }
}''' % json.dumps([k for k, _, _ in STEPS_P] + ['roledetail', 'terms'])

CSS = open(os.path.join(HERE, 'vb2.css')).read().replace('SCENE', SCENE)
write('Join.dc.html', doc('Validator sign-up · shared source', kit.KIT_CSS + '\n' + dash.DASH_CSS + l4kit.BASE_CSS + SHELL_CSS + open(os.path.join(HERE, 'vb1.css')).read() + CSS, body(), JS, (1440, 900)))

BOARDS = [('OB-01-Start', 'Become a validator · start', {'step': 'start'}),
          ('OB-02-Email', 'Sign-up · email entered', {'step': 'email'}),
          ('OB-03-EmailExists', 'Sign-up · email already registered', {'step': 'exists'}),
          ('OB-04-Code', 'Sign-up · check your email', {'step': 'code'}),
          ('OB-05-CodeError', 'Sign-up · wrong or expired code', {'step': 'codeerr'}),
          ('OB-06-About', 'Sign-up · about you', {'step': 'about'}),
          ('OB-07-Expertise', 'Sign-up · your expertise', {'step': 'expertise'}),
          ('OB-08-Roles', 'Sign-up · choose roles', {'step': 'roles'}),
          ('OB-08b-RoleDetailsSMV', 'Sign-up · Subject Matter role details', {'step': 'roledetail', 'role': 'sm'}),
          ('OB-08b-RoleDetailsEV', 'Sign-up · Educational role details', {'step': 'roledetail', 'role': 'ev'}),
          ('OB-08b-RoleDetailsAV', 'Sign-up · Assessment role details', {'step': 'roledetail', 'role': 'av'}),
          ('OB-09-RoleAreas', 'Sign-up · areas for each role', {'step': 'areas'}),
          ('OB-10-Copilot', 'Sign-up · choose your Copilot', {'step': 'copilot'}),
          ('OB-11-Review', 'Sign-up · review and agree', {'step': 'review'}),
          ('OB-11b-TermsView', 'Sign-up · terms viewer', {'step': 'terms'}),
          ('OB-12-Creating', 'Sign-up · setting up', {'step': 'creating'}),
          ('OB-13-YoureIn', 'Sign-up · you’re in', {'step': 'in'})]
_UNUSED = {'OB-07-Expertise': 'Join-Expertise', 'OB-08-Roles': 'Join-Roles', 'OB-09-RoleAreas': 'Join-Areas', 'OB-10-Copilot': 'Join-Copilot',
        'OB-08b-RoleDetailsSMV': 'Join-RoleDetails', 'OB-08b-RoleDetailsEV': 'Join-RoleDetails-EV', 'OB-08b-RoleDetailsAV': 'Join-RoleDetails-AV'}
H = json.load(open(os.path.join(HERE, 'vb2_h.json'))) if os.path.exists(os.path.join(HERE, 'vb2_h.json')) else {}
for code, title, props in BOARDS:
    write(code + '.dc.html', wrapper(title + ' · Desktop', 'Join', props, 1440, H.get(code + '.dc.html', 900), '#FFFFFF'))
    write(code + '-Mobile.dc.html', wrapper(title + ' · Mobile', 'Join', props, 390, H.get(code + '-Mobile.dc.html', 1400), '#FFFFFF'))
json.dump([[c, t, p] for c, t, p in BOARDS], open(os.path.join(HERE, 'vb2_boards.json'), 'w'))
print('ok', len(BOARDS) * 2 + 1, 'files')
