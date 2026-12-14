"""5B workspace + practice redesign: cobalt question path, segmented score scale, evidence and critical-issue rows,
role score in the panel header, one-row footer, quiet lesson gate with the pass mark on the timeline, cobalt rail path."""
import re
D = '/home/user/credalio/design/canvas5b/project/'

CSS = r'''
.ws-tree > li:not(.ws-ch) + li:not(.ws-ch) > .ws-it::before{content:'';position:absolute;left:17px;top:calc(-50% + 8px);height:calc(100% - 18px);width:2px;border-radius:2px;background:#E6EAF3}
.ws-tree > li:has(> .ws-it.d) + li:not(.ws-ch) > .ws-it::before{background:#1652F0}
.ws-tree .ws-it{position:relative}
.ws-qs{position:relative;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:0;margin:18px 0 4px 0}
.ws-qs li{position:relative;display:flex;justify-content:center}
.ws-qs li + li::before{content:'';position:absolute;top:13px;right:50%;width:100%;height:2px;background:#E6EAF3}
.ws-qs li.s + li::before{background:#1652F0}
.ws-qs a{position:relative;z-index:1;width:28px;height:28px;padding:0;border-radius:50%;border:1.5px solid #CBD3E6;background:#FFFFFF;box-sizing:border-box;font-size:12px;font-weight:600;color:#5B6582}
.ws-qs a::after{content:'';position:absolute;inset:-8px}
.ws-qs li.s a{background:#1652F0;border-color:#1652F0;color:#FFFFFF}
.ws-qs li.c a{border:2px solid #1652F0;box-shadow:0 0 0 4px rgba(22,82,240,.14);color:#0E3BB8;background:#FFFFFF}
.ws-qs li.c.s a{background:#1652F0;color:#FFFFFF}
.ws-rsc{flex-shrink:0;display:flex;flex-direction:column;align-items:flex-end;gap:2px}
.ws-rsc small{font-size:12px;color:#8A93AD}
.ws-rsc b{font-size:16px;font-weight:600;color:#0B1433;font-variant-numeric:tabular-nums}
.ws-scale{gap:0 !important;border:1.5px solid #D6DDEE;border-radius:14px;overflow:hidden;background:#FFFFFF}
.ws-scale > .ws-sv{gap:0;border-radius:0 !important;cursor:pointer}
.ws-scale > .ws-sv + .ws-sv{border-left:1.5px solid #E6EAF3 !important}
.ws-scale > .ws-sv > b{width:100%;height:44px;border:0;border-radius:0;background:transparent;font-size:15px}
.ws-scale > .ws-sv:hover > b{background:#F5F8FF}
.ws-scale > .ws-sv.on > b{background:#1652F0;color:#FFFFFF}
.ws-scale > .ws-sv > span{display:none}
.ws-sl{display:flex;justify-content:space-between;gap:12px;margin:8px 2px 0 2px;font-size:12px;color:#8A93AD}
.ws-sl b{font-weight:500;color:#0E3BB8}
.ws-er{display:flex;align-items:center;justify-content:space-between;gap:12px;margin:18px 0 8px 0}
.ws-er .ws-fl{margin:0}
.ws-adl{display:inline-flex;align-items:center;gap:6px;flex-shrink:0}
.ws-adl svg{width:15px;height:15px}
.ws-cr{display:flex;align-items:center;justify-content:space-between;gap:14px;margin-top:16px}
.ws-cr > span:first-child{display:flex;flex-direction:column;gap:2px;font-size:13.5px;font-weight:500;color:#0B1433}
.ws-cr small{font-size:12px;font-weight:400;color:#5B6582}
.cal-tg{width:46px;height:28px;flex-shrink:0;border-radius:999px;background:#D6DDEE;position:relative;cursor:pointer}
.cal-tg i{position:absolute;left:3px;top:3px;width:22px;height:22px;border-radius:50%;background:#FFFFFF;box-shadow:0 1px 3px rgba(11,20,51,.25);transition:left .2s ease}
.cal-tg.on i{left:21px}
.cal-tg.on{background:#D68C14}
.ws-ra{gap:16px}
.ws-ra .ds-btn,.ws-ra .ev-dis{flex:0 0 auto}
.ws-rm{display:flex;flex-direction:column;gap:2px;min-width:0;font-size:12px;color:#8A93AD}
.ws-rm .ds-link{align-self:flex-start}
.ws-gate{padding:0 !important;border:0 !important;background:none !important;border-radius:0 !important;gap:16px}
.ws-gs{flex:1;min-width:0;display:flex;align-items:center;gap:8px;font-size:13px;color:#5B6582}
.ws-gs svg{flex-shrink:0;color:#8A93AD}
.ws-gs.ok{color:#0F6B45}
.ws-gs.ok svg{color:#0F6B45}
.ws-pg u{position:absolute;top:-5px;width:2px;height:15px;margin-left:-1px;border-radius:2px;background:#FFFFFF;opacity:.9}
.ws-pg u::after{content:attr(data-l);position:absolute;bottom:19px;left:50%;transform:translateX(-50%);padding:2px 7px;border-radius:999px;background:rgba(11,20,51,.7);color:#FFFFFF;font-size:11px;font-weight:500;white-space:nowrap;text-decoration:none}
@media (max-width: 760px){.ws-lo{flex-direction:row !important;align-items:baseline !important;gap:8px !important}.ws-gate{flex-wrap:wrap}.ws-gs{order:-1;flex-basis:100%}.ws-gate .ws-mr{flex:1;justify-content:center}.ws-ch2 .ws-tb:not(.pr){width:40px;padding:0;justify-content:center}.ws-ch2 .ws-tb:not(.pr) > span{display:none}.ws-ch2 .ws-tools{width:auto}}
'''

