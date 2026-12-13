"""5B sync, batch 4 review fixes (career, qualifications): radio dots, hairline expertise areas, notes folded into the outcome card, grey bars while verifying, mobile timeline and card headers stack, right-aligned last headers."""
import re
D = '/home/user/credalio/design/canvas5b/project/'
def css(s, add):
    if add in s: return s
    return s.replace('</style>\n</helmet>', add + '</style>\n</helmet>', 1)
MOB = ('.ra-tb thead th:last-child{text-align:right}\n.ra-kv dt{white-space:nowrap}\n.id-out .vd-sub{text-wrap:balance}\n'
       '@media (max-width: 760px){.vd-ch{flex-wrap:wrap;row-gap:2px}.vd-ch > .vd-k{flex-basis:100%;order:3}'
       '.mv-tl li > span{flex:1;min-width:0}.mv-tl li > small{max-width:40%;text-align:right}}\n')
s = open(D + 'Career.dc.html').read()
s = css(s, MOB + '.vl-opts .ds-opt > .qu-dot{flex:0 0 20px}\n.cp-req li:has(.vd-pul.gy) .pf-db i{background:#CBD3E6}\n')
open(D + 'Career.dc.html', 'w').write(s)
s = open(D + 'Quals.dc.html').read()
s = css(s, MOB + '.qu-ac{gap:0 !important}\n'
        '.qu-a,.qu-a.x{background:none;border:0;border-radius:0;padding:2px 20px;border-left:1.5px solid #F0F2F8}\n'
        '.qu-a:first-child{padding-left:0;border-left:0}\n'
        '@media (max-width: 760px){.qu-a,.qu-a.x{padding:12px 0;border-left:0;border-top:1.5px solid #F0F2F8}.qu-a:first-child{padding-top:2px;border-top:0}}\n')
s = re.sub(r'(<dt>Career rank</dt><dd>Principal Validator \(unchanged\)</dd></div>)</dl><p class="as-fn as-c"><svg.*?</svg>This doesn’t include Advanced Corporate Finance or other finance specialisations\.</p>',
           r'\1<div><dt>Not included</dt><dd>Advanced Corporate Finance, other finance specialisations</dd></div></dl>', s, flags=re.S)
s = re.sub(r'(<dt>Limits</dt><dd>Investment appraisal topics excluded until further evidence</dd></div>)</dl><p class="as-nb am qu-ln"><svg.*?</svg><span>To lift the limit, add investment appraisal evidence to this request\.</span></p>',
           r'\1<div><dt>To lift the limit</dt><dd>Add investment appraisal evidence</dd></div></dl>', s, flags=re.S)
open(D + 'Quals.dc.html', 'w').write(s)
s = open(D + 'QualExam.dc.html').read(); s = css(s, '.id-out .vd-sub{text-wrap:balance}\n'); open(D + 'QualExam.dc.html', 'w').write(s)
print('ok', s.count('x'))
