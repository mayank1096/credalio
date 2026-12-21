# deck.py <out dir>: builds the Credalio brand guidelines deck (deck.html, 1920x1080 slides) plus the logo files.
# Render: node ../../link5/pdf.js <out dir> deck.html <out.pdf> l  (page size comes from the CSS @page rule)
import os, re, sys, json, shutil, math
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', '..', '..')  # design/
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
for f in ('copilot-nova', 'copilot-maya', 'copilot-alex', 'copilot-sage', 'profile-bg', 'landing-paths', 'landing-learner-think', 'landing-float', 'check-inbox-v2', 'email-confirmed', 'coming-soon', 'add-credits'):
    shutil.copy(os.path.join(D, 'illustrations', f + '.webp'), OUT)
shutil.copy(os.path.join(D, 'handoff/build/credalio-link5-developer-package/fonts/GoogleSans-latin.woff2'), OUT)
for f in ('landing-paths', 'landing-float'):  # crop the transparent margins so the scene fills its frame
    im = Image.open(os.path.join(D, 'illustrations', f + '.webp')).convert('RGBA')
    a = im.split()[3].point(lambda v: 255 if v > 24 else 0); im.crop(a.getbbox()).save(os.path.join(OUT, f + '-crop.png'))

def svgpath(f):
    s = open(os.path.join(HERE, f)).read()
    vb = re.search(r'viewBox="([^"]*)"', s).group(1); d = re.search(r' d="([^"]*)"', s).group(1)
    return vb, d
WVB, WD = svgpath('wordmark.svg'); MVB, MD = svgpath('mark.svg')
def logo(h, color='#1E4497', extra=''):
    w = h * float(WVB.split()[2]) / float(WVB.split()[3])
    return '<svg class="lg" %s width="%.1f" height="%.1f" viewBox="%s" aria-label="Credalio"><path fill="%s" d="%s"/></svg>' % (extra, w, h, WVB, color, WD)
def mark(h, color='#1E4497', extra=''):
    w = h * float(MVB.split()[2]) / float(MVB.split()[3])
    return '<svg class="mk" %s width="%.1f" height="%.1f" viewBox="%s"><path fill="%s" d="%s"/></svg>' % (extra, w, h, MVB, color, MD)

# logo files for the brand kit
LOGO = os.path.join(OUT, 'logo'); os.makedirs(LOGO, exist_ok=True)
for name, vb, d in (('wordmark', WVB, WD), ('mark', MVB, MD)):
    for cname, col in (('blue', '#1E4497'), ('navy', '#0B1433'), ('white', '#FFFFFF')):
        open(os.path.join(LOGO, 'credalio-%s-%s.svg' % (name, cname)), 'w').write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s"><path fill="%s" d="%s"/></svg>\n' % (vb, col, d))

def lum(h):
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)
def cr(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True); return (la + 0.05) / (lb + 0.05)
def ink(bg): return '#FFFFFF' if cr(bg, '#FFFFFF') > cr(bg, '#0B1433') else '#0B1433'

ICONS = json.load(open(os.path.join(HERE, 'icons.json')))
def ico(body, s=30): return '<svg width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">%s</svg>' % (s, s, body)
ARROW = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
CK = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'
INFO = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></svg>'
CREIO = ('<svg width="%d" height="%d" viewBox="0 0 64 64"><defs><linearGradient id="ga%s" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE9A3"/><stop offset=".45" stop-color="#F6C343"/><stop offset="1" stop-color="#D08A12"/></linearGradient>'
         '<linearGradient id="gb%s" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F9CF5A"/><stop offset="1" stop-color="#E2A024"/></linearGradient></defs><circle cx="32" cy="34" r="29" fill="#B8740A" opacity=".35"/>'
         '<circle cx="32" cy="32" r="29" fill="url(#ga%s)"/><circle cx="32" cy="32" r="22" fill="url(#gb%s)" stroke="#FFF1C2" stroke-opacity=".7" stroke-width="1.5"/><path d="M32 18l2.9 9.3 9.3 2.9-9.3 2.9L32 42.4l-2.9-9.3-9.3-2.9 9.3-2.9z" fill="#FFF8DF"/>'
         '<ellipse cx="23" cy="19" rx="9" ry="5" fill="#FFFFFF" opacity=".35" transform="rotate(-30 23 19)"/></svg>')
