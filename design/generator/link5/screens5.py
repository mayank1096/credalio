"""Write the Link 5 (validator) part of screens.md from both canvases: one line per screen, grouped by canvas section."""
import json, os, re
R = '/home/user/credalio/'
CV = [('5A', 'design/canvas5a/project/', '32JUkwQKfQunJHbtreJVvo'), ('5B', 'design/canvas5b/project/', 'Y53DuJtrUQ4wDtijayCURd')]
out, total = [], 0
for name, d, cid in CV:
    c = json.load(open(R + d + 'canvas.json'))
    notes = sorted((v['y'], re.sub(r'^Batch \d+ · ', '', v['text'])) for v in c['notes'].values() if v.get('y', -1) >= 0 and 'text' in v)
    B = c['boards']
    secs = {}
    for f in c['order']:
        if f.endswith('-Mobile.dc.html') or f not in B or not re.match(r'[A-Z]', f):
            continue
        b = B[f]
        if b.get('y', 0) < 0:
            continue
        sec = [t for y, t in notes if y <= b['y']]
        sec = sec[-1] if sec else 'Other'
        sid = f[:-8]
        title = re.sub(r' · (Desktop|Mobile)$', '', b.get('title', sid))
        mob = (sid + '-Mobile.dc.html') in B
        secs.setdefault(sec, []).append('- [x] D [%s] M  `%s` %s' % ('x' if mob else ' ', sid, title))
    n = sum(len(v) for v in secs.values())
    total += n
    out.append('### Link %s (%s, %d screens)\n' % (name, cid, n))
    for t, rows in sorted(secs.items(), key=lambda kv: min(y for y, tt in notes if tt == kv[0]) if any(tt == kv[0] for _, tt in notes) else 1e9):
        out.append('#### %s (%d)\n\n%s\n' % (t, len(rows), '\n'.join(rows)))
block = '<!-- link5 -->\n## Link 5 · Validator (%d screens, desktop + mobile)\n\n' % total + '\n'.join(out) + '<!-- /link5 -->\n'
p = R + 'screens.md'
s = open(p).read()
s = re.sub(r'<!-- link5 -->.*?<!-- /link5 -->\n', '', s, flags=re.S)
open(p, 'w').write(s.rstrip('\n') + '\n\n' + block)
print(total)
