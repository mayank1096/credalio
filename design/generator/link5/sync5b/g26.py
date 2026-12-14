"""5B YA-05 / YA-08 choose a pack: same centred column as the review step, packs as full-width option rows,
a Credit Wallet bar that shows what the selected pack spends, one footer row (note + Continue)."""
import re
P = '/home/user/credalio/design/canvas5b/project/Assistant.dc.html'
s = open(P).read()

CSS = '''.ya-sb{margin:6px 0 0 0;font-size:15px;line-height:1.5;color:#3A4566}
.ya-sb .tip{vertical-align:-3px;margin-left:4px}
.ya-ps{gap:0 !important;padding:8px 24px 20px 24px !important}
.ya-ps .ws-ban{margin:16px 0 4px 0;border:1.5px solid #F4D98E;border-radius:14px}
.ya-pl{display:flex;flex-direction:column;gap:10px;padding:16px 0 20px 0}
.ya-po.ds-opt{align-items:center;gap:14px;padding:14px 18px}
.ya-po .vo-cbx{border-radius:50%;background:#FFFFFF;border-color:#CBD3E6}
.ya-po.on .vo-cbx{background:#1652F0;border-color:#1652F0}
.ya-po .vo-cbx svg{display:none}
.ya-po.on .vo-cbx svg{display:block}
.ya-pn{flex:1;min-width:0;display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.ya-pn > b{font-size:15px;font-weight:600}
.ya-pn small{font-size:12.5px;font-weight:500;color:#8A5A08}
.ya-po .ya-c{padding:4px 12px 4px 6px}
.ya-pr{min-width:104px;display:inline-flex;align-items:center;justify-content:flex-end;font-size:15px;font-weight:600;font-variant-numeric:tabular-nums}
.ya-pr .cr-c{margin-right:5px;vertical-align:-2px}
.ya-po.dis{cursor:not-allowed;background:#FAFBFD}
.ya-po.dis .ya-c,.ya-po.dis .ya-pr,.ya-po.dis .ya-pn > b{opacity:.5}
.ya-wl{display:flex;flex-direction:column;gap:10px;padding:18px 0;border-top:1.5px solid #F0F2F8}
.ya-wh{display:flex;align-items:center;justify-content:space-between;gap:12px;font-size:14px;color:#3A4566}
.ya-wh > span{display:inline-flex;align-items:center;gap:4px;flex-wrap:wrap}
.ya-wh b{display:inline-flex;align-items:center;color:#0B1433;font-weight:600;font-variant-numeric:tabular-nums}
.ya-wh .cr-c{margin-right:5px;vertical-align:-3px}
.ya-wb{display:flex;height:8px;border-radius:8px;background:#EEF1F7;overflow:hidden;gap:2px}
.ya-wb i{display:block;height:100%;border-radius:8px;background:#1652F0}
.ya-wb u{display:block;height:100%;border-radius:8px;background:repeating-linear-gradient(135deg,#C9D7FB 0 4px,#EAF0FF 4px 8px)}
.ya-wk{display:flex;gap:18px;font-size:12.5px;color:#5B6582}
.ya-wk span{display:inline-flex;align-items:center;gap:6px}
.ya-wk span::before{content:'';width:10px;height:10px;border-radius:50%;background:#1652F0}
.ya-wk span + span::before{background:repeating-linear-gradient(135deg,#C9D7FB 0 3px,#EAF0FF 3px 6px);box-shadow:inset 0 0 0 1px #C9D7FB}
.ya-pa{display:flex;align-items:center;justify-content:space-between;gap:16px;padding-top:18px;border-top:1.5px solid #F0F2F8}
.ya-pa > small{font-size:13px;color:#5B6582}
@media (max-width: 760px){.ya-ps{padding:4px 16px 16px 16px !important}.ya-po.ds-opt{display:grid;grid-template-columns:24px minmax(0,1fr) auto;grid-template-areas:"c n p" "c k p";column-gap:12px;row-gap:6px;padding:12px 14px}.ya-po .vo-cbx{grid-area:c}.ya-pn{grid-area:n}.ya-po .ya-c{grid-area:k;justify-self:start}.ya-po .ya-pr{grid-area:p}.ya-wh{flex-direction:column;align-items:flex-start;gap:4px}.ya-pr{min-width:0;font-size:14px}.ya-po .ya-c b{font-size:14px}.ya-wh{font-size:13px}.ya-pa{display:none}}
'''

