"""Card headers: an info icon that sat alone at the far right of a card header moves next to the title, as on every other card."""
import re
D = '/home/user/credalio/design/canvas5b/project/'
n = 0
for f in ('Assistant', 'Career', 'Quals', 'Settings', 'Support'):
    p = D + f + '.dc.html'
    s = open(p).read()
    out, i = [], 0
    for m in re.finditer(r'</h3><span class="tip"', s):
        a = m.start()
        if a < i or s.rfind('<div class="vd-ch">', 0, a) < s.rfind('</div>', 0, a):
            continue
        j, depth = a + 5, 0
        for t in re.finditer(r'<span\b|</span>', s[j:]):
            depth += 1 if t.group() == '<span' else -1
            if depth == 0:
                e = j + t.end()
                break
        out.append(s[i:a] + s[a + 5:e] + '</h3>')
        i = e
        n += 1
    open(p, 'w').write(''.join(out) + s[i:])
print(n)
