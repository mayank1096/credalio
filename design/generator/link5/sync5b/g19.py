"""5B big review fixes 6: reviewer findings on the breakdown states, correction dialog, add-certificate flow, tabs and touch targets."""
import re
D = '/home/user/credalio/design/canvas5b/project/'


def rd(f):
    return open(D + f + '.dc.html').read()


def wr(f, s):
    open(D + f + '.dc.html', 'w').write(s)


def css(s, add):
    add = [a for a in add if a not in s]
    if add:
        i = s.find('</style>')
        s = s[:i] + '\n'.join(add) + '\n' + s[i:]
    return s


def block(s, st):
    i = s.find('{{%s}}' % st)
    return i, s.find('</sc-if>', i)


def sub_in(s, st, old, new, n=1):
    i, j = block(s, st)
    b = s[i:j]
    if new in b:
        return s
    assert b.count(old) >= 1, (st, old[:60])
    return s[:i] + b.replace(old, new, n) + s[j:]


TABJS_OLD = """        if (a && t.scrollWidth > t.clientWidth) t.scrollLeft = Math.max(0, a.offsetLeft - t.offsetLeft - (t.clientWidth - a.offsetWidth) / 2);
      });"""
TABJS_NEW = """        if (a && t.scrollWidth > t.clientWidth) t.scrollLeft = Math.max(0, a.offsetLeft - t.offsetLeft - (t.clientWidth - a.offsetWidth) / 2);
        var e = function () { t.classList.toggle('at-end', t.scrollLeft + t.clientWidth >= t.scrollWidth - 1); };
        e(); t.addEventListener('scroll', e, { passive: true });
      });"""
END_CSS = '.pf-tb.at-end,.vt-tb.at-end{-webkit-mask-image:none;mask-image:none}'

# ---- Perf: dialog, breakdown states, legend, mobile table
s = rd('Perf')
s = css(s, [
    '.ws-fl2 textarea.ds-in{height:auto;min-height:96px;padding:10px 14px;line-height:1.5;resize:vertical}',
    '.pf-rs + .pf-rsel + .ws-fl2,.pf-rs + .ws-fl2{margin-top:10px}',
    '.pf-rsel svg{transform:none}',
    '.pf-lg li{grid-template-rows:1fr auto}',
    '.pf-lg li b{align-self:end}',
    '.pf-lg li.am i{box-shadow:0 0 0 2px #FFFFFF,0 0 0 3.5px #D68C14}',
    '.pf-lg li.am b{color:#8A5A00}',
    '.pf-t th .ds-tag{display:inline-flex;margin-top:6px}',
    '@media (max-width: 960px){.pf-t tbody tr{grid-template-columns:auto minmax(0,1fr) auto}.pf-t tbody tr > :first-child{grid-column:1 / 3}.pf-t tbody tr > :last-child{grid-column:3}.pf-t tbody td[data-l="Weight"]{grid-column:1 !important;grid-row:2}.pf-t tbody td[data-l="Score"]{grid-column:2 !important;grid-row:2;margin-left:-6px !important}.pf-t tbody td[data-l="Score"]::before{content:\'· Score \'}}',
    '@media (max-width: 760px){.as-fn > .tip{display:inline-flex;vertical-align:middle}}',
    END_CSS,
])
s = s.replace('<span class="ra-sel pf-rsel"', '<span class="ra-sel nt pf-rsel"')
# PER-002: verified reference has no review banner; add the date line every state has
i, j = block(s, 's_bd')
b = s[i:j]
b = re.sub(r'<div class="ws-ban gy pf-ban ob-in2">.*?</div>', '', b, count=1, flags=re.S)
if 'pf-cn' not in b:
    b = b.replace('<b>90.0 <small>/ 100</small></b></div>', '<b>90.0 <small>/ 100</small></b><small class="pf-cn">Calculated 20 Nov 2026 · +1.4 since October</small></div>', 1)
