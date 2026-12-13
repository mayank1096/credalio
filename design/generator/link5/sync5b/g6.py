"""5B sync, batch 3 (performance): KPI tiles become one card with hairline columns; tinted guidance and method tiles become hairline columns; case-score ring -> score + bar."""
import re
D = '/home/user/credalio/design/canvas5b/project/'
def css(s, add):
    if add in s: return s
    return s.replace('</style>\n</helmet>', add + '</style>\n</helmet>', 1)
def strip(sel, pad='18px 22px'):
    return ('%s{background:#FFFFFF;border:1.5px solid #E6EAF3;border-radius:20px;padding:%s;column-gap:0 !important}\n'
            '%s > div{background:none !important;border:0 !important;border-radius:0 !important;padding:0 20px !important;border-left:1.5px solid #F0F2F8 !important}\n'
            '%s > div:first-child{padding-left:0 !important;border-left:0 !important}\n'
            '@media (max-width: 760px){%s{padding:16px;row-gap:16px !important}%s > div:nth-child(2n+1){padding-left:0 !important;border-left:0 !important}%s > div:nth-child(2n){padding:0 0 0 16px !important}}\n') % (sel, pad, sel, sel, sel, sel, sel)
def cols(li):
    return ('%s{background:none !important;border-radius:0 !important;padding:2px 20px !important;border-left:1.5px solid #F0F2F8}\n'
            '%s:first-child{padding-left:0 !important;border-left:0}\n'
            '@media (max-width: 760px){%s{padding:14px 0 0 !important;border-left:0;border-top:1.5px solid #F0F2F8}%s:first-child{padding-top:0 !important;border-top:0}}\n') % (li, li, li, li)
AS = ('.mv-as{display:flex;flex-direction:column;gap:6px;min-width:120px;padding-right:22px;border-right:1.5px solid #F0F2F8}\n'
      '.mv-as small{font-size:12.5px;color:#5B6582}\n'
      '.mv-as b{font-size:28px;font-weight:600;letter-spacing:-0.01em;line-height:1.1}\n'
      '.mv-as b span{font-size:14px;font-weight:500;color:#8A93AD}\n'
      '.mv-as .ws-sb{display:block;height:5px;border-radius:5px;background:#E6EAF3;overflow:hidden}\n'
      '.mv-as .ws-sb i{display:block;height:100%;background:#2BB673;border-radius:5px}\n')
s = open(D + 'Perf.dc.html').read()
s = css(s, strip('.ra-st') + cols('.pf-gd li') + '.pf-gd{column-gap:0 !important}\n' + cols('.pf-fx li') + '.pf-fx ol{column-gap:0 !important}\n')
open(D + 'Perf.dc.html', 'w').write(s)
s = open(D + 'PerfRv.dc.html').read()
s = css(s, strip('.ra-st'))
open(D + 'PerfRv.dc.html', 'w').write(s)
s = open(D + 'PerfFb.dc.html').read()
s, n = re.subn(r'<div class="vd-ring" style="width: 96px; height: 96px"><svg.*?</svg><span class="vd-ring-c"><b>92.25</b><small>case score</small></span></div>',
               '<div class="mv-as"><small>Case score</small><b>92.25<span>/100</span></b><i class="ws-sb"><i style="width: 92%"></i></i></div>', s, flags=re.S)
assert n in (0, 2), n
s = css(s, AS)
open(D + 'PerfFb.dc.html', 'w').write(s)
print('ok')
# narrow side card: stack the score above its note
s = open(D + 'PerfFb.dc.html').read()
s = css(s, '.pf-side .mv-sc{flex-direction:column;align-items:stretch;gap:14px}\n.pf-side .mv-as{padding-right:0;border-right:0}\n')
open(D + 'PerfFb.dc.html', 'w').write(s)
