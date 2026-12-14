"""Port 5B fixes to 5A, part 1: round icon tiles, mobile two-button rows, dialog detail rows, text area padding, stat strip as one card with hairlines."""
import glob, os, re
D = '/home/user/credalio/design/canvas5a/project/'
ROUND = ['vd-ic', 'vc-gi', 'ra-ri', 'vl-l', 'jn-si', 'vh-ic', 'vl-n', 'vo-mi', 'vd-up', 'vd-mno']
DA = ('@media (max-width: 760px){.ra-da:not(:has(> :nth-child(3))){flex-direction:row !important;flex-wrap:wrap-reverse !important;align-items:stretch}'
      '.ra-da:not(:has(> :nth-child(3))) > *{flex:1 1 auto !important;width:auto !important;min-width:auto !important;white-space:nowrap}'
      '.ra-da:not(:has(> :nth-child(3))) > .ds-btn{flex-grow:1.4 !important}}\n')
DLG = ('.ra-dlg > :is(ul,ol,dl){align-self:stretch;width:auto;max-width:none;margin:22px 0 0 0;text-align:left}.ra-dlg .ra-da{flex-wrap:nowrap;margin-top:24px}'
       '.ra-dlg .ra-da > *{flex:1 1 0;min-width:0;box-sizing:border-box;justify-content:center;white-space:nowrap}.ra-dlg .ra-da > .ds-btn{flex-grow:1.4;justify-content:space-between}\n')
TA = 'textarea:is(.ds-in,.ws-fd),.ra-sa textarea{padding:16px 18px !important;line-height:1.55}\n'
ST = ('.ra-st{background:#FFFFFF;border:1.5px solid #E6EAF3;border-radius:20px;padding:18px 22px;column-gap:0 !important}\n'
      '.ra-st > div{background:none !important;border:0 !important;border-radius:0 !important;padding:0 20px !important;border-left:1.5px solid #F0F2F8 !important}\n'
      '.ra-st > div:first-child{padding-left:0 !important;border-left:0 !important}\n'
      '@media (max-width: 760px){.ra-st{padding:16px;row-gap:0 !important}.ra-st > div:nth-child(2n+1){padding-left:0 !important;border-left:0 !important}.ra-st > div:nth-child(2n){padding:0 0 0 16px !important}'
      '.ra-st > div:nth-child(-n+2){padding-bottom:16px !important}.ra-st > div:nth-child(n+3){padding-top:16px !important;border-top:1.5px solid #F0F2F8 !important}}\n')


def has(s, c):
    return re.search(r'class="[^"]*\b%s\b' % re.escape(c), s)


for p in sorted(glob.glob(D + '*.dc.html')):
    f = os.path.basename(p)
    if re.match(r'[A-Z]+[0-9a-z]*-', f):
        continue
    s = open(p).read()
    add = ''
    used = [c for c in ROUND if has(s, c)]
    if used:
        add += ','.join('.' + c for c in used) + '{border-radius:50% !important}\n'
    if has(s, 'ra-da'):
        add += DA
    if has(s, 'ra-dlg'):
        add += DLG
    if '<textarea' in s:
        add += TA
    if has(s, 'ra-st'):
        add += ST
    if add and add not in s:
        i = s.rfind('</style>')
        s = s[:i] + add + s[i:]
        open(p, 'w').write(s)
        print(f, used)
