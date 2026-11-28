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

OUT = os.path.normpath(os.path.join(HERE, '..', '..', 'canvas5a', 'project'))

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
WORD, MARK = l4kit.WORD, l4kit.MARK
F1, F2, M1, M2 = l4kit.F1, l4kit.F2, l4kit.M1, l4kit.M2
ME = F2  # Ada Ononuju, the validator

def fix(s):
    s = l4kit.fixblobs(s)
    for a, b in L4_TO_L5.items():
        s = s.replace('/_blob/' + a, '/_blob/' + b)
    return s

def write(name, s):
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, name), 'w').write(fix(s))

# ---------------------------------------------------------------- validator shell (same structure as the creator shell)
VNAV = [('', [('dash', 'Dashboard', 'D-06-ActiveWork.dc.html')]),
        ('Work', [('send', 'Assignment Requests', '#'), ('valid', 'Appeals & Revalidation', '#'), ('assigned', 'My Validations', '#')]),
        ('Coordination', [('disc', 'Discussions', '#'), ('cal', 'Calendar', '#')]),
        ('Insight', [('analytics', 'Performance & Feedback', '#'), ('path', 'Career Progression', '#')]),
        ('Economy', [('earn', 'Earnings & Payout', '#'), ('wallet', 'Credit Wallet', '#')]),
        ('Validator', [('nova', 'Your Assistant', '#'), ('centre', 'Validation Centre', '#'), ('profile', 'Validator Profile', '#'), ('ready', 'Readiness', '#')]),
        ('Account', [('settings', 'Settings', '#')])]

def v_side(active='Dashboard', badges=None):
    badges = badges or {}
    h = ''
    for g, items in VNAV:
        if g: h += '<span class="ds-glab">%s</span>' % g
        for k, l, href in items:
            on = l == active
            b = badges.get(l)
            h += '<a href="%s" class="ds-item%s"%s>%s<span class="ci-t">%s</span>%s</a>' % (
                href, ' ds-on' if on else '', ' aria-current="page"' if on else '', ICON(I[k], 19), l, ('<span class="ds-badge">%s</span>' % b) if b else '')
    return '''<div class="ds-scrim {{navCls}}" onClick="{{toggleNav}}"></div>
<nav class="ds-side {{navCls}}" aria-label="Main"><a class="cr-lg" href="D-06-ActiveWork.dc.html" aria-label="Credalio"><span class="lg-word"></span><span class="v-studio">Validator</span></a>
<button type="button" class="ds-icon-btn ds-close" onClick="{{toggleNav}}" aria-label="Close menu">%s</button>%s</nav>''' % (ic('x', 18), h)

CREIO = '1,240'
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

SHELL_CSS = r'''@media (min-width: 961px){.v-root{grid-template-columns:264px minmax(0,1fr)}}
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
