"""5B workspace redesign, review fixes: gate states and copy, one page/quiz nav row, one quiz card, soft selected score,
flush question path, growing finding field, disabled button arrow, flat re-review rows, fewer repeats, mobile hit areas."""
import re
D = '/home/user/credalio/design/canvas5b/project/'
L = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5"></path><path d="m11 18-6-6 6-6"></path></svg>'
R = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"></path><path d="m13 6 6 6-6 6"></path></svg>'
ARR = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"></path><path d="m13 6 6 6-6 6"></path></svg>'
CLOCK = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"></circle><path d="M12 7v5l3 2"></path></svg>'
CHECK = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"></path></svg>'
TICK = '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"></path></svg>'

CSS = '''.ws-gs > span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
.ws-gate .ds-tag{flex-shrink:0}
.ws-qn{justify-content:space-between !important;margin-top:16px;padding-top:12px;border-top:1.5px solid #F0F2F8}
.ws-qn .ws-nv span{display:inline !important}
.ws-qlc{margin-top:16px}
.ws-qlc .vd-ch{align-items:flex-start}
.ws-qlc .vd-ch > div{display:flex;flex-direction:column;gap:2px}
.ws-qm{font-size:12.5px;color:#5B6582}
.ws-ql i{width:18px !important;height:auto !important;background:none !important;border-radius:0 !important;color:#8A93AD;font-size:13px !important}
.ws-ql li.c i{color:#0E3BB8}
.ws-scale > .ws-sv.on > b{background:#EAF0FF !important;color:#0E3BB8 !important;box-shadow:inset 0 0 0 2px #1652F0}
.ws-qs{display:flex !important}
.ws-qs li{flex:1;justify-content:flex-end !important}
.ws-qs li:first-child{flex:0 0 auto}
.ws-qs li + li::before{left:0;right:28px !important;width:auto !important}
.ws-qs li.s a{background:#EAF0FF !important;border-color:#EAF0FF !important;color:#0E3BB8 !important}
.ws-qs li.c a,.ws-qs li.c.s a{background:#1652F0 !important;border:2px solid #1652F0 !important;color:#FFFFFF !important;box-shadow:0 0 0 4px rgba(22,82,240,.16) !important}
.ws-fd{field-sizing:content;max-height:320px}
.ev-dis .ob-arrow{opacity:.55}
.ws-rrq{margin:0 !important;padding:14px 0 !important;border:0 !important;border-top:1.5px solid #E6EAF3 !important;border-radius:0 !important}
.ws-rrq p{padding:0 !important;background:none !important}
@media (min-width: 761px){.ws-rv{display:flex;flex-direction:column;min-height:0}.ws-rv > .ws-q{flex:1 1 auto;display:flex;flex-direction:column}.ws-rv > .ws-q > .ws-fd{flex:1 1 0;min-height:120px;height:auto}}
@media (max-width: 760px){.ws-nv{min-width:44px;min-height:44px;justify-content:center}.ws-rm .ds-link,.ws-evc .ds-link,.ws-er .ds-link,.ws-lm,.ws-gate .ds-link{position:relative}.ws-rm .ds-link::after,.ws-evc .ds-link::after,.ws-er .ds-link::after,.ws-lm::after,.ws-gate .ds-link::after{content:'';position:absolute;inset:-14px -6px}}
'''


def gs(ok, txt):
    return '<div class="ws-gs%s">%s<span>%s</span></div>' % (' ok' if ok else '', CHECK if ok else CLOCK, txt)


