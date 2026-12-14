"""Port 5B fixes to 5A, part 3: no boxes inside cards on the dashboard, qualification status and evidence screens; hairline rows; full-width mobile switches; swipeable chip rows."""
D = '/home/user/credalio/design/canvas5a/project/'
H = '1.5px solid #F0F2F8'
FLATLI = '{border:0 !important;border-radius:0 !important;background:none !important;box-shadow:none !important;padding:14px 0 !important}'
CSS = {
 'Validator': (
  # three tiles in a row -> hairline columns (desktop), hairline rows (narrow)
  '.vd-steps3,.vd-can{gap:0 !important}\n'
  ':is(.vd-steps3,.vd-can) > li{border:0 !important;border-radius:0 !important;background:none !important;min-height:0 !important;padding:4px 22px !important}\n'
  ':is(.vd-steps3,.vd-can) > li + li{border-left:' + H + ' !important}\n'
  ':is(.vd-steps3,.vd-can) > li:first-child{padding-left:0 !important}\n'
  ':is(.vd-steps3,.vd-can) > li > .ds-tag{right:22px !important;top:4px !important}\n'
  '@media (max-width: 1080px){:is(.vd-steps3,.vd-can):not([style*=repeat]) > li{padding:16px 0 !important}:is(.vd-steps3,.vd-can) > li + li{border-left:0 !important;border-top:' + H + ' !important}:is(.vd-steps3,.vd-can) > li > .ds-tag{right:0 !important;top:18px !important}}\n'
  '.vd-notes{gap:0 !important}\n.vd-notes > li' + FLATLI + '\n.vd-notes > li + li{border-top:' + H + ' !important}\n.vd-notes > li:last-child{padding-bottom:0 !important}\n'
  '.vd-chk{gap:0 !important}\n.vd-chk > li{padding:12px 0}\n.vd-chk > li + li{border-top:' + H + '}\n.vd-chk > li:first-child{padding-top:2px}\n.vd-chk > li:last-child{padding-bottom:0}\n'
  '.vd-unl,.vd-mnext{background:none !important;border:0 !important;border-radius:0 !important;box-shadow:none !important;padding:18px 0 0 0 !important;border-top:' + H + ' !important}\n'
  '.vd-mark-v{background:none !important;border:0 !important;border-radius:0 !important;padding:4px 0 4px 32px !important;border-left:' + H + ' !important}\n'
  '@media (max-width: 960px){.vd-mark-v{padding:18px 0 0 0 !important;border-left:0 !important;border-top:' + H + ' !important}}\n'
  '.vd-again{background:none !important;border:0 !important;border-radius:0 !important;border-left:' + H + ' !important}\n'
  '@media (max-width: 960px){.vd-again{border-left:0 !important;border-top:' + H + ' !important}}\n'
  '.vd-tip-c{background:none !important;padding:0 0 14px 0 !important;border-radius:0 !important;border-bottom:' + H + '}\n'
  '.vd-thread{background:none !important;border:0 !important;box-shadow:none !important;padding:4px 0 0 0 !important}\n'),
 'Qualifications': (
  '.vq-hr:not(.bare){background:none !important;border:0 !important;border-radius:0 !important;padding:0 0 0 32px !important;border-left:' + H + ' !important;justify-content:flex-start !important}\n'
  '@media (max-width: 960px){.vq-hr:not(.bare){padding:20px 0 0 0 !important;border-left:0 !important;border-top:' + H + ' !important}}\n'
  '.vq-setup{gap:0 !important;column-gap:28px !important}\n.vq-setup > li' + FLATLI + '\n.vq-setup > li + li{border-top:' + H + ' !important}\n'
  '@media (min-width: 961px){.vq-setup:not(.vq-hr .vq-setup) > li:nth-child(2){border-top:0 !important}}\n'
  '.vq-can{gap:0 !important}\n.vq-can > li{padding:12px 0}\n.vq-can > li + li{border-top:' + H + '}\n'
  '.vq-pstrip{background:none !important;border-radius:0 !important;padding:14px 0 0 0 !important;border-top:' + H + '}\n'
  '@media (max-width: 760px){.vq-tabs{width:100% !important}.vq-sub3{flex-wrap:nowrap !important;overflow-x:auto;scrollbar-width:none;margin-right:-18px;padding-right:18px}.vq-sub3 > *{flex-shrink:0}}\n'),
 'Evidence': (
  '.ev-certs{gap:0 !important}\n.ev-cert{border:0 !important;border-radius:0 !important;padding:16px 0 !important}\n.ev-cert + .ev-cert{border-top:' + H + ' !important}\n.ev-cert:first-child{padding-top:4px !important}\n'
  '@media (max-width: 760px){.vq-tabs{width:100% !important}.vq-tabs a{flex:1;justify-content:center}.ev-ach{flex-wrap:nowrap !important;overflow-x:auto;scrollbar-width:none}.ev-ach > *{flex-shrink:0}}\n'),
}
for f, add in CSS.items():
    p = D + f + '.dc.html'
    s = open(p).read()
    if add not in s:
        i = s.rfind('</style>')
        s = s[:i] + add + s[i:]
        open(p, 'w').write(s)
print('ok')
p = D + 'Qualifications.dc.html'
s = open(p).read()
add = '.vq-kv{gap:0 !important}.vq-kv li{padding:12px 0}.vq-kv li + li{border-top:1.5px solid #F0F2F8}.vq-kv li:first-child{padding-top:0}\n'
if add not in s:
    i = s.rfind('</style>')
    open(p, 'w').write(s[:i] + add + s[i:])
