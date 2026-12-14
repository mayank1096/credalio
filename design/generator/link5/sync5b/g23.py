"""5B: review scale labels sit under the number boxes instead of inside a tight bordered tile (labels touched the borders)."""
D = '/home/user/credalio/design/canvas5b/project/'
ADD = ('.ws-sv{padding:0 !important;border:0 !important;background:none !important;gap:6px;font-size:11px}'
       '.ws-sv > b{width:100%;height:40px;box-sizing:border-box;border-radius:12px;border:1.5px solid #E6EAF3;background:#FFFFFF}'
       '.ws-sv:hover > b{border-color:#9DB8F7}'
       '.ws-sv.on > b{background:#1652F0;border-color:#1652F0;color:#FFFFFF}'
       '.ws-sv > span{font-size:11px;line-height:1.25}'
       '.ws-sv.on > span{color:#0B1433}\n')
for f in ('Workspace', 'Practice'):
    p = D + f + '.dc.html'
    s = open(p).read()
    if ADD not in s:
        i = s.find('</style>')
        s = s[:i] + ADD + s[i:]
        open(p, 'w').write(s)
print('ok')

# Workspace header: Ask creator / Ask team become round icon buttons on desktop so the tools sit beside the title
p = D + 'Workspace.dc.html'
s = open(p).read()
s = s.replace('<a class="ws-tb" href="WS-10-Creator.dc.html">', '<a class="ws-tb" href="WS-10-Creator.dc.html" title="Ask creator" aria-label="Ask creator">')
s = s.replace('<a class="ws-tb" href="WS-09-Team.dc.html">', '<a class="ws-tb" href="WS-09-Team.dc.html" title="Ask team" aria-label="Ask team">')
ADD2 = ('@media (min-width: 1081px){.ws-ch2{flex-wrap:nowrap}.ws-ch2 > .ws-tools{flex-shrink:0;flex-wrap:nowrap}'
        '.ws-ch2 .ws-tb:not(.pr){width:40px;padding:0;justify-content:center}.ws-ch2 .ws-tb:not(.pr) > span{display:none}}\n')
if ADD2 not in s:
    i = s.find('</style>')
    s = s[:i] + ADD2 + s[i:]
open(p, 'w').write(s)
print('ok2')
