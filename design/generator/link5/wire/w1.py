"""Wire unlinked buttons (href="#") to their boards in 5A and 5B. Sections that live in the other canvas go to the 5A signpost board (SG-Top) from 5A; in 5B they stay unlinked."""
import re, glob, os
R = '/home/user/credalio/design/'
SG = 'SG-Top'
# (canvas, sources or None for all, label regex, variant or None, target board)
RULES = []
def r(cv, src, lab, tgt, var=None):
    RULES.append((cv, src, re.compile(lab + r'$'), var, tgt))
# ---------- 5A shell ----------
for lab in [r'Assignment Requests( \d+)?', r'Calendar', r'Career Progression', r'Discussions( \d+)?', r'Earnings & Payout', r'Credit Wallet',
            r'My Validations( \d+)?', r'Performance & Feedback', r'Validator Profile', r'Your Assistant', r'Settings', r'Help & Support', r'Help',
            r'Open Your Assistant', r'Creator responded to Finding.*', r'New assignment offer.*', r'Meeting confirmed.*', r'Payout sent.*',
            r'Contact support', r'Add a qualification', r'Add payout details', r'Review availability', r'Resume offers', r'Change pause',
            r'Check availability', r'Set your weekly hours', r'See new offers', r'Review response', r'Open case', r'View submission',
            r'Open calendar', r'Last 90 days · view records', r'Set up secure access', r'View My Validations', r'Manage availability',
            r'Renew Subject Matter', r'Add a role or area', r'An area is missing\? Edit your areas.*', r'Start practice test',
            r'View course outline', r'Continue to acceptance']:
    r('5a', None, lab, SG)
r('5a', None, r'Readiness', 'R-01-Readiness')
r('5a', None, r'Validation Centre', 'VC-14-CentreEstablished')
r('5a', None, r'See all notifications', 'S0-Bell')
r('5a', None, r'Get more Creio', 'S0-Copilot')
r('5a', None, r'Ask Nova|Ask Nova what to send|Ask about Module 3|Catch me up|Plan my return|Plan with Nova', 'S0-AskCopilot')
r('5a', None, r'Orientation updated to v1\.1.*', 'VO-05-OverviewProgress')
r('5a', ['Join'], r'Terms|Privacy|Privacy Policy|Code of Conduct', 'OB-11b-TermsView')
r('5a', ['Agreements', 'Identity'], r'Terms|Privacy|Privacy Policy|Code of Conduct', 'R-11b-AgreementView')
r('5a', None, r'Terms|Privacy', SG)
# ---------- 5A dashboard ----------
V = ['Validator']
r('5a', V, r'Open Readiness', 'R-01-Readiness')
r('5a', V, r'Start orientation', 'VO-01-Welcome')
r('5a', V, r'Credentials & evidence.*', 'R-08-Evidence')
r('5a', V, r'Verify your identity.*', 'R-02-IdStart')
r('5a', V, r'Respond to request', 'QU-02-ActionRequired')
r('5a', V, r'How validation works|What makes a good finding|How you earn as a validator', 'VC-13-Guide')
r('5a', V, r'Tour the validation workspace', 'WT-01-Overview')
r('5a', V, r'View qualification status|See what was approved', 'QU-04-Approved')
r('5a', V, r'See what you sent', 'QU-03-InfoSubmitted')
r('5a', V, r'Continue', 'VO-01-Welcome', 's_approvedapp')
r('5a', V, r'View my result', 'RA-13-Passed', 's_passed')
r('5a', V, r'View decision|See why', 'QU-07-Restricted', 's_paused')
r('5a', V, r'View decision|See why', 'QU-07-Restricted', 's_restricted')
for v in ('s_approved', 's_active', 's_nowork', 's_returning', 's_paused', 's_restricted'):
    r('5a', V, r'Set up|Review|Continue|Verify|View record|Open|View', SG, v)
r('5a', ['Qualifications'], r'Add', SG, 'q_approved')
r('5a', ['Qualifications'], r'Add evidence', 'R-10-EvidenceList')
r('5a', ['Qualifications'], r'Open', SG, 'q_multi')
r('5a', ['Qualifications'], r'View review', 'QU-07-Restricted')
# ---------- 5A flows ----------
r('5a', ['Identity'], r'Back', 'R-02-IdStart', 'i_upload')
r('5a', ['Identity'], r'Back', 'R-03-IdUpload', 'i_selfie')
for v in ('c_expfound', 'c_noexp', 'c_expask', 'c_expmiss'):
    r('5a', ['Certificate'], r'Back', 'R-09-EvidenceAdd', v)
r('5a', ['Certificate'], r'Back', 'R-09b-ExpiryFound', 'c_areas')
r('5a', ['Certificate'], r'Back', 'R-09f-MapAreas', 'c_areaerr')
r('5a', ['Certificate'], r'Back', 'R-09f-MapAreas', 'c_experience')
r('5a', ['Certificate'], r'Back', 'R-09h-Experience', 'c_review')
r('5a', ['Certificate'], r'Delete certificate', 'R-10-EvidenceList')
for m in range(1, 7):
    for q in range(2, 6):
        r('5a', ['Module'], r'Previous question', 'VO-M%d-Q%d' % (m, q - 1), 's_%d_q%d' % (m, q))
