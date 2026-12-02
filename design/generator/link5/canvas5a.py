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
          ('vb3c', ['R-11-Declarations', 'R-11b-AgreementView', 'R-11d-ConflictOfInterest', 'R-11c-ConflictForm'], 'Batch 3 · Agreements and conflict of interest'),
          ('vb4', ['VO-00-Locked', 'VO-01-Welcome', 'VO-02-WelcomeBack', 'VO-03-Restricted', 'VO-04-Overview', 'VO-05-OverviewProgress'], 'Batch 4 · Orientation · hub and welcome'),
          ('vb4', ['VO-M1-1-Overview', 'VO-M1-2-Video', 'VO-M1-2b-Transcript', 'VO-M1-3-Remember', 'VO-M1-4-KCIntro', 'VO-M1-Q1', 'VO-M1-Q2', 'VO-M1-Q2a-Selected', 'VO-M1-Q2b-Incorrect', 'VO-M1-Q3', 'VO-M1-Q4', 'VO-M1-Q5', 'VO-M1-Passed', 'VO-M1-Retry'], 'Batch 4 · Orientation · Module 1'),
          ('vb4', ['VO-M2-1-Overview', 'VO-M2-1b-RoleSMV', 'VO-M2-1c-RoleAV', 'VO-M2-2-Video', 'VO-M2-2b-Transcript', 'VO-M2-3-Remember', 'VO-M2-4-KCIntro', 'VO-M2-Q1', 'VO-M2-Q2', 'VO-M2-Q3', 'VO-M2-Q4', 'VO-M2-Q5', 'VO-M2-Passed', 'VO-M2-Retry'], 'Batch 4 · Orientation · Module 2'),
          ('vb4', ['VO-M3-1-Overview', 'VO-M3-2-Video', 'VO-M3-2b-Transcript', 'VO-M3-3-Remember', 'VO-M3-4-KCIntro', 'VO-M3-Q1', 'VO-M3-Q2', 'VO-M3-Q3', 'VO-M3-Q4', 'VO-M3-Q5', 'VO-M3-Passed', 'VO-M3-Retry'], 'Batch 4 · Orientation · Module 3'),
          ('vb4', ['VO-M4-1-Overview', 'VO-M4-2-Video', 'VO-M4-2b-Transcript', 'VO-M4-3-Remember', 'VO-M4-4-KCIntro', 'VO-M4-Q1', 'VO-M4-Q2', 'VO-M4-Q3', 'VO-M4-Q4', 'VO-M4-Q5', 'VO-M4-Passed', 'VO-M4-Retry'], 'Batch 4 · Orientation · Module 4'),
          ('vb4', ['VO-M5-1-Overview', 'VO-M5-2-Video', 'VO-M5-2b-Transcript', 'VO-M5-3-Remember', 'VO-M5-4-KCIntro', 'VO-M5-Q1', 'VO-M5-Q2', 'VO-M5-Q3', 'VO-M5-Q4', 'VO-M5-Q5', 'VO-M5-Passed', 'VO-M5-Retry'], 'Batch 4 · Orientation · Module 5'),
          ('vb4', ['VO-M6-1-Overview', 'VO-M6-2-Video', 'VO-M6-2b-Transcript', 'VO-M6-3-Remember', 'VO-M6-3b-RememberTicked', 'VO-M6-4-KCIntro', 'VO-M6-Q1', 'VO-M6-Q2', 'VO-M6-Q3', 'VO-M6-Q4', 'VO-M6-Q5', 'VO-M6-Passed', 'VO-M6-Retry'], 'Batch 4 · Orientation · Module 6'),
          ('vb5', ['RT-01-Pathways', 'RT-02-PathwaysMulti', 'RT-12-Complete', 'RT-13-CompletePartial'], 'Batch 5 · Role training · pathway'),
          ('vb5', ['RT-EV-0-Intro', 'RT-EV-L1', 'RT-EV-L1a-Unanswered', 'RT-EV-L2', 'RT-EV-L3', 'RT-EV-L4', 'RT-EV-Q1', 'RT-EV-Q2', 'RT-EV-Q3', 'RT-EV-Q4', 'RT-EV-Q5', 'RT-EV-Passed', 'RT-EV-Retry'], 'Batch 5 · Role training · Educational Validator'),
          ('vb5', ['RT-SMV-0-Intro', 'RT-SMV-L1', 'RT-SMV-L2', 'RT-SMV-L3', 'RT-SMV-L4', 'RT-SMV-Q1', 'RT-SMV-Q2', 'RT-SMV-Q3', 'RT-SMV-Q4', 'RT-SMV-Q5', 'RT-SMV-Passed', 'RT-SMV-Retry'], 'Batch 5 · Role training · Subject Matter Validator'),
          ('vb5', ['RT-AV-0-Intro', 'RT-AV-L1', 'RT-AV-L2', 'RT-AV-L3', 'RT-AV-L4', 'RT-AV-Q1', 'RT-AV-Q2', 'RT-AV-Q3', 'RT-AV-Q4', 'RT-AV-Q5', 'RT-AV-Passed', 'RT-AV-Retry'], 'Batch 5 · Role training · Assessment Validator'),
          ('vb5', ['WT-01-Overview', 'WT-02-Layout', 'WT-03-Lessons', 'WT-04-Scoring', 'WT-05-NovaDiscuss', 'WT-06-Submit', 'WT-07-Complete'], 'Batch 5 · Workspace walkthrough'),
          ('vb5', ['VC-14-CentreEstablished', 'VC-13-Guide', 'VC-13b-GuideThanks'], 'Batch 5 · Validation Centre'),
          ('vb6', ['RA-01-Intro', 'RA-01b-ReadinessFailed', 'RA-02-BeginConfirm', 'RA-16-Resume', 'RA-17-AttemptsUsed'], 'Batch 6 · Role Assessment · before you begin'),
          ('vb6', ['RA-Q1-Single', 'RA-Q2-Multiple', 'RA-Q3-BestResponse', 'RA-Q4-Ordering', 'RA-Q5-Matching', 'RA-Q6-Evidence', 'RA-Q7-ScoreJudgement', 'RA-Q8-ShortAnswer', 'RA-Q9-Artefact'], 'Batch 6 · Role Assessment · the nine question formats'),
          ('vb6', ['RA-S1-Offline', 'RA-S2-TenMinutes', 'RA-S3-LeaveBlocked', 'RA-S4-TimeUp'], 'Batch 6 · Role Assessment · timer and connection states'),
          ('vb6', ['RA-10-Review', 'RA-11-SubmitConfirm', 'RA-11b-SubmitFailed', 'RA-12-Submitted', 'RA-12b-SubmittedTimeUp'], 'Batch 6 · Role Assessment · review and submit'),
          ('vb6', ['RA-13-Passed', 'RA-14-NotPassed', 'RA-15-History'], 'Batch 6 · Role Assessment · results')]