CLOCK = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"></circle><path d="M12 7v5l3 2"></path></svg>'
CHECK = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"></path></svg>'
PLUS = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 5v14M5 12h14"></path></svg>'


def gate_text(t):
    m = re.match(r'Watch at least (\d+)% to mark as reviewed · (\d+)% watched', t)
    if m:
        return '%s%% watched · mark as reviewed at %s%%' % (m.group(2), m.group(1)), False
    m = re.match(r'Read both pages to mark as reviewed · page (\d) of (\d)', t)
    if m:
        return 'Page %s of %s · read both to mark as reviewed' % (m.group(1), m.group(2)), False
    if t.startswith('Every question opened'):
        return 'Every question opened · ready to mark as reviewed', True
    if t.startswith('You’ve read every page'):
        return 'Every page read · ready to mark as reviewed', True
    raise SystemExit('gate text? ' + t)


def fix(s):
    # lesson gate: no card, no duplicate bar; status text with icon
    def g(m):
        txt, ok = gate_text(m.group(1))
        return '<div class="ws-gs%s">%s<span>%s</span></div>' % (' ok' if ok else '', CHECK if ok else CLOCK, txt)
    s = re.sub(r'<div class="ws-gm"><div class="ws-gb"><i style="width: \d+%"></i><b style="left: \d+%"></b></div><small>([^<]*)</small></div>', g, s)
    # pass mark on the video timeline (video lessons only: the gate text names the % to reach)
    s = re.sub(r'(<div class="vl-prog ws-pg"><i style="width: \d+%"></i><b style="left: \d+%"></b>)(</div>)',
               r'\1<u style="left: 90%" data-l="90% to mark reviewed"></u>\2', s)
    # question path: numbers, no Q prefix
    s = re.sub(r'(<a href="#" aria-label="Question (\d)">)Q\d(</a>)', r'\1\2\3', s)
    s = re.sub(r'<span class="vd-k">Question&nbsp;\d of&nbsp;\d · ([A-Z]+-\d+)</span>', r'<span class="vd-k">\1</span>', s)
    # score legend under each scale
    def sc(m):
        blk = m.group(0)
        titles = re.findall(r'title="([^"]*)"', blk)
        nums = re.findall(r'<b>(\d)</b>', blk)
        on = re.search(r'class="ws-sv on"[^>]*title="([^"]*)"><b>(\d)</b>', blk)
        left = '<b>%s · %s</b>' % (on.group(2), on.group(1)) if on else '%s · %s' % (nums[0], titles[0])
        right = '%s · %s' % (nums[-1], titles[-1]) if on else '%s · %s' % (nums[-1], titles[-1])
        if on:
            left = 'Your score: ' + left
            return blk + '<p class="ws-sl"><span>%s</span></p>' % left
        return blk + '<p class="ws-sl"><span>%s</span><span>%s</span></p>' % (left, right)
    if 'class="ws-sl"' not in s:
        s = re.sub(r'<div class="ws-scale" role="radiogroup" aria-label="Score">(?:(?!</div>).)*</div>', sc, s, flags=re.S)
    # evidence row
    s = re.sub(r'<span class="ws-fl">Evidence (<small>Optional</small>|<em>Required</em>)</span><a class="ws-add( req)?" href="([^"]*)"><svg.*?</svg><span>Capture &amp; attach evidence</span></a>',
               lambda m: '<div class="ws-er"><span class="ws-fl">Evidence %s</span><a class="ds-link sm ws-adl" href="%s">%sCapture evidence</a></div>' % (m.group(1), m.group(3), PLUS), s, flags=re.S)
    s = re.sub(r'<span class="ws-fl">Evidence (<em>Required</em>|<small>Optional</small>)</span>(<div class="ws-evc">)',
               r'<span class="ws-fl ws-flr">Evidence \1</span>\2', s)
    # critical issue: text left, switch right
    s = re.sub(r'<span class="ds-opt ws-crit( on)?" role="checkbox" aria-checked="(true|false)" tabindex="0"><span class="vo-cbx">(?:<svg.*?</svg>)?</span><span>Critical issue <small>([^<]*)</small></span></span>',
               lambda m: '<div class="ws-cr"><span>Critical issue<small>%s</small></span><span class="cal-tg%s" role="switch" aria-checked="%s" tabindex="0" aria-label="Critical issue"><i></i></span></div>' % (m.group(3), m.group(1) or '', m.group(2)), s, flags=re.S)
    # footer: role score up to the header, one row (meta left, action right); the path replaces Previous question
    def rv(m):
        blk = m.group(0)
        rs = re.search(r'<p class="ws-rs"><span>Role score <b>([^<]*)</b></span><span>(Draft saved [^<]*)</span>(<a class="ds-link sm" href="[^"]*">View summary</a>)</p>', blk)
        if not rs:
            return blk
        blk = blk.replace(rs.group(0), '')
        blk = re.sub(r'<span class="ws-cnt">\d/\d scored</span>', '<div class="ws-rsc"><small>Role score</small><b>%s</b></div>' % rs.group(1), blk)
        blk = re.sub(r'<div class="ws-ra">(?:<span></span>|<a class="ds-link sm ws-pq" href="#">Previous question</a>)',
                     '<div class="ws-ra"><div class="ws-rm"><span>%s</span>%s</div>' % (rs.group(2), rs.group(3)), blk)
        return blk
    s = re.sub(r'<div class="ws-rh">.*?<div class="ws-rf">.*?</p></div>', rv, s, flags=re.S)
    i = s.find('</style>')
    if CSS.strip() not in s:
        s = s[:i] + CSS.strip() + '\n' + s[i:]
    return s


