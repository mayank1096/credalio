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
          ('vb7', ['WS-28-EvidenceVault', 'WS-28b-EvidenceEmpty'], 'Batch 7 · Evidence vault'),
          ('vb8a', ['ASG-001-NewAssignment', 'ASG-001b-Invitations'], 'Batch 8 · New assignments'),
          ('vb8a', ['ASG-002-Overview', 'ASG-002b-Outline', 'ASG-002c-RoleSMV', 'ASG-002d-RoleEV', 'ASG-002e-RoleAV'], 'Batch 8 · Assignment preview'),
          ('vb8a', ['ASG-002f-DeclineDialog', 'ASG-002g-Declined', 'ASG-002h-Expired'], 'Batch 8 · Decline and expiry'),
          ('vb8a', ['ASG-003-NotStarted', 'ASG-003b-Incomplete', 'ASG-003c-Ready', 'ASG-003d-Agreement', 'ASG-003e-ConflictYes', 'ASG-003f-ConflictReview'], 'Batch 8 · Declaration before accepting'),
          ('vb8a', ['ASG-004-Accepted', 'ASG-004b-TeamReady', 'ASG-004c-Withdrawn', 'ASG-005-Team'], 'Batch 8 · Accepted and team'),
          ('vb8b', ['PC-01-Intro', 'PC-02-Video', 'PC-03-Reading', 'PC-18-ReadingPage2', 'PC-04-Assessment', 'PC-16-MarkedReviewed'], 'Batch 8 · Practice test · reviewing'),
          ('vb8b', ['PC-05-Nova', 'PC-06-NovaAnswer', 'PC-07-ScoreLow', 'PC-08-Capture', 'PC-09-FindingDone', 'PC-17-LastQuestion'], 'Batch 8 · Practice test · scoring with Nova'),
          ('vb8b', ['PC-10-Summary', 'PC-11-SummaryBlocked', 'PC-12-Submitted', 'PC-13-Feedback', 'PC-14-FeedbackDifferences'], 'Batch 8 · Practice test · submit and feedback'),
          ('vb9', ['MV-001-Active', 'MV-001b-Submitted', 'MV-001c-Completed', 'MV-001d-Empty', 'MV-001e-Paused', 'MV-002-Completed', 'MV-002b-Submitted'], 'Batch 9 · My Validations'),
          ('vb9', ['DSC-001-Inbox', 'DSC-001b-Creator', 'DSC-001c-Team', 'DSC-001d-CoValidator', 'DSC-002-New', 'DSC-002b-Sent', 'DSC-003-Empty', 'DSC-004-Closed', 'DSC-005-Search'], 'Batch 9 · Discussions'),
          ('vb9', ['CAL-001-Week', 'CAL-001b-Month', 'CAL-002-Availability', 'CAL-002b-Saved', 'CAL-003-Connect', 'CAL-003b-Google', 'CAL-003c-SyncError', 'CAL-007-Empty'], 'Batch 9 · Calendar'),
          ('vb9', ['CAL-004-Schedule', 'CAL-004b-Sent', 'CAL-004c-CoValidators', 'CAL-004d-NoZoom', 'CAL-005-Detail', 'CAL-005b-Pending', 'CAL-005c-Declined', 'CAL-006-Reschedule', 'CAL-006b-Cancel'], 'Batch 9 · Meetings')]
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