c = {'v': 3, 'title': 'Credalio · Link 5A · Becoming a validator', 'attachments': {}, 'boards': {}, 'createdOnFiles': {'at': '2026-11-28T09:00:00Z', 'v': 1},
     'designSystems': [], 'launch': {'view': 'canvas'}, 'noteOrder': [], 'notes': {}, 'order': [], 'pages': [{'id': 'main', 'name': 'Becoming a validator'}]}
y = 0
for n, (batch, codes, text) in enumerate(GROUPS):
    allb = {b[0]: b for b in json.load(open(os.path.join(HERE, batch + '_boards.json')))}
    boards = [allb[c] for c in codes]
    H = json.load(open(os.path.join(HERE, batch + '_h.json')))
    nid = 'row-%s-%d' % (batch, n)
    c['notes'][nid] = {'x': 0, 'y': y, 'text': text, 'kind': 'title1', 'maxW': 4000, 'page': 'main'}
    c['noteOrder'].append(nid)
    y += 140
    # one row per section: each screen's desktop board with its mobile board beside it, wrapping after PER screens
    PER = 10
    for r in range(0, len(boards), PER):
        x, rowh = 0, 0
        for code, title, _ in boards[r:r + PER]:
            hd, hm = H[code + '.dc.html'], H[code + '-Mobile.dc.html']
            c['boards'][code + '.dc.html'] = {'x': x, 'y': y, 'w': 1440, 'h': hd, 'title': title + ' · Desktop', 'page': 'main', 'expand': 'fill', 'is_interactive': True}
            c['boards'][code + '-Mobile.dc.html'] = {'x': x + 1520, 'y': y, 'w': 390, 'h': hm, 'title': title + ' · Mobile', 'page': 'main', 'is_interactive': True}
            c['order'] += [code + '.dc.html', code + '-Mobile.dc.html']
            x += 1440 + 80 + 390 + 240
            rowh = max(rowh, hd, hm)
        y += rowh + 160
    y += 200
json.dump(c, open(os.path.join(OUT, 'canvas.json'), 'w'), indent=1, ensure_ascii=False)
print('boards', len(c['boards']), 'files', len(os.listdir(OUT)))
