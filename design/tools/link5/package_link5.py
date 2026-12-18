# package_link5.py: builds the Link 5 (validator: 5A becoming a validator, 5B validator work) developer package zip.
# usage (run in design/): python3 tools/link5/package_link5.py <support.js> <vendor-dir> <fonts-dir> <blobmap.json>
# blobmap.json maps each canvas image id to a file path. Screens go to screens/5a and screens/5b.
import os, re, sys, json, shutil, zipfile, csv, html
SUP, VEN, FNT, MAP = sys.argv[1:5]
H = 'handoff/link5'; NAME = 'credalio-link5'
OUT = 'handoff/build/%s-developer-package' % NAME; ZIP = '%s/%s-developer-package.zip' % (H, NAME)
TITLE = 'Credalio · Link 5 · Validator'
PARTS = [('5a', 'canvas5a/project', 'Link 5A · Becoming a validator'), ('5b', 'canvas5b/project', 'Link 5B · Validator work')]
SEC = {'vb1': 'Validator shell and dashboard', 'vb2': 'Sign-up and My Qualifications', 'vb3': 'Readiness, identity, evidence and agreements',
       'vb4': 'Orientation', 'vb5': 'Role training, walkthrough and Validation Centre', 'vb6': 'Role Assessment',
       'vb7': 'Validation workspace and report', 'vb8': 'Assignments and practice test', 'vb9': 'My Validations, discussions, calendar and meetings',
       'vb10': 'Performance and feedback', 'vb11': 'Career progression and qualifications', 'vb12': 'Profile, settings, assistant and help'}
