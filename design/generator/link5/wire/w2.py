"""Second wiring pass: per-state lesson, exam and workspace navigation; 5B gets its own signpost board (SG-Top) for sections that live in 5A or Link 1."""
import re, glob, os, json, shutil
R = '/home/user/credalio/design/'
RULES = []
def r(cv, src, lab, tgt, var=None):
    RULES.append((cv, src, re.compile(lab + r'$'), var, tgt))
# 5A lesson boards with Nova open
L = ['Lesson']
r('5a', L, r'Close|Save & exit', 'D-02-Qualifying')
r('5a', L, r'Overview', 'VO-M1-1-Overview', 'l_ori')
r('5a', L, r'What to remember|Next: What to remember', 'VO-M1-3-Remember', 'l_ori')
r('5a', L, r'Knowledge check', 'VO-M1-4-KCIntro', 'l_ori')
r('5a', L, r'Show transcript', 'VO-M1-2b-Transcript', 'l_ori')
r('5a', L, r'Previous', 'RT-SMV-L1', 'l_rt')
r('5a', L, r'Complete lesson & continue', 'RT-SMV-L3', 'l_rt')
r('5a', L, r'Back', 'VO-M1-4-KCIntro', 'l_kc')
r('5a', L, r'Next question', 'VO-M1-Q2', 'l_kc')
# 5A exam
r('5a', ['Exam'], r'Next question', 'RA-10-Review', 'x_q9')
r('5a', ['Exam'], r'Next question', 'RA-10-Review', 'x_ten')
r('5a', ['Exam'], r'Next question', 'RA-10-Review', 'x_timeup')
# 5B signpost targets
SG = 'SG-Top'
for lab in [r'Appeals & Revalidation', r'Validation Centre', r'Orientation updated to v1\.1.*', r'Credit Wallet', r'See all notifications',
            r'Go to Appeals & Revalidation', r'Add Credits', r'Getting started.*', r'Validation workspace \d+ guides.*', r'Payments & account.*']:
    r('5b', None, lab, SG)
r('5b', ['PracticeCase'], r'Continue to Role Assessment|Rewatch the walkthrough|Close', SG)
r('5b', ['Calendar'], r'Continue to Google', 'CAL-003-Connect', 'c_google')
# 5B workspace and practice item gate (order: 1.2 reading, page 2, 1.3 video, Quiz 1)
VID = ['video', 'low', 'capture', 'finding', 'nova', 'novaa', 'team', 'clar', 'chat', 'last', 'rereview', 'update', 'expired', 'paused']
for src, pre, rd, p2, vd, qz in (('Workspace', 'w', 'WS-02-Reading', 'WS-31-ReadingPage2', 'WS-01-Video', 'WS-03-Assessment'),
                                 ('Practice', 'p', 'PC-03-Reading', 'PC-18-ReadingPage2', 'PC-02-Video', 'PC-04-Assessment')):
    r('5b', [src], r'Previous page', rd, pre + '_page2')
    r('5b', [src], r'Next item', vd, pre + '_page2')
    for v in VID:
        r('5b', [src], r'Previous item', p2, pre + '_' + v)
        r('5b', [src], r'Next item', qz, pre + '_' + v)
    for v in ('quiz', 'marked', 'av'):
        r('5b', [src], r'Previous item', vd, pre + '_' + v)

A = re.compile(r'<a ([^>]*?)href="#"([^>]*)>(.*?)</a>', re.S)
IF = re.compile(r'<sc-if value="\{\{([^}]+)\}\}"')
# 5B signpost board
D5b = R + 'canvas5b/project/'
src = open(R + 'canvas5a/project/Signpost.dc.html').read()
rows = [('Sign-up, readiness and identity', 'Batch 2 · Becoming a validator · Batch 3 · Readiness and identity check'),
        ('Orientation and role training', 'Batch 4 · Orientation · Batch 5 · Role training'),
        ('Workspace walkthrough and Role Assessment', 'Batch 5 · Workspace walkthrough · Batch 6 · Role Assessment (after the practice test here in 5B)'),
        ('Validation Centre and guides', 'Batch 5 · Validation Centre'),
        ('Appeals &amp; Revalidation, course updates', 'Batch 1 · Course updates and learning with Nova'),
        ('Notifications', 'Batch 1 · Validator shell, menus, Nova and shared patterns (bell)')]
li = ''.join('<li><b>%s</b><span class="sg-c a">Link 5A</span><small>%s</small></li>' % x for x in rows)
li += '<li><b>Credit Wallet</b><span class="sg-c b">Link 1</span><small>The shared Credalio wallet: Fund Wallet and Credits</small></li>'
new = re.sub(r'<h1>.*?</h1><p>.*?</p>', '<h1>Can’t find a section? It may be in Link 5A</h1><p>Becoming a validator, training and the Role Assessment are in the first canvas, Link 5A (link shared alongside this one).</p>', src, flags=re.S)
new = re.sub(r'<ul>.*?</ul>', '<ul>' + li + '</ul>', new, flags=re.S)
open(D5b + 'Signpost.dc.html', 'w').write(new)
shutil.copy(R + 'canvas5a/project/SG-Top.dc.html', D5b + 'SG-Top.dc.html')
cj = D5b + 'canvas.json'
c = json.load(open(cj))
if 'SG-Top.dc.html' not in c['boards']:
    c['boards']['SG-Top.dc.html'] = {'x': 0, 'y': -1020, 'w': 1440, 'h': 820, 'title': 'Where to find each section', 'page': 'main', 'is_interactive': True}
    c['order'].insert(0, 'SG-Top.dc.html')
    json.dump(c, open(cj, 'w'), ensure_ascii=False, separators=(',', ':'))

tot = {}
for cv in ('5a', '5b'):
    D = R + 'canvas%s/project/' % cv
    boards = {f[:-8] for f in os.listdir(D) if f.endswith('.dc.html')}
    for p in sorted(glob.glob(D + '*.dc.html')):
        f = os.path.basename(p)[:-8]
        if re.match(r'[A-Z]+[0-9a-z]*-', f) or f == 'Signpost':
            continue
        s = open(p).read()
        def sub(m):
            inner = m.group(3)
            t = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', inner)).strip().replace('&amp;', '&')
            ifs = IF.findall(s, 0, m.start())
            var = ifs[-1] if ifs else None
            for c_, src_, lab, v, tgt in RULES:
                if c_ != cv or (src_ and f not in src_) or (v and v != var) or not lab.match(t):
                    continue
                assert tgt in boards, (cv, tgt)
                tot[cv] = tot.get(cv, 0) + 1
                return '<a %shref="%s.dc.html"%s>%s</a>' % (m.group(1), tgt, m.group(2), inner)
            return m.group(0)
        n = A.sub(sub, s)
        if n != s:
            open(p, 'w').write(n)
print(tot)
