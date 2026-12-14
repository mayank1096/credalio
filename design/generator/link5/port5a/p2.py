"""Port 5B fixes to 5A, part 2 (dashboard): boxed rows inside cards become flat rows with separators; KPI tiles become one card with hairline columns."""
D = '/home/user/credalio/design/canvas5a/project/'
CSS = ('.vd-tasks,.vd-roles,.vd-orows{gap:0 !important}\n'
       '.vd-task,.vd-roles li,.vd-orows li{border:0 !important;border-radius:0 !important;background:none !important;padding:14px 0 !important}\n'
       ':is(.vd-tasks,.vd-roles,.vd-orows) > li + li{border-top:1.5px solid #F0F2F8 !important}\n'
       ':is(.vd-tasks,.vd-roles,.vd-orows) > li:first-child > *,.vd-roles > li:first-child,.vd-orows > li:first-child{padding-top:4px !important}\n'
       ':is(.vd-tasks,.vd-roles,.vd-orows) > li:last-child > *,.vd-roles > li:last-child,.vd-orows > li:last-child{padding-bottom:0 !important}\n'
       '.vd-tlink:hover .vd-task-b b{color:#1652F0}\n'
       '.vd-kpis{gap:0 !important;padding:20px 0;border-radius:20px;background:#FFFFFF;border:1.5px solid #E6EAF3}\n'
       '.vd-kpi{border:0 !important;border-radius:0 !important;background:none !important;padding:0 22px !important;border-left:1.5px solid #F0F2F8 !important}\n'
       '.vd-kpi:first-child{border-left:0 !important}\n'
       '@media (max-width: 1080px){.vd-kpis{padding:18px 0;row-gap:0 !important}.vd-kpi{padding:0 18px !important}.vd-kpi:nth-child(2n+1){border-left:0 !important}.vd-kpi:nth-child(-n+2){padding-bottom:18px !important}.vd-kpi:nth-child(n+3){padding-top:18px !important;border-top:1.5px solid #F0F2F8 !important}}\n')
p = D + 'Validator.dc.html'
s = open(p).read()
if CSS not in s:
    i = s.rfind('</style>')
    s = s[:i] + CSS + s[i:]
    open(p, 'w').write(s)
print('ok')