s = s[:i] + b + s[j:]
# no data: nothing to report yet
i, j = block(s, 's_nodata')
b = s[i:j]
b = b.replace('<div class="vd-strip"><a class="ds-ghost sm" href="PER-002A-e-RequestCorrection.dc.html">Report incorrect record</a></div>', '')
s = s[:i] + b + s[j:]
# partial: mark the dimension the banner names
PC = '<b>Professional Conduct &amp; Collaboration</b><small>Last verified 31 Oct</small>'
s = sub_in(s, 's_partial', PC, PC + '<span class="ds-tag amber">Needs evidence</span>')
s = sub_in(s, 's_partial', '<li><i style="background: #9DB8F7"></i>', '<li class="am"><i style="background: #9DB8F7"></i>')
# dispute: mark the row under review
i, j = block(s, 's_dispute')
b = s[i:j]
if '1 under review' not in b:
    b = re.sub(r'(<b>Review Accuracy &amp; Quality</b><small>[^<]*</small>)', r'\1<span class="ds-tag line">1 under review</span>', b, count=1)
s = s[:i] + b + s[j:]
s = s.replace(TABJS_OLD, TABJS_NEW)
wr('Perf', s)

# ---- other tab files: fade off at end; pill tabs 44px; full-width mobile primary
for f in ('PerfFb', 'PerfRv', 'Settings', 'Profile'):
    s = rd(f)
    s = s.replace(TABJS_OLD, TABJS_NEW)
    add = [END_CSS]
    if f in ('Settings', 'Profile'):
        add.append('@media (max-width: 760px){.vt-tb a{height:44px}}')
    if f in ('PerfRv', 'Profile'):
        add.append('@media (max-width: 760px){.vd-strip:has(> .ds-btn){width:100%}.vd-strip > .ds-btn{flex:1;justify-content:space-between}}')
    s = css(s, add)
    wr(f, s)

# ---- Support: Nova band flush as the answers card footer, 44px button, help suggestions
s = rd('Support')
s = s.replace('<button type="button" class="ds-ghost xs" onClick="{{tAsk}}">Ask Nova</button>', '<button type="button" class="ds-ghost sm" onClick="{{tAsk}}">Ask Nova</button>')
s = s.replace('<span>Summarise Amara’s response to F-012</span>', '<span>How do payouts work?</span>')
s = s.replace('<span>What’s due this week?</span>', '<span>How is my VPS calculated?</span>', 1) if 'Context: Help' in s else s
s = s.replace('<span>Explain the clarification stage</span>', '<span>How do I raise a dispute?</span>', 1) if 'Context: Help' in s else s
s = css(s, ['.vd-card > .sp-nv{margin:18px -26px -24px -26px;padding:16px 26px;border-radius:0 0 19px 19px}', '@media (max-width: 760px){.vd-card > .sp-nv{margin:16px -18px -20px -18px;padding:14px 18px}}'])
wr('Support', s)

# ---- Quals add certificate: no card around options, actions under the list, mobile bar stacks
s = rd('Quals')
i, j = block(s, 's_add')
b = s[i:j]
b = b.replace('<section class="ds-card vd-card ob-in2"><div class="vl-opts qu-ty">', '<div class="vl-opts qu-ty ob-in2">', 1)
CONT = re.search(r'<a class="ds-btn" href="QUAL-004c-Updated.dc.html">.*?</a>', b, re.S)
if CONT and 'qu-acts' not in b:
    cont = CONT.group(0)
    b = b.replace('</span></div></section></div>\n<div class="as-mb">', '</span></div><div class="qu-acts ob-in3"><a class="ds-ghost" href="QUAL-004-Evidence.dc.html">Back</a>' + cont + '</div></div>\n<div class="as-mb qu-mb">', 1)
    b = b.replace(cont + '</aside>', '</aside>')
s = s[:i] + b + s[j:]
s = css(s, [
    '.qu-acts{display:flex;justify-content:flex-end;gap:10px;margin-top:22px}',
    '@media (max-width: 760px){.qu-acts{display:none}.as-mb.qu-mb{flex-direction:column;align-items:stretch;gap:8px}.as-mb.qu-mb .as-mn{text-align:center}.as-mb.qu-mb .ds-btn{flex:none;width:100%}}',
])
wr('Quals', s)
print('ok')