def ccoin(s): return '<svg width="%d" height="%d" viewBox="0 0 64 64"><circle cx="32" cy="34" r="29" fill="#0E3BB8"/><circle cx="32" cy="32" r="29" fill="#1652F0"/><circle cx="32" cy="32" r="22" fill="none" stroke="#6E96FF" stroke-width="1.5"/><text x="32" y="33" text-anchor="middle" dominant-baseline="central" font-family="GS" font-weight="700" font-size="28" fill="#FFFFFF">C</text></svg>' % (s, s)
_cn = [0]
def creio(s):
    _cn[0] += 1; k = str(_cn[0]); return CREIO % (s, s, k, k, k, k)

# ---------- graphics ----------
def concept_grid():
    """Dot grid that rises left to right: the shape of becoming. Gold dot = the achievement at the top."""
    cols, rows, c = 9, 11, 64
    heights = [2, 3, 3, 4, 5, 6, 7, 9, 11]
    pal = ['#1652F0', '#6E96FF', '#9DB8F7', '#1E4497', '#DCE5FB', '#0E3BB8', '#C8D6FA']
    out = []; seed = 7
    for x in range(cols):
        for y in range(heights[x]):
            seed = (seed * 1103515245 + 12345) % 2 ** 31
            col = pal[seed % len(pal)] if y < heights[x] - 1 else ('#1652F0' if x < cols - 1 else '#F6C343')
            sq = (seed >> 5) % 5 == 0 and not (x == cols - 1 and y == heights[x] - 1)
            cx, cy = x * c + c / 2, (rows - 1 - y) * c + c / 2
            if sq: out.append('<rect x="%g" y="%g" width="%g" height="%g" rx="6" fill="%s"/>' % (cx - 29, cy - 29, 58, 58, col))
            else: out.append('<circle cx="%g" cy="%g" r="29" fill="%s"/>' % (cx, cy, col))
    return '<svg width="%d" height="%d" viewBox="0 0 %d %d">%s</svg>' % (cols * c, rows * c, cols * c, rows * c, ''.join(out))
def mark_dots():
    """The C-mark redrawn as a dot matrix."""
    im = Image.open(os.path.join(D, 'illustrations/credalio-mark.png')).convert('RGBA').split()[3]
    n = 17; im = im.resize((n * 8, n * 8), Image.LANCZOS)
    cell = 30; out = []; pal = ['#1652F0', '#1E4497', '#6E96FF', '#0E3BB8']
    for y in range(n):
        for x in range(n):
            v = sum(im.getpixel((x * 8 + i, y * 8 + j)) for i in range(2, 7) for j in range(2, 7)) / 25
            if v > 90:
                k = (x * 7 + y * 3) % 11
                col = pal[k % 4] if k < 8 else '#9DB8F7'
                cx, cy = x * cell + cell / 2, y * cell + cell / 2
                out.append(('<rect x="%g" y="%g" width="25" height="25" rx="4" fill="%s"/>' % (cx - 12.5, cy - 12.5, col)) if k == 9 else '<circle cx="%g" cy="%g" r="12.5" fill="%s"/>' % (cx, cy, col))
    return '<svg width="%d" height="%d" viewBox="0 0 %d %d">%s</svg>' % (n * cell, n * cell, n * cell, n * cell, ''.join(out))

# ---------- slides ----------
VER = 'V1.0 · December 2026'
S = []
def slide(label, body, cls='', foot=True):
    lab = '<div class="lab">%s</div>' % label if label else ''
    S.append('<section class="sl %s">%s%s</section>' % (cls, lab, body))

# 1 cover
slide('', '<div class="cov-l">%s</div><div class="cov-m"><span>Brand guidelines</span></div><div class="cov-b"><b>Credalio</b><span>%s</span></div>' % (logo(118, '#FFFFFF'), VER), 'dark')

# 2 concept
slide('Design concept', '<div class="cg"><img src="landing-paths-crop.png" alt=""></div><div class="cc"><h1 class="disp stag"><span>The feeling</span><span class="i1">of becoming</span></h1>'
      '<div class="cr"><p class="lead">The identity of Credalio revolves around becoming: the quiet, steady feeling of turning into the next version of yourself. A design language that always shows where you are heading, how far you have come and what comes next.</p>'
      '<div class="cc-l">%s</div></div></div>' % logo(40))

