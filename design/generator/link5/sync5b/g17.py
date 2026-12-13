"""5B big review fixes 4: adding a certificate is a focus-mode flow: slim bar with close, title and a cobalt progress line instead of the sidebar shell and the boxed stepper."""
import re
D = '/home/user/credalio/design/canvas5b/project/'
qx = open(D + 'QualExam.dc.html').read()
X = re.search(r'<a class="ds-x sm" href="QUAL-001-MyQualifications.dc.html" aria-label="Close">(<svg.*?</svg>)</a>', qx, flags=re.S).group(1)
s = open(D + 'Quals.dc.html').read()
i = s.find('<sc-if value="{{s_add}}'); j = s.find('</sc-if>', i); b = s[i:j]
if 'qu-fx' not in b:
    b = re.sub(r'<a class="mv-back ob-in" href="QUAL-004-Evidence.dc.html">.*?</a>',
               '<header class="qu-fx"><a class="ds-x sm" href="QUAL-004-Evidence.dc.html" aria-label="Close">' + X + '</a>'
               '<div class="qu-ft"><b>Add a certificate</b><small>Corporate Finance · Subject Matter Validator</small></div>'
               '<div class="qu-fp"><span><b>Step 3 of 5</b> · Areas of expertise</span><i><i style="width: 60%"></i></i></div></header>', b, count=1, flags=re.S)
    b = re.sub(r'<ol class="qu-steps ob-in2">.*?</ol>', '', b, count=1, flags=re.S)
    b = b.replace('<span class="vd-k">Add a certificate · step 3 of 5</span>', '')
    s = s[:i] + b + s[j:]
    s = s.replace('</style>\n</helmet>',
        '.ds-root:has(.qu-fx){grid-template-columns:minmax(0,1fr)}\n'
        '.ds-root:has(.qu-fx) .ds-side,.ds-root:has(.qu-fx) .ds-top,.ds-root:has(.qu-fx) .ds-scrim,.ds-root:has(.qu-fx) .v-foot{display:none}\n'
        '.qu-fx{position:sticky;top:0;z-index:30;display:flex;align-items:center;gap:16px;height:68px;margin:-32px calc(50% - 50vw) 36px calc(50% - 50vw);padding:0 28px;box-sizing:border-box;background:rgba(255,255,255,.94);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border-bottom:1.5px solid #E6EAF3}\n'
        '.qu-ft{display:flex;flex-direction:column;min-width:0}\n.qu-ft b{font-size:15px;font-weight:600;white-space:nowrap}\n.qu-ft small{font-size:12.5px;color:#8A93AD;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}\n'
        '.qu-fp{display:flex;align-items:center;gap:14px;margin-left:auto;font-size:13px;color:#5B6582;white-space:nowrap}\n.qu-fp b{font-weight:600;color:#0B1433}\n'
        '.qu-fp > i{display:block;width:180px;height:5px;border-radius:5px;background:#E6EAF3;overflow:hidden}\n.qu-fp > i i{display:block;height:100%;border-radius:5px;background:#1652F0}\n'
        '@media (max-width: 760px){.qu-fx{height:auto;flex-wrap:wrap;row-gap:10px;padding:10px 16px 12px 16px;margin:-28px calc(50% - 50vw) 24px calc(50% - 50vw)}'
        '.qu-ft{flex:1}.qu-fp{flex-basis:100%;margin-left:0;justify-content:space-between}.qu-fp > i{flex:1;width:auto;max-width:none}}\n</style>\n</helmet>', 1)
open(D + 'Quals.dc.html', 'w').write(s)
print('ok', s.count('qu-steps'))
