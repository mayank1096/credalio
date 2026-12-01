"""Lays out canvas.json for the Link 5A canvas from each batch's board list and measured heights."""
import os, json
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, '..', '..', 'canvas5a', 'project'))
GROUPS = [('vb1', ['S0-Layout', 'S0-Bell', 'S0-Account', 'S0-Copilot', 'S0-AskCopilot', 'S0-Patterns-States', 'S0-Patterns-Dialogs'], 'Batch 1 · Validator shell, menus, Nova and shared patterns'),
          ('vb1', ['D-01-NewJoined', 'D-03-UnderReview', 'D-04-ActionNeeded', 'D-03c-NotApproved', 'D-03b-ApprovedNotice', 'D-02-Qualifying', 'D-10-AwaitingResult', 'D-10b-ResultReady'], 'Batch 1 · Dashboard while becoming a validator: applied → reviewed → training → assessed'),
          ('vb1', ['D-05-Activated', 'D-06-ActiveWork', 'D-07-NoWork', 'D-08b-Returning', 'D-08-Paused', 'D-09-Restricted'], 'Batch 1 · Dashboard as an active validator'),
          ('vb1c', ['UPD-001-Updates', 'UPD-002-NewAssignment', 'NOVA-015-Orientation', 'NOVA-016-RoleTraining', 'NOVA-017-KCPaused'], 'Batch 1 · Course updates and learning with Nova'),
          ('vb2', ['OB-01-Start', 'OB-02-Email', 'OB-03-EmailExists', 'OB-04-Code', 'OB-05-CodeError', 'OB-06-About', 'OB-07-Expertise', 'OB-08-Roles', 'OB-08b-RoleDetailsSMV', 'OB-08b-RoleDetailsEV', 'OB-08b-RoleDetailsAV', 'OB-09-RoleAreas', 'OB-10-Copilot', 'OB-11-Review', 'OB-11b-TermsView', 'OB-12-Creating', 'OB-13-YoureIn'], 'Batch 2 · Becoming a validator: sign-up'),
          ('vb2q', ['QU-01-Pending', 'QU-02-ActionRequired', 'QU-03-InfoSubmitted', 'QU-04-Approved', 'QU-05-LiveEnabled', 'QU-06-MultiRole', 'QU-07-Restricted'], 'Batch 2 · My Qualifications'),
          ('vb3', ['R-01-Readiness', 'R-02-IdStart', 'R-03-IdUpload', 'R-04-IdSelfie', 'R-05-IdChecking', 'R-06-IdFailed', 'R-07-IdVerified', 'R-12-Readiness4', 'R-13-ReadinessDone'], 'Batch 3 · Readiness and identity check'),
          ('vb3b', ['R-08-Evidence', 'R-08a-RoleEmpty', 'R-10-EvidenceList', 'R-10b-EvidenceEducational', 'R-10c-EvidenceReady', 'R-09-EvidenceAdd', 'R-09b-ExpiryFound', 'R-09c-NoExpiryFound', 'R-09d-ExpiryAsk', 'R-09e-ExpiryMissing', 'R-09f-MapAreas', 'R-09g-MapError', 'R-09h-Experience', 'R-09i-Review', 'R-09j-EditCertificate'], 'Batch 3 · Credentials and evidence'),
          ('vb3c', ['R-11-Declarations', 'R-11b-AgreementView', 'R-11d-ConflictOfInterest', 'R-11c-ConflictForm'], 'Batch 3 · Agreements and conflict of interest')]
c = {'v': 3, 'title': 'Credalio · Link 5A · Becoming a validator', 'attachments': {}, 'boards': {}, 'createdOnFiles': {'at': '2026-11-28T09:00:00Z', 'v': 1},
     'designSystems': [], 'launch': {'view': 'canvas'}, 'noteOrder': [], 'notes': {}, 'order': [], 'pages': [{'id': 'main', 'name': 'Becoming a validator'}]}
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