# 3 values
VAL = [('Personal', 'It speaks to one person at a time. Credalio knows who you are and who you want to become, and every screen is shaped around that. Warm, human and never generic.'),
       ('Calm', 'It removes rather than adds. Space breathes, one action leads each screen, and complexity stays out of sight until you need it. Premium through restraint.'),
       ('Becoming', 'It always moves forward. Progress is visible, achievements are earned and verified, and Nova is there as a coach when guidance helps. A sense of direction on every page.')]
slide('Design values', '<div class="vg"><img src="landing-learner-think.webp" alt=""></div><div class="vl">%s</div>' % (''.join('<div><h2 class="disp">%s</h2><p>%s</p></div>' % v for v in VAL)))

# 4 logo hero
slide('', '<div class="hero">%s</div>' % logo(170))

def side(title, paras, links=()):
    return '<aside class="side"><div class="lab hd">%s</div>%s<div class="links">%s</div></aside>' % (title, ''.join('<p>%s</p>' % p for p in paras), ''.join('<span>%s</span>' % l for l in links))
def tile(inner, cap, bg='#F5F7FB', fg='#0B1433'):
    return '<figure class="tl" style="background:%s;color:%s"><div class="tl-in">%s</div><figcaption>%s</figcaption></figure>' % (bg, fg, inner, cap)
def lab_tag(word): return '<span class="ptag">%s</span>' % word

# 5 logo versions
appicon = '<div class="appi">%s</div>' % mark(84, '#FFFFFF')
tiles = [tile(logo(58), 'Credalio logo'), tile(mark(96), 'Credalio mark'), tile(appicon, 'App icon'),
         tile('<div class="lk">%s%s</div>' % (logo(40), lab_tag('Learner')), 'With product label · Learner'),
         tile('<div class="lk">%s%s</div>' % (logo(40), lab_tag('Creator')), 'With product label · Creator'),
         tile('<div class="lk">%s%s</div>' % (logo(40), lab_tag('Validator')), 'With product label · Validator')]
slide('', side('Logo versions', ['Our logo comes in a few forms. The Credalio logo is the default, used wherever there is room for it.',
                                  'The mark, the open C made of five petals, is used where the full logo can’t fit: app icons, favicons and profile images.',
                                  'Inside the product, a small navy label can name the space you are in, as the validator app does today. The same rule applies to Learner and Creator: the label always sits to the right of the logo.'],
                                 ['Logo files: SVG, in blue, navy and white']) + '<div class="g3">%s</div>' % ''.join(tiles), 'split')

# 6 clear space
X = 30
cs = ('<div class="csw"><div class="csb" style="padding:%dpx">%s<i class="c1"></i><i class="c2"></i><i class="c3"></i><i class="c4"></i></div>'
      '<div class="csx"><span>x</span> = height of the mark’s petal</div></div>') % (X, logo(120, '#1E4497', 'style="position:relative;z-index:1"'))
slide('', side('Logo clear space', ['To give the logo room to breathe, keep a clear space around it equal to the height of one petal of the mark, marked x.',
                                     'Nothing enters this space: no text, no edges, no other logos. The minimum width is 96 px on screen and 24 mm in print.']) + '<div class="panel cs">%s</div>' % cs, 'split')

# 7 logo colour
col_tiles = [('#FFFFFF', '#1E4497', 'Logo blue on white'), ('#EAF0FF', '#1E4497', 'Logo blue on soft blue'), ('#F7F9FD', '#0B1433', 'Navy on mist'),
             ('#1652F0', '#FFFFFF', 'White on cobalt'), ('#0B1433', '#FFFFFF', 'White on navy'), ('#1E4497', '#FFFFFF', 'White on logo blue')]
slide('', side('Logo colour', ['We use the logo in logo blue, navy or white. That’s it.',
                                'On white and the light blues, use logo blue. On cobalt, navy or logo blue, use white.',
                                'On the Nova gradient and other soft backgrounds, use logo blue. Never place the logo on a photo without a calm, even area behind it.']) +
      '<div class="g3 sq">%s</div>' % ''.join('<figure class="tl" style="background:%s;%s"><div class="tl-in">%s</div><figcaption style="color:%s">%s</figcaption></figure>' % (bg, 'box-shadow:inset 0 0 0 1.5px #E6EAF3' if bg == '#FFFFFF' else '', logo(46, fg), ink(bg) if bg not in ('#FFFFFF', '#EAF0FF', '#F7F9FD') else '#5B6582', cap) for bg, fg, cap in col_tiles), 'split')

