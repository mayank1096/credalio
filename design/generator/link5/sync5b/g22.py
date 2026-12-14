"""5B: round-icon review fixes: answer letters and numbered markers round, calendar brand marks stay square, Help tweaks."""
D = '/home/user/credalio/design/canvas5b/project/'


def css(f, add, old=None, new=None):
    p = D + f + '.dc.html'
    s = open(p).read()
    if old and old in s:
        s = s.replace(old, new)
    if add and add not in s:
        i = s.find('</style>')
        s = s[:i] + add + s[i:]
    open(p, 'w').write(s)


for f in ('Workspace', 'Practice'):
    css(f, '.ws-qo li b{border-radius:50%}\n')
css('QualExam', '.ra-lg i{border-radius:50%}\n')
css('Assignment', '.as-oh i,.as-dt h3 span{border-radius:50%}\n')
p = D + 'Calendar.dc.html'
s = open(p).read()
s = s.replace(',.cal-lo{border-radius:50% !important}', '{border-radius:50% !important}').replace('.cal-lo{border-radius:50% !important}\n', '')
open(p, 'w').write(s)
css('Perf', '.pf-lc i{flex-shrink:0}\n')
css('MyValidations', '@media (max-width: 760px){.mv-fl .mv-sel{flex:1 1 auto;white-space:nowrap}}\n')
css('Support', '@media (max-width: 1180px) and (min-width: 961px){.vc-gl > .vc-gd:nth-child(3){flex-direction:row;align-items:center;gap:14px}.vc-gl > .vc-gd:nth-child(3) .vc-gi{margin:0}}\n',
    'placeholder="Search guides, e.g. “re-review” or “payout date”"', 'placeholder="Search guides"')
print('ok')