def block_fix(b, fileprefix):
    # gate copy
    def g(m):
        ok, txt = m.group(1) == ' ok', m.group(2)
        w = re.match(r'(\d+)% watched · mark as reviewed at (\d+)%', txt)
        if w:
            if int(w.group(1)) >= int(w.group(2)):
                return gs(True, '%s%% watched · ready to mark as reviewed' % w.group(1))
            return gs(False, '%s%% watched · %s%% needed' % (w.group(1), w.group(2)))
        txt = {'Every question opened · ready to mark as reviewed': 'All questions opened',
               'Every page read · ready to mark as reviewed': 'All pages read'}.get(txt, txt)
        txt = re.sub(r'Page (\d) of (\d) · read both to mark as reviewed', r'Page \1 of \2 · read both pages', txt)
        return gs(ok, txt)
    b = re.sub(r'<div class="ws-gs( ok)?"><svg.*?</svg><span>([^<]*)</span></div>', g, b, flags=re.S)
    # reading: one row (page links move into the gate)
    m = re.search(r'<div class="ws-pgr">(.*?)</div>', b, re.S)
    if m:
        inner = m.group(1)
        nxt = re.search(r'<a class="ds-ghost xs" href="([^"]*)">Next page</a>', inner)
        prv = re.search(r'<a class="ds-ghost xs" href="([^"]*)">Previous page</a>', inner)
        b = b.replace(m.group(0), '')
        if nxt:
            b = re.sub(r'<a class="ws-nv nx" href="#"><span>Next item</span><svg.*?</svg></a>', '<a class="ws-nv nx" href="%s"><span>Next page</span>%s</a>' % (nxt.group(1), R), b, count=1, flags=re.S)
        if prv:
            b = re.sub(r'<a class="ws-nv" href="#"><svg.*?</svg><span>Previous item</span></a>', '<a class="ws-nv" href="%s">%s<span>Previous page</span></a>' % (prv.group(1), L), b, count=1, flags=re.S)
    # marked: the gate says it, no toast
    t = re.search(r'<div class="vx-toast ws-toast">(?:<svg.*?</svg>)?<span>([^<]*marked as reviewed[^<]*)</span><a class="ds-link sm" href="([^"]*)">Undo</a></div>', b, re.S)
    if t:
        b = b.replace(t.group(0), '')
        b = re.sub(r'<div class="ws-gs( ok)?">.*?</div>', gs(True, re.sub(r'^.* marked as reviewed · (\d+ of \d+) reviewed$', r'\1 items reviewed', t.group(1))), b, count=1, flags=re.S)
        b = re.sub(r'<a class="ds-ghost sm ws-mr" href="[^"]*">(?:<svg.*?</svg>)?Mark as reviewed</a>',
                   '<span class="ds-tag green">%sReviewed</span><a class="ds-link sm" href="%s">Undo</a>' % (TICK, t.group(2)), b, count=1, flags=re.S)
    return b


