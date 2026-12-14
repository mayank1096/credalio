"""5B mobile list tables (ra-tb pf-t): more air per row, status tag beside the date on the second line."""
import re
D = '/home/user/credalio/design/canvas5b/project/'
CSS = ('@media (max-width: 760px){.pf-t tbody tr,.pf-t tfoot tr{gap:6px 12px !important;padding:16px 0 !important}'
       '.pf-t tbody tr > th:first-child b{display:block;line-height:1.4}.pf-t tbody tr > th:first-child small{display:block;margin-top:3px}'
       '.pf-t tbody tr > td:has(+ td > .ds-tag){grid-column:1 !important;grid-row:2;align-self:center}'
       '.pf-t tbody tr > td:has(> .ds-tag):not(:last-child){grid-column:2 !important;grid-row:2;justify-self:end;align-self:center}}')
for f in ['Assistant', 'Career', 'Earnings', 'Perf', 'PerfRv', 'Profile', 'Quals']:
    p = D + f + '.dc.html'
    s = open(p).read()
    if f == 'Earnings':
        s = s.replace(' data-l="When"', '')
        s = re.sub(r'<b>(VAL-\d{4}-\d{4}) · ([^<]*)</b><small class="vp-sm">', r'<b>\2</b><small class="vp-sm">\1 · ', s)
    if CSS not in s:
        i = s.find('</style>')
        s = s[:i] + CSS + '\n' + s[i:]
    open(p, 'w').write(s)