# 8 don'ts
dont = [('<div style="transform:scaleX(1.45)">%s</div>' % logo(40), 'Don’t stretch or squash the logo', '#F5F7FB'),
        ('<div style="transform:rotate(-12deg)">%s</div>' % logo(44), 'Don’t rotate the logo', '#F5F7FB'),
        (logo(44, '#2BB673'), 'Don’t recolour the logo', '#F5F7FB'),
        (logo(44, '#9DB8F7'), 'Not enough contrast', '#EAF0FF'),
        ('<div style="position:relative"><div style="position:absolute;left:5px;top:6px">%s</div><div style="position:relative">%s</div></div>' % (logo(44, '#9DB8F7'), logo(44)), 'Don’t add effects or shadows', '#F5F7FB'),
        (logo(44, '#7EA0F7'), 'Don’t fade the logo', '#1652F0')]
slide('', side('Logo · please don’t', ['A few things that weaken the logo. When in doubt, use the logo as it comes, in one of the three colours, on a calm background.']) +
      '<div class="g3 sq">%s</div>' % ''.join('<figure class="tl no" style="background:%s"><div class="tl-in">%s</div><i class="slash"></i><figcaption style="color:%s">%s</figcaption></figure>' % (bg, inner, '#FFFFFF' if bg == '#1652F0' else '#5B6582', cap) for inner, cap, bg in dont), 'split')

# 9 navy & white
def sw(name, hx, h=120, extra=''):
    return '<div class="sw" style="background:%s;height:%dpx;color:%s;%s"><span>%s</span><span>%s</span></div>' % (hx, h, ink(hx), extra, name, hx)
slide('', side('Navy & white', ['Credalio is built on navy and white. Navy carries every word; white gives everything room. Together they make the product feel calm and premium.',
                                 'Text is always navy or white. Colour is for actions, status and moments, never for body text.',
                                 'Mist and the soft blues sit between them: backgrounds, cards and quiet surfaces.']) +
      '<div class="stack">%s%s<div class="row3">%s%s%s</div></div>' % (sw('Navy', '#0B1433', 400), sw('White', '#FFFFFF', 220, 'box-shadow:inset 0 0 0 1.5px #E6EAF3'),
                                                                   sw('Mist', '#F7F9FD', 220), sw('Soft blue 1', '#F5F8FF', 220), sw('Soft blue 2', '#EAF0FF', 220)), 'split')

# 10 base colours
BASE = [('Cobalt', '#EAF0FF', '#1652F0', '#0E3BB8'), ('Logo blue', '#DCE5FB', '#1E4497', '#0B1433'), ('Green', '#E7F5EE', '#2BB673', '#0F6B45'),
        ('Amber', '#FFF4E0', '#D68C14', '#8A5A00'), ('Gold', '#FFF1CF', '#F6C343', '#B8740A'), ('Red', '#FEF3F2', '#D92D20', '#B42318')]
rows = ''.join('<div class="tr3">%s%s%s</div>' % (sw(n + ' light', l, 124), sw(n, b, 124), sw(n + ' dark', d, 124)) for n, l, b, d in BASE)
slide('', side('Brand colours', ['One accent leads: cobalt. It marks the action to take and the path forward. Logo blue belongs to the logo and to quiet brand moments.',
                                  'Green, amber and red speak only about status: complete, action needed, error. Gold is reserved for Creio, the unit that powers Nova.',
                                  'Each colour has a light, base and dark tone. Use the light tone for backgrounds, the base for marks and fills, and the dark tone for text on the light tone.']) +
      '<div class="tones"><div class="th"><span>Light tones</span><span>Base tones</span><span>Dark tones</span></div>%s</div>' % rows, 'split')

# 11 interface colours
UI = [('White', '#FFFFFF'), ('Mist', '#F7F9FD'), ('Soft blue 1', '#F5F8FF'), ('Soft blue 2', '#EAF0FF'), ('Line 1', '#E6EAF3'), ('Line 2', '#D6DDEE'),
      ('Line 3', '#CBD3E6'), ('Faded label', '#8A93AD'), ('Ink 4', '#5B6582'), ('Ink 3', '#4A5578'), ('Ink 2', '#3A4566'), ('Navy', '#0B1433')]