def fix(s):
    out, pos = [], 0
    for m in re.finditer(r'<sc-if value="\{\{\w+\}\}"[^>]*>.*?</sc-if>', s, re.S):
        out.append(s[pos:m.start()])
        out.append(block_fix(m.group(0), ''))
        pos = m.end()
    out.append(s[pos:])
    s = ''.join(out)
    # quiz question nav: text links like the gate, no centre label
    s = re.sub(r'<div class="ws-qn"><a class="ds-ghost xs" href="([^"]*)">Previous question</a><span>[^<]*</span><a class="ds-ghost xs" href="([^"]*)">Next question</a></div>',
               lambda m: '<div class="ws-qn"><a class="ws-nv" href="%s">%s<span>Previous question</span></a><a class="ws-nv nx" href="%s"><span>Next question</span>%s</a></div>' % (m.group(1), L, m.group(2), R), s)
    # quiz: one card, marking as the meta line
    def q(m):
        dd = dict(re.findall(r'<dt>([^<]*)</dt><dd>([^<]*)</dd>', m.group(3)))
        meta = '%s · pass mark %s · %s attempts · measures %s' % (dd.get('Marks', ''), dd.get('Pass mark', ''), dd.get('Attempts', ''), dd.get('Outcomes measured', ''))
        return '<section class="ds-card vd-card ws-qlc"><div class="vd-ch"><div><h3>%s</h3><small class="ws-qm">%s</small></div></div>%s</section>' % (m.group(1), meta, m.group(2))
    s = re.sub(r'<div class="ws-two"><section class="ds-card vd-card"><div class="vd-ch"><h3>(Questions in [^<]*)</h3></div>(<ol class="ws-ql">.*?</ol>)</section>\s*<section class="ds-card vd-card"><div class="vd-ch"><h3>Marking</h3></div>(<dl class="ra-kv ws-kv">.*?</dl>)</section></div>', q, s, flags=re.S)
    # no code eyebrow above the question
    s = re.sub(r'<section class="ws-q"><span class="vd-k">[A-Z]+-\d+</span>', '<section class="ws-q">', s)
    # disabled primary keeps its arrow
    s = re.sub(r'(<span class="ds-btn sm2 ev-dis" aria-disabled="true"><span>[^<]*</span>)(</span>)', r'\1<span class="ob-arrow">%s</span>\2' % ARR, s)
    # last question: the button already says view summary
    s = re.sub(r'(<div class="ws-rm"><span>[^<]*</span>)<a class="ds-link sm" href="[^"]*">View summary</a>(</div><a class="ds-btn sm2" href="[^"]*"><span>Save &amp; view summary)', r'\1\2', s)
    # re-review compare: standard footer
    s = re.sub(r'<div class="ws-ra"><a class="ds-ghost sm" href="([^"]*)">Back</a>', r'<div class="ws-ra"><div class="ws-rm"><span>Draft saved 14:20</span><a class="ds-link sm" href="\1">Back to re-review</a></div>', s)
    i = s.find('</style>')
    if CSS.strip() not in s:
        s = s[:i] + CSS.strip() + '\n' + s[i:]
    return s


for f in ('Workspace', 'Practice'):
    q0 = open(D + f + '.dc.html').read().replace('<span>Quiz 1 marked as reviewed · 4 of 6 reviewed</span></div><span class="ds-tag green">', '<span>4 of 6 items reviewed</span></div><span class="ds-tag green">')
    open(D + f + '.dc.html', 'w').write(q0)
    p = D + f + '.dc.html'
    s = fix(open(p).read())
    if f == 'Practice':
        s = s.replace('<b>Practice course · Business costs basics</b><small>Practice test · not a real course</small>', '<b>Business costs basics</b><small>Practice test · doesn’t count towards your record</small>')
        s = s.replace('<span class="ds-tag blue">Practice</span>', '')
        s = re.sub(r'<span class="ws-tbn sec"><svg.*?</svg><span>Doesn’t count</span></span>', '', s, flags=re.S)
        s = s.replace('<span class="ws-tbn sec"><span>Doesn’t count</span></span>', '')
    open(p, 'w').write(s)
    print(f, 'pgr', s.count('class="ws-pgr"'), 'toast-marked', len(re.findall('ws-toast">(?:<svg.*?</svg>)?<span>[^<]*marked as reviewed', s)), 'qlc', s.count('ws-qlc"'), 'dis-arrow', s.count('ev-dis" aria-disabled="true"><span>Save'), 'practice-pill', s.count('ds-tag blue">Practice<'), 'dc', s.count("Doesn’t count</span>"))

REPL = [('<b>Re-review · course v1.1</b> was submitted with corrections on 26 Nov. Changed for your findings: Lesson 1.3 (06:20–07:10) and Lesson 2.2. Quiz 1 also changed for the Assessment Validator.', '<b>Re-review · v1.1.</b> Corrections submitted 26 Nov. Re-check only what changed.'),
        ('Whether assessments measure the intended <span class="tip-nw">learning', 'Do assessments measure the <span class="tip-nw">learning')]
for f in ('Workspace', 'Practice'):
    p = D + f + '.dc.html'
    s = open(p).read()
    for a, b in REPL:
        s = s.replace(a, b)
    open(p, 'w').write(s)
