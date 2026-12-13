"""5B big review fixes 1: the Breakdown state boards (no data, provisional, partial, under review, recalculating) use the Breakdown hero (score + stacked contribution bar + legend) instead of the Overview ring."""
import re
D = '/home/user/credalio/design/canvas5b/project/'
s = open(D + 'Perf.dc.html').read()
NAMES = ['Review Accuracy &amp; Quality', 'Evidence &amp; Feedback Quality', 'Timeliness &amp; Reliability', 'Professional Conduct &amp; Collaboration', 'Standards Compliance']
COL = ['#0E3BB8', '#1652F0', '#5C86FF', '#9DB8F7', '#C8D6FA']
bi = s.find('<sc-if value="{{s_bd}}'); bd = s[bi:s.find('</sc-if>', bi)]
label = re.search(r'<div class="pf-cbh"><div>(<span class="vd-k">.*?</span></span></span></span>)<b>', bd, flags=re.S).group(1)
def hero(score, tag, note, contrib, vals):
    bar = ''.join('<i style="width: %.2f%%; background: %s" title="%s · +%s"></i>' % (float(c), COL[k], NAMES[k], c) for k, c in enumerate(contrib) if c) if contrib else ''
    rest = 100 - sum(float(c) for c in contrib) if contrib else 100
    bar += '<i class="rest" style="width: %.2f%%"></i>' % rest
    lg = ''.join('<li%s><i style="background: %s"></i><span>%s</span><b>%s</b></li>' % (' class="na"' if not v.startswith('+') else '', COL[k], NAMES[k], v) for k, v in enumerate(vals))
    return ('<section class="ds-card vd-focus pf-cb ob-in2"><div class="pf-cbh"><div>%s<b>%s <small>/ 100</small></b><small class="pf-cn">%s</small></div>%s</div>\n'
            '<div class="pf-bar" role="img" aria-label="VPS built from five weighted dimensions">%s</div><ul class="pf-lg">%s</ul></section>') % (label, score, note, tag, bar, lg)
n = 0
for v in ('s_nodata', 's_prov', 's_partial', 's_dispute', 's_recalc'):
    i = s.find('<sc-if value="{{%s}}' % v); j = s.find('</sc-if>', i); b = s[i:j]
    m = re.search(r'<section class="ds-card vd-focus pf-hero.*?</section>', b, flags=re.S)
    if not m: continue
    h = m.group(0)
    score = re.search(r'<span class="vd-ring-c"><b>([^<]*)</b>', h).group(1)
    tag = re.search(r'<span class="ds-tag[^"]*">.*?</span>', h, flags=re.S).group(0)
    note = re.findall(r'<small>([^<]*)</small>', h)[1]
    dv = re.findall(r'<span class="pf-dv">([^<]*)', h)
    contrib = re.findall(r'<td><b>\+([\d.]+) pts</b>', b)
    if contrib:
        vals = ['+' + c for c in contrib]
        for k, d in enumerate(dv):
            if not re.match(r'^[\d.]+$', d): vals[k] = d
    else:
        vals = dv
    b = b.replace(h, hero(score, tag, note, contrib, vals)); n += 1
    s = s[:i] + b + s[j:]
s = s.replace('</style>\n</helmet>', '.pf-cbh small.pf-cn{display:block;margin-top:4px;font-size:12.5px;color:#5B6582}\n.pf-lg li.na b{font-weight:500;color:#8A93AD}\n</style>\n</helmet>', 1) if 'pf-cn{' not in s else s
open(D + 'Perf.dc.html', 'w').write(s)
print('heroes', n)
