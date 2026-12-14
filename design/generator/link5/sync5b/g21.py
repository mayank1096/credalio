"""5B: square icon tiles become round icons; Help categories sit in one card with hairline columns."""
import glob, os, re
D = '/home/user/credalio/design/canvas5b/project/'
CLS = ['vd-ic', 'vc-gi', 'ws-vi', 'ra-ri', 'cal-lo', 'vl-l']
HLP = ('.vc-gl{gap:0;border:1.5px solid #E6EAF3;border-radius:20px;background:#FFFFFF;overflow:hidden}'
       '.vc-gl > .vc-gd{border:0;border-radius:0}'
       '.vc-gl > .vc-gd + .vc-gd{border-left:1.5px solid #E6EAF3}'
       '.vc-gl > .vc-gd:hover{transform:none;box-shadow:none;background:#F5F8FF}\n'
       '@media (max-width: 1180px){.vc-gl > .vc-gd:nth-child(3){grid-column:1 / -1;border-left:0;border-top:1.5px solid #E6EAF3}}\n'
       '@media (max-width: 960px){.vc-gl > .vc-gd + .vc-gd{border-left:0;border-top:1.5px solid #E6EAF3}}\n')
n = 0
for p in sorted(glob.glob(D + '*.dc.html')):
    f = os.path.basename(p)
    if re.match(r'[A-Z]+-', f):
        continue
    s = open(p).read()
    used = [c for c in CLS if re.search(r'class="[^"]*\b%s\b' % c, s)]
    if not used:
        continue
    add = ','.join('.' + c for c in used) + '{border-radius:50% !important}\n'
    if f == 'Support.dc.html':
        add += HLP
    if add not in s:
        i = s.find('</style>')
        s = s[:i] + add + s[i:]
        open(p, 'w').write(s)
        n += 1
print('files', n)