shutil.rmtree('handoff/build', ignore_errors=True)
for d in ('assets', 'fonts'): os.makedirs(os.path.join(OUT, d), exist_ok=True)
os.makedirs(H + '/assets', exist_ok=True)
amap = json.load(open(MAP)); blobs = {}
for f in os.listdir(FNT): shutil.copy(os.path.join(FNT, f), os.path.join(OUT, 'fonts', f))
FONTLINK = re.compile(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/css2\?family=Google\+Sans[^"]*">')
clean = lambda t: re.sub(r'^Batch \d+ · ', '', t)
rows = []; srcs = []
for pk, D, plabel in PARTS:
    SD = os.path.join(OUT, 'screens', pk); os.makedirs(SD + '/vendor', exist_ok=True)
    shutil.copy(SUP, SD + '/support.js')
    for v in os.listdir(VEN): shutil.copy(os.path.join(VEN, v), os.path.join(SD, 'vendor', v))
    c = json.load(open(D + '/canvas.json', encoding='utf-8')); B = c['boards']; N = c['notes']
    SKIP = {'SG-Top.dc.html', 'SG-End.dc.html', 'Signpost.dc.html'}  # canvas-only section maps
    files = sorted(f for f in os.listdir(D) if f.endswith('.dc.html') and f not in SKIP)
    for f in files:
        s = open(os.path.join(D, f), encoding='utf-8').read()
        for i in re.findall(r'/_blob/([0-9a-f]{32})', s): blobs[i] = os.path.basename(amap[i])
        s = re.sub(r'/_blob/([0-9a-f]{32})', lambda m: '../../assets/' + os.path.basename(amap[m.group(1)]), s)
        s = re.sub(r'href="(SG-Top|SG-End)\.dc\.html"', 'href="#"', s)
        s = FONTLINK.sub('<link rel="stylesheet" href="../../fonts/google-sans.css">', s)
        s = s.replace('<script src="./support.js"></script>', '<script src="./vendor/react.js"></script><script src="./vendor/react-dom.js"></script><script src="./support.js"></script>')
        open(os.path.join(SD, f), 'w', encoding='utf-8').write(s)
    rown = sorted(((k, v) for k, v in N.items() if v.get('kind') == 'title1'), key=lambda kv: kv[1]['y'])
    def rowof(b):
        best = rown[0]
        for k, v in rown:
            if v['y'] <= b['y']: best = (k, v)
        return best
    order = sorted((b for b in B if not b.endswith('-Mobile.dc.html') and b not in SKIP), key=lambda b: (rowof(B[b])[1]['y'], B[b]['y'], B[b]['x']))
    used = set()
    for b in order:
        s = open(os.path.join(D, b), encoding='utf-8').read()
        m = re.search(r'<dc-import name="([^"]+)"([^>]*)>', s)
        mob = b.replace('.dc.html', '-Mobile.dc.html')
        srcf = (m.group(1) + '.dc.html') if m else b; used.add(srcf)
        props = ' '.join(p for p in re.findall(r'(\w[\w-]*="[^"]*")', m.group(2)) if not p.startswith('hint-size')) if m else ''
        links = sorted(set(re.findall(r'href="([A-Za-z][^"#{:]*\.dc\.html)"', open(os.path.join(D, srcf), encoding='utf-8').read())))
        rk, r = rowof(B[b]); key = re.match(r'row-([a-z]+\d*)', rk).group(1)
        rows.append(dict(part=pk, plabel=plabel, title=re.sub(r' · Desktop$', '', B[b].get('title', b)), desk=b, mob=mob if mob in B else '', src=srcf, var=props,
                         kind='screen', sec=SEC[key], grp=clean(r['text']), links=' '.join(l for l in links if l != srcf and l not in SKIP)))
    srcs += [(pk, f) for f in sorted(used) if f not in B]
for i, n in set(blobs.items()):
    shutil.copy(amap[i], os.path.join(OUT, 'assets', n)); shutil.copy(amap[i], os.path.join(H, 'assets', n))
json.dump(rows, open('handoff/build/rows.json', 'w'), indent=1)
with open(os.path.join(OUT, 'screens.csv'), 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(['part', 'section', 'group', 'title', 'desktop board', 'mobile board', 'source file', 'props', 'links to'])
    for r in rows: w.writerow([r['plabel'], r['sec'], r['grp'], r['title'], 'screens/%s/%s' % (r['part'], r['desk']), ('screens/%s/%s' % (r['part'], r['mob'])) if r['mob'] else '', r['src'], r['var'], r['links']])
tr = []; lp = last = lastg = None
for r in rows:
    if r['part'] != lp: tr.append('<tr><th colspan="3" class="p">%s</th></tr>' % html.escape(r['plabel'])); lp = r['part']; last = lastg = None
    if r['sec'] != last: tr.append('<tr><th colspan="3" class="s">%s</th></tr>' % html.escape(r['sec'])); last = r['sec']; lastg = None
    if r['grp'] != lastg and r['grp'] != r['sec']: tr.append('<tr><th colspan="3" class="g">%s</th></tr>' % html.escape(r['grp'])); lastg = r['grp']
    tr.append('<tr><td>%s</td><td><a href="screens/%s/%s">Desktop</a></td><td>%s</td></tr>' % (html.escape(r['title']), r['part'], r['desk'], ('<a href="screens/%s/%s">Mobile</a>' % (r['part'], r['mob'])) if r['mob'] else ''))
tr.append('<tr><th colspan="3" class="p">Shared sources (imported by the boards above with props)</th></tr>')
for pk, f in srcs: tr.append('<tr><td>%s</td><td colspan="2"><a href="screens/%s/%s">Link %s</a></td></tr>' % (html.escape(f.replace('.dc.html', '')), pk, f, pk.upper()))
n = len(rows)
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write('''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title>
<link rel="stylesheet" href="fonts/google-sans.css"><style>body{margin:0;padding:32px 24px;font-family:'Google Sans',system-ui,sans-serif;color:#0B1433;background:#F7F9FD}main{max-width:980px;margin:0 auto}
h1{font-weight:600;letter-spacing:-.02em}p{color:#4A5578;line-height:1.6}table{width:100%%;border-collapse:collapse;background:#fff;border:1.5px solid #E6EAF3;border-radius:16px;overflow:hidden}
th{text-align:left;background:#fff}th.p{padding:28px 16px 4px;font-size:21px;color:#1652F0;font-weight:600}th.s{padding:20px 16px 6px;font-size:17px;color:#0B1433;font-weight:600}th.g{padding:12px 16px 4px;font-size:12.5px;color:#8A93AD;font-weight:600}
td{padding:9px 16px;border-top:1px solid #EEF1F7;font-size:14.5px}a{color:#1652F0;text-decoration:none;font-weight:500}</style></head>
<body><main><h1>%s</h1><p>%d screens, each with a desktop (1440) and mobile (390) board, in flow order, plus %d shared sources. Serve this folder over http to open them (see README).</p><table>%s</table></main></body></html>''' % (TITLE, TITLE, n, len(srcs), ''.join(tr)))
shutil.copy(H + '/README.md', os.path.join(OUT, 'README.md'))
shutil.copytree(H + '/tokens', os.path.join(OUT, 'tokens'))
with zipfile.ZipFile(ZIP, 'w', zipfile.ZIP_DEFLATED) as z:
    for root, _, fs in os.walk(OUT):
        for f in sorted(fs):
            p = os.path.join(root, f); z.write(p, os.path.relpath(p, 'handoff/build'))
print(n, 'screens', len(srcs), 'sources', len(set(blobs.values())), 'images', os.path.getsize(ZIP) // 1024, 'KB')
