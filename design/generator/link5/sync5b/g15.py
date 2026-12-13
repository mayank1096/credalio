"""5B big review fixes 2: the record-correction dialog fits its screen: two-column compact reasons on desktop, a select on mobile, plain confirm checkbox."""
D = '/home/user/credalio/design/canvas5b/project/'
s = open(D + 'Perf.dc.html').read()
CHEV = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"></path></svg>'
if 'pf-rsel' not in s:
    k = s.find('<div class="vl-opts pf-rs" role="radiogroup">'); e = s.find('</div>', k) + 6
    s = s[:e] + '<span class="ra-sel pf-rsel" role="button" tabindex="0" aria-label="What needs to be reviewed?">Incorrect case evidence' + CHEV + '</span>' + s[e:]
    s = s.replace('</style>\n</helmet>',
        '@media (min-width: 761px){.pf-dlg{width:680px}}\n.pf-rs{display:grid !important;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px !important}\n'
        '.pf-rs .ds-opt{min-height:46px;padding:8px 12px;gap:10px;font-size:14px;line-height:1.35}\n.pf-rs .ds-opt:first-child,.pf-rs .ds-opt:nth-child(2){grid-column:1 / -1}\n'
        '.pf-rsel{display:none}\n'
        '.pf-cf{min-height:0 !important;padding:4px 0 !important;border:0 !important;background:none !important;box-shadow:none !important}\n'
        '.pf-dlg .ws-fd{min-height:0}\n'
        '@media (max-width: 760px){.pf-rs{display:none !important}.pf-rsel{display:flex}}\n</style>\n</helmet>', 1)
open(D + 'Perf.dc.html', 'w').write(s)
print('ok')
