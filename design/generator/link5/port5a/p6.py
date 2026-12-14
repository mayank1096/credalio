"""Port 5B fixes to 5A, part 6 (leftovers): flat artefact viewer, RA-01 rebalance, wider knowledge check, walkthrough gaps, Nova-paused avatar on mobile, RA-12 one card + no orphans, offline pill icon-only, swipe Supports chips, D-04 thread due pill + flat upload row."""
import os
D = '/home/user/credalio/design/canvas5a/project/'
H = '1.5px solid #F0F2F8'
CSS = {
 'Exam': ('.ra-art{border:0 !important;border-radius:0 !important;overflow:visible !important}'
          '.ra-tabs{background:none !important;padding:0 !important;gap:22px !important;flex-wrap:nowrap !important;overflow-x:auto}'
          '.ra-tabs button{height:44px !important;padding:0 2px !important;border-radius:0 !important;box-shadow:none !important;background:none !important}'
          '.ra-tabs button.on{box-shadow:inset 0 -2px 0 #1652F0 !important;color:#0B1433 !important}'
          '.ra-doc{padding:16px 0 0 0 !important}\n'
          '@media (max-width: 760px){.ra-sv.off{font-size:0 !important;gap:0 !important}}\n'),
 'Assessment': ('@media (min-width: 1181px){.ra-ig{align-items:stretch !important}.ra-im{display:contents !important}'
                '.ra-im > section:first-child{grid-column:1;grid-row:1}.ra-ig > .ra-ready{grid-column:2;grid-row:1;position:static !important}'
                '.ra-im > section + section{grid-column:1 / -1;grid-row:2}.ra-im > section:first-child{display:flex;flex-direction:column}.ra-im > section:first-child .ra-tp{flex:1;grid-auto-rows:1fr}}\n'
                '.ra-out .id-oc:has(> .ra-mk + .ra-kv){gap:0 !important;border:1.5px solid #E6EAF3;border-radius:20px;background:#FFFFFF;overflow:hidden}'
                '.id-oc > .ra-mk + .ra-kv{border:0 !important;border-radius:0 !important;border-top:' + H + ' !important}'
                '.id-oc > .ra-mk:has(+ .ra-kv){border:0 !important;border-radius:0 !important}'
                '.ra-nw{white-space:nowrap}\n'),
 'Training': '.vo-qwrap{max-width:880px !important}.vl-pzc .nv-av{display:block !important}\n',
 'Module': '.vl-pzc .nv-av{display:block !important}\n',
 'Lesson': '.vl-pzc .nv-av{display:block !important}\n',
 'Walkthrough': ('.vo-vid .wt-ab{margin-top:20px !important}\n'
                 '@media (min-width: 961px){.vo-vid:has(.wt-f) + .vl-foot{margin-right:300px}}\n'),
 'Evidence': '@media (max-width: 760px){.ev-sup{flex-wrap:nowrap !important;overflow-x:auto;scrollbar-width:none;margin-right:-16px;padding-right:16px}.ev-sup > *{flex-shrink:0}}\n',
 'Validator': ('.vd-thread .vd-due{position:static !important;order:-1;align-self:flex-start;box-shadow:none !important}'
               '.vd-msg.draft{align-self:stretch !important;border:0 !important;border-top:1.5px solid #F3EAD6 !important;border-radius:0 !important;background:none !important;padding:14px 0 0 0 !important}'
               '.vd-msg.draft p{background:none !important;padding:0 !important}\n'),
}
for f, add in CSS.items():
    p = D + f + '.dc.html'
    s = open(p).read()
    if f == 'Assessment':
        for t in ('SMVS-ASM 1.0', 'RA-SMV-261103-0847'):
            s = s.replace('>' + t + '<', '><span class="ra-nw">' + t + '</span><').replace('· ' + t + '<', '· <span class="ra-nw">' + t + '</span><')
    if add not in s:
        i = s.rfind('</style>')
        s = s[:i] + add + s[i:]
    open(p, 'w').write(s)
print('ok')