uir = ''.join('<div class="tr3">%s</div>' % ''.join(sw(n, h, 140, 'box-shadow:inset 0 0 0 1.5px #E6EAF3' if h == '#FFFFFF' else '') for n, h in UI[i:i + 3]) for i in range(0, 12, 3))
slide('', side('Interface colours', ['The product needs a few more quiet colours for hierarchy: surfaces, dividers and secondary text.',
                                      'Surfaces go from white to mist and the soft blues. Lines separate with 1.5 px hairlines rather than boxes. Text steps down from navy through the inks to the faded label.',
                                      'Navy and the four inks pass WCAG AA for body text on white. The faded label is only for short labels and hints, never for sentences.']) +
      '<div class="tones">%s<div class="tr3 two">%s%s</div></div>' % (uir, sw('Error border', '#D92D20', 140), sw('Error text', '#B42318', 140)), 'split')

# 12 combinations
def aa(bg, inks):
    return '<div class="aa" style="background:%s;%s">%s</div>' % (bg, 'box-shadow:inset 0 0 0 1.5px #E6EAF3' if bg == '#FFFFFF' else '',
                                                                   ''.join('<span style="color:%s">Aa<small>%.1f</small></span>' % (c, cr(bg, c)) for c in inks))
combos = [('#FFFFFF', ['#0B1433', '#5B6582', '#1652F0', '#B42318']), ('#F7F9FD', ['#0B1433', '#5B6582', '#1652F0']), ('#EAF0FF', ['#0B1433', '#0E3BB8']),
          ('#1652F0', ['#FFFFFF']), ('#0B1433', ['#FFFFFF', '#AEB6CC', '#6E96FF']), ('#1E4497', ['#FFFFFF']),
          ('#E7F5EE', ['#0F6B45']), ('#FFF4E0', ['#8A5A00']), ('#FFF1CF', ['#8A5A00'])]
slide('', side('Colour combinations', ['Use these pairs to keep every screen readable. Numbers show the contrast ratio: 4.5 or more for body text, 3 or more for large headings and icons.',
                                        'Our main approach is navy text on light surfaces and white text on cobalt and navy. For status, the dark tone sits on its own light tone.'], ['WCAG 2.2 · level AA']) +
      '<div class="g3 cmb">%s</div>' % ''.join(aa(b, i) for b, i in combos), 'split')

# 13 typeface
slide('', side('Typeface', ['Google Sans is our one typeface. Its geometric, open shapes feel friendly and intelligent, and it stays clear from a 12 px label to a 96 px headline.',
                             'We use three weights. 600 for headings, buttons and key values; 500 for labels, tags and chips; 400 for everything you read.',
                             'One family keeps the product calm. Hierarchy comes from size and weight, never from a second font.'], ['Google Fonts · Google Sans']) +
      '<div class="tf"><div class="tfw"><div class="lab hd">Font weights</div><p class="w4">400 · Regular</p><p class="w5">500 · Medium</p><p class="w6">600 · Semibold</p></div>'
      '<h1 class="tfn">Google Sans</h1><div class="tfg"><p>AaBbCcDdEeFfGgHhIiJj<br>KkLlMmNnOoPpQqRrSsTt<br>UuVvWwXxYyZz</p><p>0123456789<br>!?@#$€£%&amp;*()<br>“Becoming”</p></div></div>', 'split')

# 14 type scale
SC = [('Display', 'Google Sans 600', '72 / 1.04', '−3%', '<p class="ts d">Become who you’re becoming</p>'),
      ('Heading 1', 'Google Sans 600', '36 / 1.12 · mobile 24', '−3%', '<p class="ts h1">Your learning, shaped around you</p>'),
      ('Heading 2', 'Google Sans 600', '24 / 1.2', '−2%', '<p class="ts h2">Three steps to your first credential</p>'),
      ('Body', 'Google Sans 400', '16 / 1.55', '0', '<p class="ts b">Nova looks at your goal and what you already know, then suggests the next step that moves you forward.</p>'),
      ('Button', 'Google Sans 600', '15.5', '0', '<span class="btn">Continue learning<span class="ar">%s</span></span>' % ARROW),
      ('Label · tag', 'Google Sans 500', '13 / 12', '0', '<p class="ts l">In progress · 3 of 5 complete</p>')]
