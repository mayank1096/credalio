"""Port 5B fixes to 5A, part 5 (review of the renders): mobile 2x2 knowledge-check facts get a row hairline, compact mobile walkthrough steps, related guides as one-line rows, card-header meta drops under the title on mobile instead of squeezing it."""
import glob, os, re
D = '/home/user/credalio/design/canvas5a/project/'
H = '1.5px solid #F0F2F8'
CSS = {
 'Module': ('@media (max-width: 760px){.vo-kci .vo-kf{flex-wrap:wrap;padding:0 !important}.vo-kci .vo-kf li{flex:0 0 50%;box-sizing:border-box;padding:14px 12px !important;border-left:0 !important}'
            '.vo-kci .vo-kf li:nth-child(2n){border-left:' + H + ' !important}.vo-kci .vo-kf li:nth-child(n+3){border-top:' + H + '}}\n'
            '@media (max-width: 960px){.vo-rc{min-height:0 !important;padding:20px !important;gap:6px !important}}\n'),
 'Centre': '.vc-toc .vd-guides a{flex-direction:row !important;align-items:center !important;padding:12px 4px !important}\n',
}
WT = '@media (max-width: 760px){.wt-st li{flex-direction:row !important;align-items:center !important;padding:10px 14px !important}}\n'
for f in ('Assessment', 'Walkthrough'):
    CSS[f] = WT
CH = '@media (max-width: 760px){.vd-ch{flex-wrap:wrap;row-gap:4px}.vd-ch > h3{flex-shrink:0;max-width:100%}}\n'
for p in sorted(glob.glob(D + '*.dc.html')):
    f = os.path.basename(p)[:-8]
    if re.match(r'[A-Z]+[0-9a-z]*-', f):
        continue
    s = open(p).read()
    add = CSS.get(f, '')
    if re.search(r'class="[^"]*\bvd-ch\b', s):
        add += CH
    if add and add not in s:
        i = s.rfind('</style>')
        open(p, 'w').write(s[:i] + add + s[i:])
print('ok')