for v in ('s_1_q2sel', 's_1_q2wrong'):
    r('5a', ['Module'], r'Previous question', 'VO-M1-Q1', v)
for k, b in (('ev', 'EV'), ('sm', 'SMV'), ('av', 'AV')):
    for q in range(2, 6):
        r('5a', ['Training'], r'Previous question', 'RT-%s-Q%d' % (b, q - 1), 't_%s_q%d' % (k, q))
r('5a', ['Lesson'], r'Back to Overview', 'VO-05-OverviewProgress', 'l_ori')
r('5a', ['Join'], r'Continue with Google|Continue with Apple', 'OB-06-About')
r('5a', ['Join'], r'Send a new code', 'OB-04-Code')
r('5a', ['Join'], r'Credalio', 'OB-01-Start')
for v, t in (('s_about', 'OB-02-Email'), ('s_expertise', 'OB-06-About'), ('s_roles', 'OB-07-Expertise'), ('s_areas', 'OB-08-Roles'),
             ('s_copilot', 'OB-09-RoleAreas'), ('s_review', 'OB-10-Copilot'), ('s_roledetail', 'OB-08-Roles'), ('s_terms', 'OB-11-Review')):
    r('5a', ['Join'], r'Back', t, v)
r('5a', ['Join'], r'Edit', 'OB-08-Roles', 's_areas')
# ---------- 5B ----------
r('5b', None, r'Get more Creio', 'YA-05-ChoosePack')
r('5b', None, r'Help', 'HLP-001-HelpSupport')
r('5b', None, r'Creator responded to Finding.*', 'DSC-001b-Creator')
r('5b', None, r'New assignment offer.*', 'ASG-002-Overview')
r('5b', None, r'Meeting confirmed.*', 'CAL-005-Detail')
r('5b', None, r'Payout sent.*', 'EAR-001-Earnings')
r('5b', ['Calendar'], r'Add hours|Edit hours', 'CAL-002-Availability')
r('5b', ['Calendar'], r'Edit in Settings', 'SET-004-Availability')
r('5b', ['Case', 'Workspace'], r'Back to My Validations', 'MV-001-Active')
r('5b', ['Case'], r'Close', 'MV-001-Active')
r('5b', ['Workspace'], r'Schedule meeting', 'CAL-004-Schedule')
r('5b', ['Workspace'], r'Compare with approved v1\.0', 'WS-21-ReReviewCompare')
r('5b', ['InviteDash'], r'My Validations', 'MV-001-Active')
r('5b', ['MyValidations'], r'Open VAL-.*', 'MV-002-Completed')
r('5b', ['MyValidations'], r'VAL-2026-0158.*', 'WS-01-Video')
r('5b', ['MyValidations'], r'View my report', 'WS-17-Report')
r('5b', ['MyValidations'], r'View audit', 'PER-003b-AuditDetail')
r('5b', ['MyValidations'], r'See qualifying cases', 'PRO-004c-QualifyingCases')
r('5b', ['Meeting'], r'Withdraw invitation', 'CAL-006b-Cancel')
r('5b', ['Perf'], r'Career Progression', 'PRO-003-Overview')
r('5b', ['PerfFb'], r'Browse activities', 'PER-005-Development')
r('5b', ['PerfFb'], r'Standards refresher.*', 'PER-005b-Activity')
r('5b', ['Quals'], r'See reviewer feedback', 'QUAL-006b-MoreEvidence')
r('5b', ['Quals'], r'(Education|Technology) → .*', 'QUAL-008-Details')
r('5b', ['Settings'], r'Request a legal name change', 'HLP-001-HelpSupport')
r('5b', ['Assignment'], r'Contact Help & Support', 'HLP-001-HelpSupport')

A = re.compile(r'<a ([^>]*?)href="#"([^>]*)>(.*?)</a>', re.S)
IF = re.compile(r'<sc-if value="\{\{([^}]+)\}\}"')
tot = {}
for cv in ('5a', '5b'):
    D = R + 'canvas%s/project/' % cv
    boards = {f[:-8] for f in os.listdir(D) if f.endswith('.dc.html')}
    for p in sorted(glob.glob(D + '*.dc.html')):
        f = os.path.basename(p)[:-8]
        if re.match(r'[A-Z]+[0-9a-z]*-', f):
            continue
        s = open(p).read()
        def sub(m):
            inner = m.group(3)
            t = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', inner)).strip().replace('&amp;', '&')
            if not t:
                a = re.search(r'aria-label="([^"]+)"', m.group(1) + m.group(2))
                t = a.group(1) if a else ''
            ifs = IF.findall(s, max(0, m.start() - 80000), m.start())
            var = ifs[-1] if ifs else None
            for c, src, lab, v, tgt in RULES:
                if c != cv or (src and f not in src) or (v and v != var) or not lab.match(t):
                    continue
                assert tgt in boards, (cv, tgt)
                tot[cv] = tot.get(cv, 0) + 1
                return '<a %shref="%s.dc.html"%s>%s</a>' % (m.group(1), tgt, m.group(2), inner)
            return m.group(0)
        n = A.sub(sub, s)
        if n != s:
            open(p, 'w').write(n)
print(tot)