slide('', side('Type usage & scaling', ['How our sizes work together. Headings are tight and confident, body text is generous and easy to read.',
                                         'On mobile, H1 drops to 24 and body stays at 14–15. Never set body text below 14 px.']) +
      '<div class="scale"><div class="sh"><span></span><span>Typeface & weight</span><span>Size / line height</span><span>Letter spacing</span></div>%s</div>'
      % ''.join('<div class="sr"><div>%s</div><span>%s</span><span>%s</span><span>%s</span></div>' % (ex, f, z, ls) for _, f, z, ls, ex in SC), 'split')

# 15 icons
fi = ''.join('<span>%s</span>' % ico(b) for b in ICONS[:40])
nav = ''.join('<span>%s</span>' % ico(b) for b in ['<path d="M6 6l12 12M18 6 6 18"/>', '<path d="M19 12H5M11 6l-6 6 6 6"/>', '<path d="M5 12h14M13 6l6 6-6 6"/>', '<path d="m15 18-6-6 6-6"/>',
                                                       '<path d="m9 18 6-6-6-6"/>', '<path d="m6 9 6 6 6-6"/>', '<path d="m18 15-6-6-6 6"/>', '<path d="M12 5v14M5 12h14"/>', '<path d="m5 12.5 4.5 4.5L19 7.5"/>'])
slide('', side('Visual language · icons', ['Icons are simple line drawings on a 24 px grid, with a 1.8 px stroke and rounded ends and joins, so they sit naturally next to Google Sans.',
                                            '<b>Settings</b><br>24 px by default, 18–20 px inside buttons and rows. Icons take the colour of their text. Icon tiles and avatars are always round, never square.']) +
      '<div class="ic"><figure class="panel ic1"><div class="icg">%s</div><figcaption>Functional icons</figcaption></figure><figure class="panel ic2"><div class="icn">%s</div><figcaption>Navigational icons</figcaption></figure></div>' % (fi, nav), 'split')

# 16 components
comp = ('<div class="cmp">'
        '<figure class="panel"><div class="crow"><span class="btn">Continue learning<span class="ar">%s</span></span><span class="ghost">Save for later</span><span class="lnk">See all</span></div><figcaption>Buttons · one cobalt primary per screen</figcaption></figure>'
        '<figure class="panel"><div class="crow"><span class="chip on">%s Data analysis</span><span class="chip">Design</span><span class="chip">Leadership</span></div><figcaption>Chips · swipe on mobile</figcaption></figure>'
        '<figure class="panel"><div class="crow"><span class="tag green">%s Complete</span><span class="tag blue">In progress</span><span class="tag amber">Action needed</span><span class="tag">Not started</span></div><figcaption>Status tags · weight 500, never bold</figcaption></figure>'
        '<figure class="panel"><div class="opt on"><b>Build a portfolio project</b><small>Recommended for your goal</small><i class="ock">%s</i></div><div class="opt"><b>Learn the theory first</b><small>About 4 hours</small><i class="ock"></i></div><figcaption>Selected option · soft blue, never the primary</figcaption></figure>'
        '<figure class="panel"><div class="tipb">Nova uses your goal to suggest what to learn next.</div><label class="inl">Your goal</label><div class="in">Become a data analyst<span class="tipi">%s</span></div><figcaption>Input and info tooltip</figcaption></figure>'
        '<figure class="panel"><div class="pth"><i class="d"></i><i class="d"></i><i class="n"></i><i></i><i></i></div><div class="pthl"><span>Explore</span><span>Enrol</span><span>Learn</span><span>Prove</span><span>Earn</span></div><figcaption>The cobalt path · our progress motif</figcaption></figure>'
        '</div>') % (ARROW, CK, CK, CK, INFO)
slide('', side('Components', ['A small set of shared pieces builds every screen. Buttons are pills; the primary is cobalt with a white circle arrow, and there is only ever one per screen.',
                               'Cards use a 16–22 px radius with 1.5 px borders, and hairlines separate what’s inside. Selected options are soft blue with a cobalt border, so they never look like the primary button.',
                               'Progress always travels along a cobalt line.']) + comp, 'split')

# illustrations
ill = ('<div class="ill"><figure class="il big"><img src="landing-float-crop.png" alt=""><figcaption>The path · hero scenes</figcaption></figure>'
       + ''.join('<figure class="il"><img src="%s.webp" alt=""><figcaption>%s</figcaption></figure>' % (f, c) for f, c in
                 (('check-inbox-v2', 'Waiting · check your inbox'), ('email-confirmed', 'Success · confirmed'), ('coming-soon', 'Coming soon'), ('add-credits', 'Wallet · add credits')))
       + '</div>')
