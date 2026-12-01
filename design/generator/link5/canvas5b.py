"""Lays out canvas.json for the Link 5B canvas from each batch's board list and measured heights."""
import os, json
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, '..', '..', 'canvas5b', 'project'))
GROUPS = [('vb7', ['WS-01-Video', 'WS-02-Reading', 'WS-31-ReadingPage2', 'WS-03-Assessment', 'WS-27-MarkedReviewed'], 'Batch 7 · Workspace · reviewing a lesson'),
          ('vb7', ['WS-04-ScoreLow', 'WS-05-Capture', 'WS-06-FindingDone', 'WS-30-LastQuestion'], 'Batch 7 · Workspace · scoring, evidence and findings'),
          ('vb7', ['WS-07-Nova', 'WS-08-NovaAnswer', 'WS-09-Team', 'WS-10-Creator', 'WS-29-CaseChat'], 'Batch 7 · Workspace · Nova and Discuss'),
          ('vb7', ['WS-14-EVVariant', 'WS-15-AVVariant', 'WS-25-SessionExpired', 'WS-26-Paused'], 'Batch 7 · Workspace · other roles and states'),
          ('vb7', ['WS-11-Summary', 'WS-12-SummaryBlocked', 'WS-13-Submitted', 'WS-16-ReportWaiting', 'WS-17-Report'], 'Batch 7 · Submit and the validation report'),
          ('vb7', ['WS-18-LeadSummary', 'WS-19-ReleaseConfirm'], 'Batch 7 · Case Lead'),
          ('vb7', ['WS-20-ReReview', 'WS-21-ReReviewCompare', 'WS-22-ReSubmit', 'WS-23-Final', 'WS-24-Update'], 'Batch 7 · Re-review, final result and course updates'),
          ('vb7', ['WS-28-EvidenceVault', 'WS-28b-EvidenceEmpty'], 'Batch 7 · Evidence vault')]
c = {'v': 3, 'title': 'Credalio · Link 5B · Validator work', 'attachments': {}, 'boards': {}, 'createdOnFiles': {'at': '2026-12-01T11:00:00Z', 'v': 1},
     'designSystems': [], 'launch': {'view': 'canvas'}, 'noteOrder': [], 'notes': {}, 'order': [], 'pages': [{'id': 'main', 'name': 'Validator work'}]}
y = 0
for n, (batch, codes, text) in enumerate(GROUPS):
    allb = {b[0]: b for b in json.load(open(os.path.join(HERE, batch + '_boards.json')))}
    boards = [allb[c] for c in codes]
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
