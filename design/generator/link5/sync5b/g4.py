"""5B sync, batch 2 (assignments, My Validations, discussions, calendar): stat tiles become one card with hairline columns; no boxes inside the invite card; audit ring -> score + bar; mobile conflict note above the button."""
import re
D = '/home/user/credalio/design/canvas5b/project/'
def css(s, add):
    return s.replace('</style>\n</helmet>', add + '</style>\n</helmet>', 1)
def strip(sel, pad='18px 22px'):
    return ('%s{background:#FFFFFF;border:1.5px solid #E6EAF3;border-radius:20px;padding:%s;column-gap:0 !important}\n'
            '%s > div{background:none !important;border:0 !important;border-radius:0 !important;padding:0 20px !important;border-left:1.5px solid #F0F2F8 !important}\n'
            '%s > div:first-child{padding-left:0 !important;border-left:0 !important}\n'
            '@media (max-width: 760px){%s{padding:16px;row-gap:16px !important}%s > div:nth-child(2n+1){padding-left:0 !important;border-left:0 !important}%s > div:nth-child(2n){padding:0 0 0 16px !important}}\n') % (sel, pad, sel, sel, sel, sel, sel)
# Assignment: preview facts strip + mobile conflict note
s = open(D + 'Assignment.dc.html').read()
s = css(s, strip('.as-st') + '@media (max-width: 760px){.as-mb{flex-wrap:wrap}.as-mb .as-mn.am{flex-basis:100%}}\n')
open(D + 'Assignment.dc.html', 'w').write(s)
# My Validations: KPI strip + audit score
s = open(D + 'MyValidations.dc.html').read()
s = css(s, strip('.ra-st') +
        '.mv-as{display:flex;flex-direction:column;gap:6px;min-width:150px;padding-right:28px;border-right:1.5px solid #F0F2F8}\n'
        '.mv-as small{font-size:12.5px;color:#5B6582}\n'
        '.mv-as b{font-size:30px;font-weight:600;letter-spacing:-0.01em;line-height:1.1}\n'
        '.mv-as b span{font-size:15px;font-weight:500;color:#8A93AD}\n'
        '.mv-as .ws-sb{display:block;height:5px;border-radius:5px;background:#E6EAF3;overflow:hidden}\n'
        '.mv-as .ws-sb i{display:block;height:100%;background:#2BB673;border-radius:5px}\n')
s, n = re.subn(r'<div class="vd-ring" style="width: 104px; height: 104px"><svg.*?</svg><span class="vd-ring-c"><b>92.25</b><small>audit score</small></span></div>',
               '<div class="mv-as"><small>Audit score</small><b>92.25<span>/100</span></b><i class="ws-sb"><i style="width: 92%"></i></i></div>', s, flags=re.S)
assert n == 1
s = s.replace('<div><b>Counts toward your rank</b><small>Case audit score</small></div>', '<div><b>Counts toward your rank</b><small>Checked by a quality reviewer</small></div>')
open(D + 'MyValidations.dc.html', 'w').write(s)
# Invite dashboard: facts without boxes inside the invite card
s = open(D + 'InviteDash.dc.html').read()
s = css(s, '.as-f{column-gap:0 !important;padding:16px 0;border-top:1.5px solid rgba(214,221,238,.7);border-bottom:1.5px solid rgba(214,221,238,.7)}\n'
        '.as-f > div{background:none !important;border:0 !important;border-radius:0 !important;padding:0 20px !important;border-left:1.5px solid rgba(214,221,238,.7) !important}\n'
        '.as-f > div:first-child{padding-left:0 !important;border-left:0 !important}\n'
        '@media (max-width: 760px){.as-f{row-gap:14px !important}.as-f > div:nth-child(2n+1){padding-left:0 !important;border-left:0 !important}.as-f > div:nth-child(2n){padding:0 0 0 14px !important}}\n')
open(D + 'InviteDash.dc.html', 'w').write(s)
print('ok')
