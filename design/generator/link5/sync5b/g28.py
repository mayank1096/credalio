"""5B YA-12 new validator: one compact 'Your Creio' card (two rows, text left, value right) and a three-step path."""
import re
P = '/home/user/credalio/design/canvas5b/project/Assistant.dc.html'
s = open(P).read()
m = re.search(r'(<sc-if value="\{\{s_new\}\}".*?)(<div class="ya-g ob-in3">.*?</section></div>)(</sc-if>)', s, re.S)
if m and 'ya-nw' not in m.group(2):
    coin = re.search(r'<svg width="18" height="18" viewBox="0 0 64 64".*?</svg>', m.group(2), re.S).group(0)
    new = ('<section class="ds-card vd-card ya-nw ob-in3"><div class="vd-ch"><h3>Your Creio</h3></div><ul class="ya-nr">'
           '<li><div><b>Personal</b><small>Starter gift · used only with your consent</small></div><span class="ya-c">%s<b>200</b><small>Creio</small></span></li>'
           '<li><div><b>Free case Creio</b><small>Arrives with each assignment you accept</small></div><span class="ds-tag">None yet</span></li></ul>'
           '<ol class="ya-st" aria-label="How case Creio works"><li class="c"><i>1</i><span>Accept an assignment</span></li><li><i>2</i><span>Its case Creio arrives</span></li><li><i>3</i><span>Ask Nova while you review</span></li></ol></section>') % coin
    s = s[:m.start(2)] + new + s[m.end(2):]
CSS = '''.ya-nw{display:flex;flex-direction:column}
.ya-nr{list-style:none;margin:0;padding:0}
.ya-nr li{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:14px 0}
.ya-nr li + li{border-top:1.5px solid #F0F2F8}
.ya-nr li > div{display:flex;flex-direction:column;gap:2px;min-width:0}
.ya-nr li > div b{font-size:15px;font-weight:600}
.ya-nr li > div small{font-size:13px;color:#5B6582}
.ya-nr .ya-c{flex-shrink:0}
.ya-st{list-style:none;margin:8px 0 0 0;padding:18px 0 0 0;border-top:1.5px solid #F0F2F8;display:flex}
.ya-st li{position:relative;flex:1;display:flex;align-items:center;gap:10px;font-size:13.5px;color:#5B6582}
.ya-st li + li::before{content:'';position:absolute;left:-12px;top:13px;width:12px;height:2px;background:#E6EAF3}
.ya-st li i{flex-shrink:0;width:28px;height:28px;border-radius:50%;border:1.5px solid #CBD3E6;background:#FFFFFF;box-sizing:border-box;display:flex;align-items:center;justify-content:center;font-style:normal;font-size:12px;font-weight:600;color:#5B6582}
.ya-st li.c i{background:#1652F0;border-color:#1652F0;color:#FFFFFF;box-shadow:0 0 0 4px rgba(22,82,240,.14)}
.ya-st li.c{color:#0B1433;font-weight:500}
.ya-st li span{padding-right:12px}
@media (max-width: 760px){.ya-st{flex-direction:column;gap:14px}.ya-st li + li::before{left:13px;top:-14px;width:2px;height:14px}.ya-st li span{padding-right:0}}
'''
if '.ya-nw{' not in s:
    i = s.find('</style>')
    s = s[:i] + CSS + s[i:]
open(P, 'w').write(s)
print(s.count('ya-nw'))

# YA-11 consent dialog: flat summary rows, aligned unboxed checkbox, full-width buttons; YA-12 path connectors
s = open(P).read()
CSS2 = '''.ra-dlg .ra-kv{align-self:stretch;margin:24px 0 0 0;padding:0;border:0;border-radius:0;border-top:1.5px solid #F0F2F8;border-bottom:1.5px solid #F0F2F8;text-align:left}
.ra-dlg .ra-kv > div{align-items:center;padding:13px 0}
.ra-dlg .pf-cf{align-self:stretch;align-items:center;margin:0;padding:18px 0 4px 0;border:0;background:none;text-align:left}
.ra-dlg .pf-cf .vo-cbx{margin:0}
.ra-dlg .ra-da{flex-wrap:nowrap;margin-top:24px}
.ra-dlg .ra-da > *{flex:1;box-sizing:border-box;justify-content:center}
.ra-dlg .ra-da .ds-btn{justify-content:space-between}
.ya-st li + li::before{display:none}
.ya-st li:not(:last-child)::after{content:'';flex:1;height:2px;margin-right:16px;background:#E6EAF3}
.ya-st li.c:not(:last-child)::after{background:linear-gradient(90deg,#1652F0,#E6EAF3)}
.ya-st li span{padding-right:0}
@media (max-width: 760px){.ya-st li:not(:last-child)::after{display:none}.ya-st li + li::before{display:block}.ra-dlg .ra-da{flex-direction:column-reverse}.ra-dlg .ra-da > *{flex:none}}
'''
if '.ra-dlg .pf-cf{' not in s:
    i = s.find('</style>')
    s = s[:i] + CSS2 + s[i:]
open(P, 'w').write(s)