slide('', side('Visual language · illustrations', ['Our illustrations show real people on their way somewhere: learners, creators and validators, drawn in soft blues with navy accents.',
                                                    'They live on white, fade softly at the edges and often follow a path that rises towards a flag. That path is the brand idea made visible: becoming.',
                                                    'Use them for moments that matter: welcome, waiting, success, empty and coming-soon states. Never as decoration on busy screens.']) + ill, 'split')

# 17 Nova
nova = ('<div class="nv"><div class="nvc"><div class="nvh"><span class="nva"><img src="copilot-nova.webp" alt=""></span><div><b>Nova</b><small>Your learning coach</small></div></div>'
        '<div class="nvpg"><div><b>Data Foundations</b><span>8 of 10 lessons</span></div><i><u style="width:80%%"></u></i></div><div class="nvt"><svg width="22" height="22" viewBox="0 0 22 22"><circle cx="11" cy="11" r="8.5" fill="none" stroke="#DCE5FB" stroke-width="3"/><path d="M11 2.5a8.5 8.5 0 0 1 8.5 8.5" fill="none" stroke="#1652F0" stroke-width="3" stroke-linecap="round"/><circle cx="11" cy="11" r="3.5" fill="#1652F0"/></svg><span>Looking at your goal and this week’s plan…</span></div>'
        '<p class="nvm">You’re two lessons from finishing Data Foundations. Want to do the next one tonight? It takes about 20 minutes.</p>'
        '<div class="crow"><span class="btn sm">Start lesson<span class="ar">%s</span></span><span class="ghost sm">Not now</span></div></div>'
        '<div class="nvch">%s</div></div>') % (ARROW, ''.join('<figure><div class="nvp"><img src="copilot-%s.webp" alt=""></div><figcaption>%s</figcaption></figure>' % (n.lower(), n) for n in ('Nova', 'Maya', 'Alex', 'Sage')))
slide('', side('Nova · your coach', ['Nova is a personal coach, not a chatbot. It appears inside the page, where guidance helps: a next step on the dashboard, a hint when you’re stuck, a word of encouragement after a milestone.',
                                      'Nova always sits on its own soft gradient, so you know it’s Nova speaking. Before every reply it shows what it is doing, then answers.',
                                      'Learners can choose who coaches them: Nova, Maya, Alex or Sage.']) + nova, 'split')

# 18 currencies & status
cur = ('<div class="cur">'
       '<figure class="panel"><div class="cbig">%s</div><b>Creio</b><p>Powers Nova and every AI action. Always gold: the coin, a warm gold surface and brown text.</p><span class="cpill">%s 1,240 Creio</span></figure>'
       '<figure class="panel"><div class="cbig">%s</div><b>Credits</b><p>The wallet for courses and services. Always the cobalt C coin, never gold.</p><span class="cpill cb">%s 320 Credits</span></figure>'
       '<figure class="panel st"><b>Status</b><div class="strow"><i style="background:#2BB673"></i><span>Complete</span><i style="background:#1652F0"></i><span>In progress</span><i style="background:#D68C14"></i><span>Action needed</span><i style="background:#AEB6CC"></i><span>Not started · in review · declined</span></div>'
       '<p>Status colour always comes with a word or an icon, never colour alone. No rainbow, no emoji.</p></figure></div>') % (creio(150), creio(22), ccoin(150), ccoin(22))
slide('', side('Value & status', ['Two currencies live in Credalio, and they must never be confused. Creio is gold. Credits are cobalt.',
                                   'Four status colours tell people where things stand, the same way on every screen.']) + cur, 'split')

# 19 end
slide('', '<div class="end-c">%s</div><div class="end-b"><span>Brand guidelines</span><span>%s</span></div>' % (logo(84, '#FFFFFF'), VER), 'dark')

FONT = "@font-face{font-family:'GS';src:url(GoogleSans-latin.woff2) format('woff2');font-weight:400 700}"
CSS = FONT + open(os.path.join(HERE, 'deck.css')).read()
open(os.path.join(OUT, 'deck.html'), 'w').write('<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><title>Credalio · Brand guidelines</title><style>%s</style></head><body>%s</body></html>' % (CSS, ''.join(S)))
print(len(S), 'slides')
