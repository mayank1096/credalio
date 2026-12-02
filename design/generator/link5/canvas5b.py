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
          ('vb9', ['CAL-004-Schedule', 'CAL-004b-Sent', 'CAL-004c-CoValidators', 'CAL-004d-NoZoom', 'CAL-005-Detail', 'CAL-005b-Pending', 'CAL-005c-Declined', 'CAL-006-Reschedule', 'CAL-006b-Cancel'], 'Batch 9 · Meetings'),
          ('vb10', ['PER-001-Overview', 'PER-002-Breakdown', 'PER-002b-Methodology', 'PER-002c-Evidence'], 'Batch 10 · Performance · overview and breakdown'),
          ('vb10', ['PER-002d-NoData', 'PER-002e-Provisional', 'PER-002f-Partial', 'PER-002g-UnderDispute', 'PER-002h-Recalculating', 'PER-002i-Error'], 'Batch 10 · Performance · score states'),
          ('vb10', ['PER-002A-ReviewAccuracy', 'PER-002A-b-CaseEvidence', 'PER-002A-c-PartiallyUpheld', 'PER-002A-d-AuditScoring', 'PER-002A-e-RequestCorrection', 'PER-002A-f-CorrectionSent'], 'Batch 10 · Performance · dimension and case evidence'),
          ('vb10', ['PER-003-Inbox', 'PER-003b-AuditDetail', 'PER-003c-DevFeedback', 'PER-003d-Recognition', 'PER-003e-Acknowledged', 'PER-003f-Clarify', 'PER-003g-ClarifyThread', 'PER-003h-CorrectiveAction', 'PER-003i-Overturned', 'PER-003j-Empty'], 'Batch 10 · Feedback and quality reviews'),
          ('vb10', ['PER-004-History', 'PER-004b-Snapshot', 'PER-004c-Compare', 'PER-004d-ChangeLog', 'PER-004e-Corrected', 'PER-004f-NoHistory'], 'Batch 10 · Performance history'),
          ('vb10', ['PER-005-Development', 'PER-005b-Activity', 'PER-005c-Recommended', 'PER-005d-Dismiss', 'PER-005e-SubmitEvidence', 'PER-005f-Pending', 'PER-005g-Corrective', 'PER-005h-Progress', 'PER-005i-NeedsRevision', 'PER-005j-Empty'], 'Batch 10 · Improvement and development'),
          ('vb10', ['PER-006-Requests', 'PER-006b-NewRequest', 'PER-006c-Submitted', 'PER-006d-UnderReview', 'PER-006e-ResponseNeeded', 'PER-006f-DecisionAmended', 'PER-006g-Upheld', 'PER-006h-Closed', 'PER-006i-PromotionHold'], 'Batch 10 · Reviews and disputes'),
          ('vb11', ['PRO-003-Overview', 'PRO-003b-InProgress', 'PRO-003c-VerificationPending', 'PRO-003d-Restricted', 'PRO-003e-DataUnavailable', 'PRO-005-Advanced', 'PRO-005b-RankHistory'], 'Batch 11 · Career Progression'),
          ('vb11', ['PRO-004-Requirements', 'PRO-004b-PrincipalPath', 'PRO-004c-QualifyingCases', 'PRO-004d-ReportRecord'], 'Batch 11 · Requirements and qualifying cases'),
          ('vb11', ['QUAL-001-MyQualifications', 'QUAL-002-Expand', 'QUAL-003-Requirements', 'QUAL-004-Evidence', 'QUAL-004b-AddCertificate', 'QUAL-004c-Updated', 'QUAL-004d-Renew'], 'Batch 11 · My Qualifications · expanding'),
          ('vb11', ['QUAL-005-AssessmentIntro', 'QUAL-005b-Question', 'QUAL-005c-Result', 'QUAL-005d-RetakeVariant', 'QUAL-006-Verification', 'QUAL-006b-MoreEvidence'], 'Batch 11 · Competency assessment and verification'),
          ('vb11', ['QUAL-007-Approved', 'QUAL-007b-Limited', 'QUAL-007c-NotAuthorized', 'QUAL-008-Details', 'QUAL-009-History'], 'Batch 11 · Decisions and history'),
          ('vb12', ['VP-01-Overview', 'VP-02-PublicPreview', 'VP-03-EditBasics', 'VP-04-Expertise', 'VP-08-Qualifications', 'VP-08b-ExitRole', 'VP-08c-RoleExited', 'VP-09-Saved', 'VP-10-Unsaved'], 'Batch 12 · Validator Profile'),
          ('vb12', ['SET-001-Account', 'SET-001b-Copied', 'SET-001c-IDCard', 'SET-001d-Saved', 'SET-001e-Suspended', 'SET-002-Security', 'SET-002b-2FA', 'SET-002c-2FAOn'], 'Batch 12 · Settings · account and security'),
          ('vb12', ['SET-003-Notifications', 'SET-003b-Saved', 'SET-004-Availability', 'SET-004b-Pause', 'SET-004c-Paused', 'SET-005-Privacy', 'SET-005b-Deactivate'], 'Batch 12 · Settings · notifications, availability, privacy'),
          ('vb12', ['YA-01-Home', 'YA-02-History', 'YA-03-UsageDetail', 'YA-04-AllowanceDetail', 'YA-09-RunningLow', 'YA-10-AllowanceUsed', 'YA-11-Consent', 'YA-12-NewValidator'], 'Batch 12 · Your Assistant · Creio'),
          ('vb12', ['YA-05-ChoosePack', 'YA-06-Review', 'YA-07-Complete', 'YA-08-NotEnoughCredits', 'HLP-001-HelpSupport', 'EAR-001-Earnings', 'LEG-001-Terms'], 'Batch 12 · Optional top-up, help, earnings, terms')]
c = {'v': 3, 'title': 'Credalio · Link 5B · Validator work', 'attachments': {}, 'boards': {}, 'createdOnFiles': {'at': '2026-12-01T11:00:00Z', 'v': 1},
     'designSystems': [], 'launch': {'view': 'canvas'}, 'noteOrder': [], 'notes': {}, 'order': [], 'pages': [{'id': 'main', 'name': 'Validator work'}]}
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
