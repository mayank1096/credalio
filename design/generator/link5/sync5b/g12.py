"""5B sync, batch 5 review fixes (profile, settings, assistant, support, earnings): stacked terms banner on mobile, unaffordable pack never shown selected, balance folded into the receipt card, right-aligned last headers, one swipeable tab row on mobile, form spacing, wider course titles."""
import re
D = '/home/user/credalio/design/canvas5b/project/'
def css(s, add):
    if add in s: return s
    return s.replace('</style>\n</helmet>', add + '</style>\n</helmet>', 1)
TH = '.ra-tb thead th:last-child{text-align:right}\n.id-out .vd-sub{text-wrap:balance}\n'
TABS = ('@media (max-width: 960px){.vt-tb{flex-wrap:nowrap !important;overflow-x:auto !important;scrollbar-width:none;margin-right:-16px;padding-right:16px}.vt-tb a{flex-shrink:0;white-space:nowrap}}\n')
FORM = '.ws-fl2 + .ws-fl2{margin-top:16px}\n.vp-dl{margin-top:12px}\n'
for f in ('Profile', 'Settings', 'Assistant', 'Support', 'Earnings'):
    s = open(D + f + '.dc.html').read()
    s = css(s, TH)
    if f in ('Profile', 'Settings'): s = css(s, TABS)
    if f in ('Profile', 'Support'): s = css(s, FORM)
    if f == 'Support':
        s = css(s, '@media (max-width: 760px){.ws-ban:has(.ds-btn){flex-wrap:wrap}.ws-ban > span:not(.ra-bi){flex:1 1 calc(100% - 40px)}.ws-ban .ds-btn{flex:1 0 100%;justify-content:space-between}.ws-ban:has(.ds-btn) .ra-bi{display:none}}\n')
    if f == 'Assistant':
        s = css(s, '.ya-cs{grid-template-columns:minmax(0,1fr) 180px auto 18px}\n@media (max-width: 1180px){.ya-cs{grid-template-columns:minmax(0,1fr) 150px auto 18px}}\n@media (max-width: 960px){.ya-cs{grid-template-columns:minmax(0,1fr) 18px}}\n'
                   '.ya-need{display:block;margin-top:10px;font-style:normal;font-size:12.5px;font-weight:500;color:#8A5A08}\n')
        # not enough credits: keep Standard selected, Large shows what is missing
        a = s.find('Not enough Credits for the Large pack.'); b = s.find('</sc-if>', a); blk = s[a:b]
        blk2 = blk.replace('<span class="ya-p" role="radio" aria-checked="false" tabindex="0"><em>Most used</em><b>Standard</b>',
                           '<span class="ya-p on" role="radio" aria-checked="true" tabindex="0"><em>Most used</em><b>Standard</b>', 1)
        m = re.search(r'<i class="ya-sel">(<svg.*?</svg>)Selected</i>', blk2, flags=re.S)
        if m and 'ya-need' not in blk:
            sel = m.group(0)
            blk2 = blk2.replace('<span class="ya-p on dis" role="radio" aria-checked="true" tabindex="0">', '<span class="ya-p dis" role="radio" aria-checked="false" aria-disabled="true" tabindex="-1">', 1)
            blk2 = blk2.replace(sel, '<i class="ya-need">Needs 30 more Credits</i>', 1)
            blk2 = re.sub(r'(<b>Standard</b><span>.*?</span><small><i class="cr-c" aria-hidden="true">C</i>50 Credits</small>)', lambda mm: mm.group(1) + sel, blk2, count=1, flags=re.S)
            blk2 = re.sub(r'<span class="ds-btn sm2 ev-dis" aria-disabled="true"><span>Continue</span></span>',
                          '<a class="ds-btn sm2" href="YA-06-Review.dc.html"><span>Continue</span><span class="ob-arrow"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"></path><path d="m13 6 6 6-6 6"></path></svg></span></a>', blk2, count=1)
            s = s[:a] + blk2 + s[b:]
        # purchase complete: balance becomes the first row of the one card
        s = re.sub(r'<div class="ya-cbal"><span class="vd-k">Personal balance</span><span class="ya-c lg">(.*?)</div><dl class="ra-kv">',
                   lambda mm: '<dl class="ra-kv"><div><dt>Personal balance</dt><dd><span class="ya-c">' + mm.group(1).rsplit('</span>', 0)[0] + '</dd></div>', s, count=1, flags=re.S)
    open(D + f + '.dc.html', 'w').write(s)
s = open(D + 'Assistant.dc.html').read()
print('cbal left', s.count('class="ya-cbal"'), 'need', s.count('ya-need">Needs'), 'dis-continue', s.count('ev-dis" aria-disabled="true"><span>Continue'))
