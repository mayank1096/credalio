"""5B sync, batch 1 review fixes: summary ring -> score + bar, hairline stat columns, report tiles, green final bars, no confetti while waiting, inline correction window, practice intro steps, quieter secondary actions."""
import re
D = '/home/user/credalio/design/canvas5b/project/'
def css(s, add):
    return s.replace('</style>\n</helmet>', add + '</style>\n</helmet>', 1)
RING = re.compile(r'<div class="vd-ring" style="width: 112px; height: 112px"><svg.*?</svg><span class="vd-ring-c"><b>(\d+)/(\d+)</b><small>([^<]*)</small></span></div>', re.S)
def ring(m):
    a, b = int(m.group(1)), int(m.group(2))
    return '<div class="oc-sc"><small>%s</small><b>%d<span>/%d</span></b><i class="ws-sb"><i style="width: %d%%"></i></i></div>' % (m.group(3).capitalize(), a, b, round(100 * a / b))
COMMON = ('.ws-sb{display:block;height:5px;border-radius:5px;background:#E6EAF3;overflow:hidden}\n'
          '.ws-sb i{display:block;height:100%;background:#1652F0;border-radius:5px}\n'
          '.ws-sa .oc-sc{width:100%;box-sizing:border-box;min-width:0;padding:0 0 14px 0;border-right:0;border-bottom:1.5px solid #F0F2F8}\n'
          '.ws-sst div{background:none;border-radius:0;padding:0 6px;border-left:1.5px solid #F0F2F8}\n'
          '.ws-sst div:first-child{border-left:0}\n'
          '.oc1 .ra-sci{display:flex;gap:32px;flex:1}\n'
          '.oc1 .ra-sci b{white-space:nowrap}\n'
          '@media (max-width: 760px){.oc1 .ra-sci{display:grid;grid-template-columns:repeat(3,auto);justify-content:space-between;gap:12px}}\n')
NOCF = re.compile(r'<span class="cf" aria-hidden="true">.*?</span>', re.S)
def drop_cf(s):
    i = s.index('{{c_submitted}}'); j = s.index('</sc-if>', i)
    return s[:i] + NOCF.sub('', s[i:j], count=1) + s[j:]
# Case
s = open(D + 'Case.dc.html').read()
s = RING.sub(ring, s)
s = re.sub(r'(<div class="ws-s3">)(.*?)(</div></div></section>|<ul class="ws-nx">)', lambda m: m.group(1) + re.sub(r'<div( class="cmb")?><small>', lambda k: '<div class="hl%s"><small>' % (' cmb' if k.group(1) else ''), m.group(2)) + m.group(3), s, flags=re.S)
s = re.sub(r'<div class="cmb"><small>', '<div class="hl cmb"><small>', s)
s = s.replace('ds-tag green lg"><svg class="ck"', 'ds-tag green lg"><svg class="ck"', 1)
s = re.sub(r'<span class="ds-tag green lg">(<svg(?:(?!</svg>).)*</svg>)Report released</span>', r'<span class="ds-tag line lg">Report released</span>', s, flags=re.S)
s = s.replace('<div class="id-oc"><div class="ws-fcard">', '<div class="id-oc"><div class="ws-fcard ok">')
s = drop_cf(s)
s = css(s, COMMON +
        '.ws-fcard.ok .ws-sb i{background:#2BB673}\n'
        '.ws-fcard.ok .ws-s3 > div.hl.cmb b{color:#0F6B45}\n'
        '.ws-fcard .ws-nx svg{background:#F1F3F8;color:#5B6582}\n'
        '.ra-tu{flex-direction:row;align-items:baseline;gap:8px;padding:14px 0 0 0;border-radius:0;background:none;border-top:1.5px solid #F0F2F8}\n'
        '.ra-tu b{font-size:17px}\n')
open(D + 'Case.dc.html', 'w').write(s)
# Practice
s = open(D + 'PracticeCase.dc.html').read()
s = RING.sub(ring, s)
s = drop_cf(s)
STEPS = ('<div class="pc-g ob-in3"><section class="ds-card vd-card pc-do"><div class="vd-ch"><h3>What you’ll do</h3><span class="vd-k">About 30 minutes</span></div><ol class="pc-tp">'
         '<li>Watch and read the three practice lessons</li><li>Score five questions on the 0–4 scale</li>'
         '<li>Record each finding with evidence</li><li>Submit and compare with the expert’s review</li></ol></section>')
m = re.search(r'<div class="pc-nl"><span class="nv-av" aria-hidden="true"><img src="([^"]+)" alt=""></span><p>.*?</p></div>', s, re.S)
nova = m.group(1)
s = s.replace(m.group(0), '')
s = s.replace('<section class="ds-card pc-sit ob-in2">', '<section class="ds-card pc-sit pc-s1 ob-in2">')
i = s.index('<section class="ds-card pc-sit'); j = s.index('</section>', i) + len('</section>')
s = s[:j] + '\n' + STEPS + ('<section class="ds-card nova-card pc-nv"><span class="nv-av lg" aria-hidden="true"><img src="%s" alt=""></span><div><b>Nova explains the content</b><small>Finding what’s wrong is what the practice checks, so Nova won’t point issues out.</small></div></section></div>' % nova) + s[j:]
NEXT = re.compile(r'<section class="ds-card pc-next ob-in3"><span class="vd-ic cb">.*?</span><div><b>Next: the Role Assessment</b><small>.*?</small></div></section>', re.S)
s = NEXT.sub('<p class="pc-nt ob-in3"><b>Next: the Role Assessment.</b> 60 minutes in nine question formats. The timer can’t be paused once you begin.</p>', s)
s = css(s, COMMON +
        '.pc-s1{grid-template-columns:minmax(0,1fr)}\n'
        '.pc-tp{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:32px;counter-reset:t}\n'
        '.pc-tp li{display:flex;gap:12px;padding:11px 0;border-top:1px solid #F0F2F8;font-size:14.5px;line-height:1.45;color:#3A4566;counter-increment:t}\n'
        '.pc-tp li:nth-child(-n+2){border-top:0;padding-top:2px}\n'
        '.pc-tp li::before{content:counter(t,decimal-leading-zero);flex-shrink:0;width:22px;font-size:12.5px;font-weight:600;color:#1652F0;padding-top:1px}\n'
        '.pc-do{margin:0}\n'
        '.pc-nt{margin:4px 0 16px 0;font-size:14px;line-height:1.5;color:#5B6582}\n'
        '.pc-nt b{color:#0B1433;font-weight:600}\n'
        '@media (max-width: 760px){.pc-tp{grid-template-columns:minmax(0,1fr)}.pc-tp li:nth-child(2){border-top:1px solid #F0F2F8;padding-top:11px}'
        '.ws-acts .ds-ghost{border:0;background:none;box-shadow:none;height:44px;color:#1652F0}}\n')
open(D + 'PracticeCase.dc.html', 'w').write(s)
print('ok')
