"""5B sync, batch 5 (profile, assistant): boxed allowance rows and badge tiles become hairline rows/grid inside their card."""
D = '/home/user/credalio/design/canvas5b/project/'
def css(s, add):
    if add in s: return s
    return s.replace('</style>\n</helmet>', add + '</style>\n</helmet>', 1)
CS = ('.ya-cl{gap:0 !important}\n'
      '.ya-cs,.ya-cs.lo{border:0;border-radius:0;background:none;padding:14px 0;border-top:1.5px solid #F0F2F8}\n'
      '.ya-cs:first-child{border-top:0;padding-top:4px}\n'
      '.ya-cs:last-child{padding-bottom:0}\n'
      '.ya-cs:hover{background:none}\n'
      '.ya-cs:hover b{color:#1652F0}\n')
BG = ('.vp-bg{gap:0 !important}\n'
      '.vp-bg li{background:none;border-radius:0;padding:12px 0;border-top:1.5px solid #F0F2F8}\n'
      '.vp-bg li:nth-child(-n+2){border-top:0;padding-top:2px}\n'
      '.vp-bg li:nth-child(2n+1){padding-right:18px;border-right:1.5px solid #F0F2F8}\n'
      '.vp-bg li:nth-child(2n){padding-left:18px}\n'
      '@media (max-width: 760px){.vp-bg li,.vp-bg li:nth-child(2n),.vp-bg li:nth-child(2n+1){padding:12px 0;border-right:0;border-top:1.5px solid #F0F2F8}.vp-bg li:first-child{border-top:0;padding-top:2px}}\n')
for f, add in (('Assistant.dc.html', CS), ('Profile.dc.html', BG)):
    s = open(D + f).read(); s = css(s, add); open(D + f, 'w').write(s)
print('ok')