for f in ('Workspace', 'Practice'):
    p = D + f + '.dc.html'
    s = open(p).read()
    n0 = s.count('class="ws-gm"'), s.count('ws-crit'), s.count('ws-rs'), s.count('class="ws-add')
    s = fix(s)
    open(p, 'w').write(s)
    print(f, 'before', n0, 'left', s.count('class="ws-gm"'), s.count('ws-crit'), s.count('class="ws-rs"'), s.count('class="ws-add'), 'ws-rsc', s.count('class="ws-rsc"'), 'sl', s.count('ws-sl"'))

# follow-up: question numbers on scored steps, short legend once scored, label reset, transcript highlight without a side border
CSS2 = ('.ws-rh .ws-rsc small{display:block;background:none !important;padding:0 !important;height:auto !important;border-radius:0 !important;font-size:12px;color:#8A93AD}'
        '.vo-trl p.n{border-left:0 !important;padding:8px 12px !important;margin-left:-12px;margin-right:-12px;border-radius:12px;background:#F5F8FF}'
        '.ws-need{display:block !important}.ws-need > svg{vertical-align:-2px;margin-right:6px}\n')
for f in ('Workspace', 'Practice'):
    p = D + f + '.dc.html'
    s = open(p).read()
    s = re.sub(r'(<li class="(?:c )?s"><a href="#" aria-label="Question (\d)">)\d(</a>)', r'\1\2\3', s)
    s = re.sub(r'(<p class="ws-sl"><span>Your score: <b>[^<]*</b></span>)<span>[^<]*</span>', r'\1', s)
    if CSS2 not in s:
        i = s.find('</style>')
        s = s[:i] + CSS2 + s[i:]
    open(p, 'w').write(s)
print('ok3')

CSS3 = ('@media (max-width: 760px){.ws-ra{flex-direction:column;align-items:stretch;gap:8px}.ws-ra .ds-btn,.ws-ra .ev-dis{order:-1;width:100%;justify-content:space-between}'
        '.ws-rm{flex-direction:row;justify-content:space-between;align-items:center}.ws-pg u::after{display:none}.ws-rf{position:static !important;margin-top:20px !important}}\n')
for f in ('Workspace', 'Practice'):
    p = D + f + '.dc.html'
    s = open(p).read()
    if CSS3 not in s:
        i = s.find('</style>')
        s = s[:i] + CSS3 + s[i:]
    open(p, 'w').write(s)
print('ok4')