CHK = '<svg class="ck" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"></path></svg>'
TIP = re.search(r'<span class="tip" tabindex="0" aria-label="More info"><svg.*?</svg>', s, re.S).group(0)
ARROW = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"></path><path d="m13 6 6 6-6 6"></path></svg>'


def coin(blk, i):
    m = re.findall(r'<svg width="22" height="22" viewBox="0 0 64 64".*?</svg>', blk, re.S)
    return m[i].replace('width="22" height="22"', 'width="18" height="18"')


def build(blk, short):
    back = re.search(r'<a class="mv-back ob-in" href="YA-01-Home.dc.html">.*?</a>', blk, re.S).group(0)
    ban = ''
    if short:
        ban = re.search(r'<div class="ws-ban am pf-ban ob-in2">.*?</div>', blk, re.S).group(0).replace(' pf-ban ob-in2', '')
        ban = ban.replace('<a class="ds-ghost xs" href="#">Add Credits</a>', '<a class="ds-link sm" href="#">Add Credits</a>')
    packs = [('Small', '250', '25', '', False), ('Standard', '600', '50', '<span class="ds-tag line">Most used</span>', True),
             ('Large', '1,500', '110', '<small>Needs 30 more Credits</small>' if short else '', False)]
    rows = ''
    for i, (n, c, cr, extra, on) in enumerate(packs):
        dis = short and n == 'Large'
        cls = 'ds-opt ya-po' + (' on' if on else '') + (' dis' if dis else '')
        attrs = 'role="radio" aria-checked="%s"' % ('true' if on else 'false') + (' aria-disabled="true" tabindex="-1"' if dis else ' tabindex="0"')
        rows += '<span class="%s" %s><span class="vo-cbx">%s</span><span class="ya-pn"><b>%s</b>%s</span><span class="ya-c">%s<b>%s</b><small>Creio</small></span><b class="ya-pr"><i class="cr-c" aria-hidden="true">C</i>%s Credits</b></span>' % (cls, attrs, CHK, n, extra, coin(blk, i), c, cr)
    wallet = ('<div class="ya-wl"><div class="ya-wh"><span>Credit Wallet</span><span><b><i class="cr-c" aria-hidden="true">C</i>80</b> now · <b>30 Credits</b> after this pack</span></div>'
              '<span class="ya-wb" aria-hidden="true"><i style="width: 37.5%"></i><u style="width: 62.5%"></u></span>'
              '<div class="ya-wk"><span>30 Credits left</span><span>50 Credits for this pack</span></div></div>')
    foot = '<div class="ya-pa"><small>Nothing is charged until you confirm on the next step.</small><a class="ds-btn sm2" href="YA-06-Review.dc.html"><span>Continue</span><span class="ob-arrow">%s</span></a></div>' % ARROW
    mob = '<div class="as-mb ya-mb"><a class="ds-btn" href="YA-06-Review.dc.html"><span>Continue</span><span class="ob-arrow">%s</span></a></div>' % ARROW
    head = ('<div class="ob-in"><span class="vd-k">Optional top-up</span><h1 class="vd-h1">Choose a Creio pack</h1>'
            '<p class="ya-sb">Extra Nova help, paid from your Credit Wallet.%s<span class="tip-b" role="tooltip">Optional. You can complete every assigned review without Nova, and buying never affects your scores, eligibility or what you can see.</span></span></p></div>' % TIP)
    return (back + '<div class="ya-rv">' + head + '<section class="ds-card vd-card ya-rs ya-ps ob-in2">' + ban +
            '<div class="ya-pl" role="radiogroup" aria-label="Creio packs">' + rows + '</div>' + wallet + foot + '</section>' + mob + '</div>')


for key, short in (('s_pack', False), ('s_short', True)):
    m = re.search(r'(<sc-if value="\{\{%s\}\}" hint-placeholder-val="\{\{ false \}\}">)(.*?)(</sc-if>)' % key, s, re.S)
    if 'ya-pl' in m.group(2):
        continue
    s = s[:m.start(2)] + build(m.group(2), short) + s[m.end(2):]

if CSS.strip() not in s:
    i = s.find('</style>')
    s = s[:i] + CSS.strip() + '\n' + s[i:]
s = s.replace('<span><b>Not enough Credits for the Large pack.</b> Add Credits in your Credit Wallet, or choose a smaller pack.</span>', '<span><b>Not enough Credits for Large.</b> Add Credits or pick a smaller pack.</span>')
open(P, 'w').write(s)
print('pl', s.count('class="ya-pl"'), 'old', s.count('class="ya-pk'))
