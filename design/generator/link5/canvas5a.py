"""Lays out canvas.json for the Link 5A canvas from each batch's board list and measured heights."""
import os, json
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, '..', '..', 'canvas5a', 'project'))
GROUPS = [('vb1', 'S0-', 'Batch 1 · Validator shell: layout, notifications, account, Nova'),
          ('vb1', 'D-', 'Batch 1 · Validator dashboard: from just joined to back after time away')]
c = {'v': 3, 'title': 'Credalio · Link 5A · Becoming a validator', 'attachments': {}, 'boards': {}, 'createdOnFiles': {'at': '2026-11-28T09:00:00Z', 'v': 1},
     'designSystems': [], 'launch': {'view': 'canvas'}, 'noteOrder': [], 'notes': {}, 'order': [], 'pages': [{'id': 'main', 'name': 'Becoming a validator'}]}
y = 0
for n, (batch, pre, text) in enumerate(GROUPS):
    boards = [b for b in json.load(open(os.path.join(HERE, batch + '_boards.json'))) if b[0].startswith(pre)]
    H = json.load(open(os.path.join(HERE, batch + '_h.json')))
    nid = 'row-%s-%d' % (batch, n)
    c['notes'][nid] = {'x': 0, 'y': y, 'text': text, 'kind': 'title1', 'maxW': 1910, 'page': 'main'}
    c['noteOrder'].append(nid)
    y += 140
    for code, title, _ in boards:
        hd, hm = H[code + '.dc.html'], H[code + '-Mobile.dc.html']
        c['boards'][code + '.dc.html'] = {'x': 0, 'y': y, 'w': 1440, 'h': hd, 'title': title + ' · Desktop', 'page': 'main', 'expand': 'fill', 'is_interactive': True}
        c['boards'][code + '-Mobile.dc.html'] = {'x': 1520, 'y': y, 'w': 390, 'h': hm, 'title': title + ' · Mobile', 'page': 'main', 'is_interactive': True}
        c['order'] += [code + '.dc.html', code + '-Mobile.dc.html']
        y += max(hd, hm) + 160
    y += 200
json.dump(c, open(os.path.join(OUT, 'canvas.json'), 'w'), indent=1, ensure_ascii=False)
print('boards', len(c['boards']), 'files', len(os.listdir(OUT)))
