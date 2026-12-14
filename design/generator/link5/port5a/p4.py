"""Port 5B fixes to 5A, part 4: no boxes inside cards (stats, comparisons, rows, CTAs) across onboarding, readiness, assessment, updates, Validation Centre and orientation; separators in the bell list."""
import glob, os, re
D = '/home/user/credalio/design/canvas5a/project/'
H = '1.5px solid #F0F2F8'
FL = 'border:0 !important;border-radius:0 !important;background:none !important;box-shadow:none !important'
SIDE = lambda c: ('%s{%s;padding:4px 0 4px 32px !important;border-left:%s !important}\n@media (max-width: 960px){%s{padding:18px 0 0 0 !important;border-left:0 !important;border-top:%s !important}}\n' % (c, FL, H, c, H))
DS = ('.ra-ds{gap:0 !important;padding:14px 0;border-top:' + H + ';border-bottom:' + H + '}.ra-ds li{' + FL + ';padding:0 8px !important}.ra-ds li + li{border-left:' + H + ' !important}\n')
WT = ('.wt-st{gap:0 !important;border:1.5px solid #E6EAF3;border-radius:18px;background:#FFFFFF;overflow:hidden}.wt-st li{border:0 !important;border-radius:0 !important}.wt-st li + li{border-left:' + H + ' !important}\n'
      '@media (max-width: 760px){.wt-st{grid-template-columns:minmax(0,1fr) !important}.wt-st li + li{border-left:0 !important;border-top:' + H + ' !important}}\n')
CSS = {
 'Join': ('.jn-dfacts{' + FL + ';gap:0 !important;padding:14px 0 !important;border-top:' + H + ' !important;border-bottom:' + H + ' !important}.jn-dfacts > div{padding:0 16px}.jn-dfacts > div:first-child{padding-left:0}.jn-dfacts > div + div{border-left:' + H + '}\n'
          '.jn-agree + .jn-acts{margin-top:28px !important}\n'),
 'Certificate': '.cw-sum{' + FL + ';padding:0 !important}\n',
 'Agreements': '.ag-cl{gap:0 !important}.ag-cl li{' + FL + ';padding:14px 0 !important}.ag-cl li + li{border-top:' + H + ' !important}\n',
 'Readiness': (SIDE('.rq-top .rq-next') +
               '.rq-go2{' + FL + ';padding:0 0 20px 0 !important;border-bottom:' + H + ' !important}\n'),
 'Assessment': ('.ra-mk{gap:0 !important;padding:16px 0;border:1.5px solid #E6EAF3;border-radius:18px;background:#FFFFFF}.ra-mk > div{' + FL + ';padding:0 20px !important}.ra-mk > div + div{border-left:' + H + ' !important}\n' + DS + WT),
 'Exam': (DS + '.ra-mt{gap:0 !important}.ra-mr{' + FL + ';padding:14px 0 !important}.ra-mr + .ra-mr{border-top:' + H + ' !important}\n'),
 'Walkthrough': WT,
 'Invite': ('.vu-team{gap:0 !important}.vu-team li{' + FL + ';padding:14px 0 !important}.vu-team li + li{border-top:' + H + ' !important}\n'
            '.vu-cmp{gap:0 !important}.vu-cv{' + FL + ';padding:4px 0 4px 24px !important;opacity:1 !important}.vu-cv:first-child{padding-left:0 !important}.vu-cv + .vu-cv{border-left:' + H + ' !important}\n'
            '@media (max-width: 760px){.vu-cmp{grid-template-columns:minmax(0,1fr) !important}.vu-cv{padding:0 0 16px 0 !important}.vu-cv + .vu-cv{border-left:0 !important;border-top:' + H + ' !important;padding:16px 0 0 0 !important}}\n'),
 'Revalidation': '.vu-v{' + FL + ';padding:0 !important}\n',
 'Centre': ('.vc-gl{gap:0;border:1.5px solid #E6EAF3;border-radius:20px;background:#FFFFFF;overflow:hidden}.vc-gl > .vc-gd{border:0;border-radius:0}.vc-gl > .vc-gd:hover{transform:none;box-shadow:none;background:#F5F8FF}\n'
            '.vc-gl > .vc-gd:not(:nth-child(3n+1)){border-left:' + H + '}.vc-gl > .vc-gd:nth-child(n+4){border-top:' + H + '}\n'
            '@media (max-width: 1180px){.vc-gl > .vc-gd{border-left:0 !important;border-top:0 !important}.vc-gl > .vc-gd:nth-child(2n){border-left:' + H + ' !important}.vc-gl > .vc-gd:nth-child(n+3){border-top:' + H + ' !important}}\n'
            '@media (max-width: 960px){.vc-gl > .vc-gd:nth-child(n){border-left:0 !important}.vc-gl > .vc-gd + .vc-gd{border-top:' + H + ' !important}}\n'
            '.vc-cmp{gap:0 !important}.vc-cmp > div{' + FL + ';padding:2px 0 2px 22px !important}.vc-cmp > div:first-child{padding-left:0 !important}.vc-cmp > div + div{border-left:' + H + ' !important}\n'
            '@media (max-width: 960px){.vc-cmp > div{padding:0 0 14px 0 !important}.vc-cmp > div + div{border-left:0 !important;border-top:' + H + ' !important;padding:14px 0 0 0 !important}}\n'
            '.vc-fb:not(.ok){' + FL + ';padding:16px 0 0 0 !important;border-top:' + H + ' !important}\n'),
 'Module': ('.vo-kci .vo-kf{background:none !important;border:1.5px solid #E6EAF3}.vo-kci .vo-kf li + li{border-left:' + H + '}\n'
            '.vo-rem{gap:0 !important;background:#FFFFFF;border:1.5px solid #E6EAF3;border-radius:22px;overflow:hidden}.vo-rc{border:0 !important;border-radius:0 !important}.vo-rc + .vo-rc{border-left:' + H + '}\n'
            '@media (max-width: 960px){.vo-rc + .vo-rc{border-left:0;border-top:' + H + '}}\n'
            '.vo-commit .jn-agree{background:none !important;border-radius:0 !important;padding:16px 0 0 0 !important;border-top:' + H + '}\n'
            '.vo-rm a{padding:12px 0}\n'),
 'Orientation': ('.vo-j3{gap:0 !important;background:#FFFFFF;border:1.5px solid #E6EAF3;border-radius:20px;overflow:hidden}.vo-js{border:0 !important;border-radius:0 !important}.vo-js + .vo-js{border-left:' + H + '}\n'
                 '@media (max-width: 960px){.vo-js + .vo-js{border-left:0;border-top:' + H + '}}\n' + SIDE('.vo-hub .vo-up')),
}
for f, add in CSS.items():
    p = D + f + '.dc.html'
    s = open(p).read()
    if add not in s:
        i = s.rfind('</style>')
        s = s[:i] + add + s[i:]
        open(p, 'w').write(s)
NL = '.v-nl li + li{border-top:' + H + '}.v-nl li a{margin:4px 0}\n'
for p in sorted(glob.glob(D + '*.dc.html')):
    if re.match(r'[A-Z]+[0-9a-z]*-', os.path.basename(p)):
        continue
    s = open(p).read()
    if re.search(r'class="v-nl\b', s) and NL not in s:
        i = s.rfind('</style>')
        open(p, 'w').write(s[:i] + NL + s[i:])
print('ok')
