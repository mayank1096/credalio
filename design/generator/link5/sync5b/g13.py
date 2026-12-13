"""5B sync: info-icon wrapper inside flex labels uses display:contents; list only the label classes each source uses."""
import glob, re
D = '/home/user/credalio/design/canvas5b/project/'
R = '.tip-nw{white-space:nowrap}'
for f in glob.glob(D + '*.dc.html'):
    s = open(f).read()
    if R not in s or 'tip-nw{display:contents}' in s: continue
    body = s[s.find('</helmet>'):]
    keep = [c for c in ('vd-k', 'pf-wv', 'ws-fl', 'ws-vc') if re.search(r'class="(?:[^"]* )?' + c + r'[ "]', body)]
    s = s.replace(R, R + ':is(%s)>.tip-nw{display:contents}' % ','.join(['.' + c for c in keep] + ['small']), 1)
    open(f, 'w').write(s)
