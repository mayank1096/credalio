"""Link 5 (Validator) shared pieces: validator dashboard shell, top-bar overlays, helpers.

Built on the Link 4 kit (l4kit: Toggles, doc, wrapper, icons, avatars) which itself reuses the Landing kit
(kit.py: buttons, chips, options, tags, tooltips, Nova, confetti) and the Studio shell CSS (dash.py), so the
validator screens look exactly like Links 1, 2 and 4. Blob ids are remapped to the Link 5A canvas uploads.
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'link4'))
import l4kit
from l4kit import ic, av, Toggles, doc, wrapper, tag, SPARK, kit, dash, ICON, I, COIN, btn, ghost, tip, nova_av, ck, ARROW

CANVAS = os.environ.get('V5_CANVAS', '5a')  # '5b' writes the Link 5B canvas (batches 7–12) with its own blob ids
OUT = os.path.normpath(os.path.join(HERE, '..', '..', 'canvas' + CANVAS, 'project'))

# Link 4 canvas ids -> Link 5A canvas ids (same files)
L4_TO_L5 = {
    '56bd922e46929406f00f4b18fe9b3244': 'f899d0ee53d72c915e15851b3926dd20',  # wordmark
    '6d26bb5dab742fc7a27cff4144cfd663': '96d47c692448bd06f42d85ebe77d7be3',  # mark
    '7768558e9a167cb4198a0461f26bc891': '22332982b36502fca09e259cbed9c8c7',  # Nova
    '2201db898f778e583c1885b56e2d9c62': 'a02d4bc26cd607eda43ad59820a3e76a',  # nova-card background
    '167d6259769b54fee7a18d6801741d2f': '6e3944d17f697172fc70e75cebae4143',  # av-f1
    '579b7da5420994a2a08f63fa37cbbf9f': '414dbf8f796a2db14356a7bc5b6c5197',  # av-f2 (Ada)
    'cbfe3f2bbb89728d8777e425b59db736': 'd7b2d0f2954a479d82d73ee0b59c2e53',  # av-m1
    'a4f450d2ae86bf787d69075bfb298fd4': '8cf0170ad90087925ea872f066bee264',  # av-m2
    '7aeeb145ff0fc4be2a74ed8f5683de98': 'cfa28bc5045690d25dd1e4b09bc5b481',  # auth scene
}
# Link 5A canvas ids -> Link 5B canvas ids (same files, copied assets)
L5A_TO_L5B = {
    'f899d0ee53d72c915e15851b3926dd20': 'f888b7334f603737d4ea2a78b0700d33', '96d47c692448bd06f42d85ebe77d7be3': '13cdc66fd9f8426167a28a70ae01eb0b',
    '22332982b36502fca09e259cbed9c8c7': '5e81aefe1d075233d420bdbaa49c88aa', 'a02d4bc26cd607eda43ad59820a3e76a': '3b6fdfd7d3bf9202cd5d8d38d36df66a',
    '6e3944d17f697172fc70e75cebae4143': '4396328a7b50d5fdf7a77a4a39b07c98', '414dbf8f796a2db14356a7bc5b6c5197': '4bf190356e410ee8a8f5600ff05ca1a3',
    'd7b2d0f2954a479d82d73ee0b59c2e53': '00574e35628b47dfe13dbd8123911f93', '8cf0170ad90087925ea872f066bee264': 'd2f27f2812378a2342dd01a69f10df57',
    'cfa28bc5045690d25dd1e4b09bc5b481': 'abe738936e58d9555b7e74c447bf60ee', '4ca545925fe3e8e648d8a184fc1b320a': '33e7f1cef1fedf09453d50f32714fddf',
    '30a9ad83be07516a8c048828338ee036': 'dc1fd571d1f7fe23689a707dc46faba4', '581ff95dbe10868440a96df52a8d8640': '43d46570964b8297972e0708d442e7f0',
    'ccb164a0cb1992db026f30d31d99a2cc': '97ef834e10c5bf9f332d58a9dd6f18bc'}
WORD, MARK = l4kit.WORD, l4kit.MARK
F1, F2, M1, M2 = l4kit.F1, l4kit.F2, l4kit.M1, l4kit.M2
ME = F2  # Ada Ononuju, the validator
MAYA, ALEX, SAGE = '/_blob/4ca545925fe3e8e648d8a184fc1b320a', '/_blob/30a9ad83be07516a8c048828338ee036', '/_blob/581ff95dbe10868440a96df52a8d8640'
NOVA_IMG = '/_blob/22332982b36502fca09e259cbed9c8c7'
SCENE = '/_blob/cfa28bc5045690d25dd1e4b09bc5b481'

def fix(s):
    s = l4kit.fixblobs(s)
    for a, b in L4_TO_L5.items():
        s = s.replace('/_blob/' + a, '/_blob/' + b)
    if CANVAS == '5b':
        for a, b in L5A_TO_L5B.items():
            s = s.replace('/_blob/' + a, '/_blob/' + b)
        # boards that live in canvas 5A: point to the 5B equivalent, or leave unwired
        s = s.replace('href="D-06-ActiveWork.dc.html"', 'href="ASG-001-NewAssignment.dc.html"').replace('href="UPD-001-Updates.dc.html"', 'href="#"').replace('href="D-02-Qualifying.dc.html"', 'href="#"')
        # account menu, footer and Nova quick view: the batch 12 boards live in 5B
        import re as _re
        for lbl, h in [('Validator Profile', 'VP-01-Overview'), ('Settings', 'SET-001-Account'), ('Help &amp; Support', 'HLP-001-HelpSupport')]:
            s = _re.sub(r'<a href="#">(<svg(?:(?!</svg>).)*</svg>)<span>%s</span>' % _re.escape(lbl), r'<a href="%s.dc.html">\1<span>%s</span>' % (h, lbl), s, flags=_re.S)
        s = s.replace('<a href="#">Help &amp; Support</a><a href="#">Privacy</a><a href="#">Terms</a>', '<a href="HLP-001-HelpSupport.dc.html">Help &amp; Support</a><a href="SET-005-Privacy.dc.html">Privacy</a><a href="LEG-001-Terms.dc.html">Terms</a>')
        s = s.replace('<a class="v-pf" href="#">Open Your Assistant</a>', '<a class="v-pf" href="YA-01-Home.dc.html">Open Your Assistant</a>')
    return s

def write(name, s):
    if os.environ.get('V5_NOWRITE'): return
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, name), 'w').write(fix(s))

# ---------------------------------------------------------------- validator shell (same structure as the creator shell)
VNAV = [('', [('dash', 'Dashboard', 'D-06-ActiveWork.dc.html')]),
        ('Work', [('send', 'Assignment Requests', '#'), ('valid', 'Appeals & Revalidation', 'UPD-001-Updates.dc.html'), ('assigned', 'My Validations', '#')]),
        ('Coordination', [('disc', 'Discussions', '#'), ('cal', 'Calendar', '#')]),
        ('Insight', [('analytics', 'Performance & Feedback', '#'), ('path', 'Career Progression', '#')]),
        ('Economy', [('earn', 'Earnings & Payout', '#'), ('wallet', 'Credit Wallet', '#')]),
        ('Validator', [('nova', 'Your Assistant', '#'), ('centre', 'Validation Centre', '#'), ('profile', 'Validator Profile', '#'), ('ready', 'Readiness', '#')])]
if CANVAS == '5b':
    VNAV = [('', [('dash', 'Dashboard', 'ASG-001-NewAssignment.dc.html')]),
            ('Work', [('send', 'Assignment Requests', 'ASG-001b-Invitations.dc.html'), ('valid', 'Appeals & Revalidation', '#'), ('assigned', 'My Validations', 'MV-001-Active.dc.html')]),
            ('Coordination', [('disc', 'Discussions', 'DSC-001-Inbox.dc.html'), ('cal', 'Calendar', 'CAL-001-Week.dc.html')]),
            ('Insight', [('analytics', 'Performance & Feedback', 'PER-001-Overview.dc.html'), ('path', 'Career Progression', 'PRO-003-Overview.dc.html')]),
            ('Economy', [('earn', 'Earnings & Payout', 'EAR-001-Earnings.dc.html'), ('wallet', 'Credit Wallet', '#')]),
            ('Validator', [('nova', 'Your Assistant', 'YA-01-Home.dc.html'), ('centre', 'Validation Centre', '#'), ('profile', 'Validator Profile', 'VP-01-Overview.dc.html'), ('ready', 'Readiness', 'QUAL-001-MyQualifications.dc.html')])]
GATED = {'Assignment Requests', 'Appeals & Revalidation', 'My Validations', 'Discussions', 'Calendar', 'Performance & Feedback', 'Career Progression', 'Earnings & Payout'}

def v_side(active='Dashboard', badges=None):
    badges = badges or {}
    h = ''
    for g, items in VNAV:
        if g: h += '<span class="ds-glab">%s</span>' % g
        for k, l, href in items:
            on = l == active
            b = badges.get(l)
            h += '<a href="%s" class="ds-item%s"%s>%s<span class="ci-t">%s</span>%s</a>' % (
                href, (' ds-on' if on else '') + (' gt' if l in GATED else ''), ' aria-current="page"' if on else '', ICON(I[k], 19), l, (('<span class="ds-badge">%s</span>' % b) if b else '') + (('<span class="ds-lk" title="Opens once you’re approved">%s</span>' % ic('lock', 14)) if l in GATED else ''))
    return '''<div class="ds-scrim {{navCls}}" onClick="{{toggleNav}}"></div>
<nav class="ds-side {{navCls}}" aria-label="Main"><a class="cr-lg" href="D-06-ActiveWork.dc.html" aria-label="Credalio"><span class="lg-word"></span><span class="v-studio">Validator</span></a>
<button type="button" class="ds-icon-btn ds-close" onClick="{{toggleNav}}" aria-label="Close menu">%s</button>%s</nav>''' % (ic('x', 18), h)

CREIO = '{{creioV}}'
NAIRA = '₦184,500'
def v_top(bell='5'):
    return '''<header class="ds-top">
<button type="button" class="ds-icon-btn ds-menu" onClick="{{toggleNav}}" aria-label="Open menu">%s</button>
<span class="ds-mlogo"><span class="lg-word"></span></span>
<label class="ds-search">%s<span class="sr-only">Search</span><input placeholder="Search cases, courses and discussions"></label>
<span style="flex-grow: 1"></span>
<button type="button" class="v-cop {{copOn}}" onClick="{{tCop}}" aria-label="Nova, your Copilot. %s Creio available">%s<span class="v-cop-n">Nova</span><span class="v-cop-d"></span>%s<span class="v-cop-v">%s</span></button>
<a href="#" class="ds-icon-btn ds-hide-sm" aria-label="Help">%s</a>
<button type="button" class="ds-icon-btn v-bell {{bellOn}}" onClick="{{tBell}}" aria-label="Notifications, 1 new">%s<span class="bl-c">1</span></button>
<button type="button" class="cw-me v-me {{meOn}}" onClick="{{tMe}}" aria-label="Your account">%s</button>
</header>''' % (ic('menu', 20), ic('search', 18), CREIO, nova_av('xs'), COIN('vtp', 20), CREIO, ic('help', 19), ic('bell', 19), av(ME, 'AO', 40))

FOOT = '''<footer class="v-foot"><span>© 2026 Credalio</span><span class="v-foot-l"><a href="#">Help &amp; Support</a><a href="#">Privacy</a><a href="#">Terms</a></span></footer>'''

SHELL_CSS = r'''.ds-lk{display:none;color:#AEB6CC}
.v-app .ds-item.gt{color:#8A93AD}
.v-app .ds-item.gt svg{opacity:.55}
.v-app .ds-lk{display:flex}
.v-app .ds-side .ds-badge,.v-quiet .ds-side .ds-badge{display:none}
.ds-card.nova-card{background:#FFFFFF url(/_blob/a02d4bc26cd607eda43ad59820a3e76a) center / cover no-repeat}
.nw{white-space:nowrap}
@media (min-width: 961px){.v-root{grid-template-columns:264px minmax(0,1fr)}}
.cr-lg{display:flex;align-items:center;gap:10px;padding:4px 10px 16px 10px;text-decoration:none}
.cr-lg .lg-word{height:24px}
.v-studio{display:inline-flex;align-items:center;height:22px;padding:0 9px;border-radius:999px;background:#0B1433;color:#FFFFFF;font-size:11px;font-weight:500;letter-spacing:.02em}
.ci-t{flex-grow:1;min-width:0}
.ds-mlogo{flex-grow:1}
.ds-mlogo .lg-word{height:20px}
.bl-c{position:absolute;right:-3px;top:-3px;min-width:18px;height:18px;padding:0 4px;box-sizing:border-box;border-radius:999px;background:#E5484D;color:#FFFFFF;font-size:10.5px;font-weight:600;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 2px #FFFFFF}
.cw-me{display:flex;border-radius:50%;padding:0;border:0;background:none;cursor:pointer}
.cw-me.on{box-shadow:0 0 0 3px rgba(22,82,240,.25)}
.v-bell{position:relative;border:0;cursor:pointer;font-family:inherit}
.v-bell.on{background:#EAF0FF;color:#1652F0}
.v-cop{display:inline-flex;align-items:center;gap:8px;height:40px;padding:0 14px 0 5px;border-radius:999px;border:1.5px solid #F4D98E;background:linear-gradient(135deg,#FFF1CF,#FFFAEB);color:#6B4A00;font-family:inherit;font-size:14px;font-weight:600;cursor:pointer;transition:box-shadow .2s ease,transform .2s ease}
.v-cop:hover,.v-cop.on{box-shadow:0 8px 20px -10px rgba(176,120,0,.6);transform:translateY(-1px)}
.v-cop .nv-av{width:30px;height:30px}
.nv-av.xs{width:30px;height:30px}
.v-cop-n{font-weight:500;color:#3D2700}
.v-cop-d{width:1px;height:18px;background:#EBCB7A}
.v-foot{display:flex;align-items:center;justify-content:space-between;gap:16px;margin-top:48px;padding:20px 0 4px 0;border-top:1.5px solid #E9EDF5;font-size:13px;color:#8A93AD}
.v-foot-l{display:flex;gap:20px}
.v-foot a{color:#5B6582;text-decoration:none}
.v-foot a:hover{color:#1652F0}
.v-main{position:relative;isolation:isolate;max-width:1180px;width:100%;box-sizing:border-box;padding:32px 40px 32px 40px;margin:0 auto}
.v-main::before{content:'';position:absolute;z-index:-1;left:-40px;right:-40px;top:-80px;height:340px;pointer-events:none;background:radial-gradient(60% 100% at 30% 0,rgba(22,82,240,.08),transparent 70%)}
.v-main.tn-ok::before{background:radial-gradient(60% 100% at 30% 0,rgba(15,107,69,.11),transparent 70%)}
.v-main.tn-am::before{background:radial-gradient(60% 100% at 30% 0,rgba(214,140,20,.11),transparent 70%)}
.v-main.tn-gy::before{background:radial-gradient(60% 100% at 30% 0,rgba(91,101,130,.08),transparent 70%)}
.ds-root:has(.v-ov) .ds-top{position:relative;z-index:40}
@media (max-width: 960px){
.v-main{padding:28px 16px 28px 16px}
.v-cop{padding:0 10px 0 4px;gap:6px;font-size:13px}
.v-cop .nv-av{width:26px;height:26px}
.v-cop-n,.v-cop-d{display:none}
.v-foot{flex-direction:column;align-items:flex-start;gap:10px}
.cr-lg .v-studio{display:none}
}
'''

def chip_ic(name, tone='cb'):
    return '<span class="vd-ic %s">%s</span>' % (tone, ic(name, 19))


# ---------------------------------------------------------------- top-bar overlays (bell, account, Nova quick view, Ask Nova)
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
<span class="v-ctx">%sContext: {{ctx}}</span>
<div class="v-askb"><div class="v-bub">%s<p>Hi Ada. I can explain requirements, find guides and help you organise your notes. <b>I never make validation decisions.</b></p></div>
<div class="v-sugs"><button type="button" class="v-sug">%s<span>Summarise Amara’s response to F-012</span></button><button type="button" class="v-sug">%s<span>What’s due this week?</span></button><button type="button" class="v-sug">%s<span>Explain the clarification stage</span></button></div></div>
<div class="v-askf"><label class="v-in"><span class="sr-only">Message Nova</span><input placeholder="Message Nova"></label><button type="button" class="v-send" aria-label="Send">%s</button></div>
<small class="v-askn">Cost shown before anything is charged.</small></aside>''' % (
    nova_av(), COIN('vak', 18), CREIO, ic('x', 18), ic('target', 14), nova_av('sm'), SPARK, SPARK, SPARK, ARROW)


def shell(active, badges, inner, ctx='Dashboard'):
    ovs = ''.join('<sc-if value="{{o_%s}}" hint-placeholder-val="{{ false }}"><div class="v-ov v-ov-%s">%s</div></sc-if>' % (k, k, h) for k, h in [('bell', BELL), ('me', ME_P), ('cop', COP), ('ask', ASK.replace('{{ctx}}', ctx))])
    return '''<div class="ds-root v-root {{rootCls}}">
%s
<div style="min-width: 0; display: flex; flex-direction: column; position: relative">
%s
%s
<main class="ds-main v-main tn-{{tone}}">
%s
%s
</main>
</div>
</div>''' % (v_side(active, badges), v_top(), ovs, inner, FOOT)

SHELL_JS = '''function shellVals(self, v) {
  var ov = self.state.ov !== undefined ? self.state.ov : (self.props.ov || '');
  ['bell', 'me', 'cop', 'ask'].forEach(function (k) { v['o_'.concat(k)] = ov === k; });
  v.bellOn = ov === 'bell' ? 'on' : ''; v.meOn = ov === 'me' ? 'on' : ''; v.copOn = ov === 'cop' || ov === 'ask' ? 'on' : '';
  var flip = function (k) { return function () { self.setState({ ov: ov === k ? '' : k }); }; };
  v.tBell = flip('bell'); v.tMe = flip('me'); v.tCop = flip('cop'); v.tAsk = flip('ask');
  v.close = function () { self.setState({ ov: '' }); };
  v.navCls = self.state.nav ? 'ds-open' : '';
  v.toggleNav = function () { self.setState({ nav: !self.state.nav }); };
  if (!v.tone) v.tone = 'cb';
  if (!v.rootCls) v.rootCls = '';
  v.creioV = v.rootCls.indexOf('v-app') > -1 ? '200' : '1,240';
  return v;
}
'''

def head(eyebrow, h1, sub, strip, ecls=''):
    return ('<div class="vd-head ob-in"><div class="vd-hl"><span class="vd-eye %s">%s</span><h1 class="vd-h1">%s</h1><p class="vd-sub">%s</p></div>'
            '<div class="vd-strip">%s</div></div>') % (ecls, eyebrow, h1, sub, strip)

def focus(title, sub, right, inner, progress='', close='#'):
    """Focus mode for flows and tasks: no sidebar, slim bar with close, title and progress."""
    return '''<div class="vf-root {{rootCls}}">
<header class="vf-bar"><a class="ds-x sm" href="%s" aria-label="Close">%s</a><div class="vf-t"><b>%s</b><small>%s</small></div>%s<span style="flex-grow: 1"></span>%s</header>
%s
<main class="vf-main tn-{{tone}}">
%s
</main>
</div>''' % (close, ic('x', 16), title, sub, ('<div class="vf-p">%s</div>' % progress) if progress else '', right, ''.join('<sc-if value="{{o_%s}}" hint-placeholder-val="{{ false }}"><div class="v-ov v-ov-%s">%s</div></sc-if>' % (k, k, h) for k, h in [('ask', ASK.replace('{{ctx}}', title))]), inner)

FOCUS_CSS = r'''.vf-root{min-height:100vh;background:#F7F9FD;position:relative;font-family:'Google Sans','Google Sans Text','Helvetica Neue',system-ui,sans-serif;color:#0B1433}
.vf-bar{position:sticky;top:0;z-index:30;display:flex;align-items:center;gap:16px;height:68px;padding:0 28px;box-sizing:border-box;background:rgba(255,255,255,.94);backdrop-filter:blur(10px);border-bottom:1.5px solid #E6EAF3}
.vf-t{display:flex;flex-direction:column;min-width:0}
.vf-t b{font-size:15px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vf-t small{font-size:12.5px;color:#8A93AD;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vf-p{display:flex;align-items:center;gap:10px;margin-left:24px;font-size:13px;font-weight:500;color:#5B6582}
.vf-main{position:relative;isolation:isolate;max-width:1240px;width:100%;box-sizing:border-box;padding:28px 40px 40px 40px;margin:0 auto}
.vf-main::before{content:'';position:absolute;z-index:-1;left:-40px;right:-40px;top:-60px;height:320px;pointer-events:none;background:radial-gradient(60% 100% at 30% 0,rgba(22,82,240,.07),transparent 70%)}
@media (max-width: 960px){
.vf-bar{height:60px;padding:0 14px;gap:10px}
.vf-p{display:none}
.vf-main{padding:20px 16px 32px 16px}
}
'''

def ring(pct, big, small, uid, size=132, green=False):
    r = 52; c = 2 * 3.14159 * r
    c1, c2 = ('#2BB673', '#0F6B45') if green else ('#5C86FF', '#1652F0')
    return (('<div class="vd-ring" style="width: %dpx; height: %dpx"><svg viewBox="0 0 120 120" aria-hidden="true"><defs><linearGradient id="%s" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="C1"></stop><stop offset="1" stop-color="C2"></stop></linearGradient></defs>'
            '<circle cx="60" cy="60" r="%d" class="vd-ring-t"></circle><circle cx="60" cy="60" r="%d" class="vd-ring-f" stroke="url(#%s)" style="stroke-dasharray: %.1f; --off: %.1f"></circle></svg>'
            '<span class="vd-ring-c"><b>%s</b><small>%s</small></span></div>') % (size, size, uid, r, r, uid, c, c * (1 - pct / 100.0), big, small)).replace('C1', c1).replace('C2', c2)
