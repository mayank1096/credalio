"""5B mobile dialogs and drawers: a two-button action row stays on one line (secondary left, primary right)."""
import glob
D = '/home/user/credalio/design/canvas5b/project/'
CSS = ('@media (max-width: 760px){:is(.ra-da,.ws-da):not(:has(> :nth-child(3))){flex-direction:row !important;flex-wrap:nowrap !important;align-items:stretch}'
       ':is(.ra-da,.ws-da):not(:has(> :nth-child(3))) > *{flex:1 1 0 !important;width:auto !important;min-width:0;white-space:nowrap}'
       ':is(.ra-da,.ws-da):not(:has(> :nth-child(3))) > .ds-btn{flex:1 0 auto !important}}')
n = 0
for p in glob.glob(D + '*.dc.html'):
    s = open(p).read()
    if ('class="ra-da' in s or 'class="ws-da' in s) and CSS not in s:
        i = s.find('</style>')
        a, w = 'class="ra-da' in s, 'class="ws-da' in s
        c = CSS if (a and w) else CSS.replace(':is(.ra-da,.ws-da)', '.ra-da' if a else '.ws-da')
        s = s[:i] + c + '\n' + s[i:]
        open(p, 'w').write(s)
        n += 1
print(n)

# centred dialogs: lists and the action row run full width with room above
CSS2 = ('.ra-dlg > :is(ul,ol,dl){align-self:stretch;width:auto;max-width:none;margin:22px 0 0 0;text-align:left}'
        '.ra-dlg .ra-da{flex-wrap:nowrap;margin-top:24px}'
        '.ra-dlg .ra-da > *{flex:1 1 0;min-width:0;box-sizing:border-box;justify-content:center;white-space:nowrap}'
        '.ra-dlg .ra-da > .ds-btn{flex-grow:1.4;justify-content:space-between}')
for p in glob.glob(D + '*.dc.html'):
    s = open(p).read()
    if 'class="ra-dlg' in s and CSS2 not in s:
        i = s.find('</style>')
        s = s[:i] + CSS2 + '\n' + s[i:]
        open(p, 'w').write(s)
p='/home/user/credalio/design/canvas5b/project/Settings.dc.html';s=open(p).read();a='.st-cs li:last-child{border-bottom:1px solid #F0F2F8}'
if a not in s:
    i=s.find('</style>');s=s[:i]+a+'\n'+s[i:];open(p,'w').write(s)
