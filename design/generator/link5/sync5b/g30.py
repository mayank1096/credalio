import re,json,sys
P='/home/user/credalio/design/canvas5b/project/'
SC='/tmp/claude-0/-home-user-credalio/5129fafc-9b09-5b10-ba39-f1d832483495/scratchpad/'
RA=open(SC+'racss.txt').read()+"\n.ra-dlg .ra-kv{align-self:stretch;margin:24px 0 0 0;padding:0;border:0;border-radius:0;border-top:1.5px solid #F0F2F8;border-bottom:1.5px solid #F0F2F8;text-align:left}\n.ra-dlg .ra-kv > div{align-items:center;padding:13px 0}\n.ra-di.gr{background:#E7F5EE;color:#0F6B45}\n@keyframes sheetUp{from{transform:translateY(40px);opacity:0}}\n.ra-dlg .ra-da:has(> :only-child) > .ds-btn{flex:1 1 auto}\n.ra-dlg > ul.ra-ch{list-style:none;padding:0;display:flex;flex-direction:column;gap:0;border-top:1.5px solid #F0F2F8}\n.ra-ch li{display:flex;gap:12px;align-items:flex-start;padding:13px 0;border-bottom:1.5px solid #F0F2F8;font-size:14px;line-height:1.5;color:#3A4566}\n.ra-ch li b{display:block;color:#0B1433;font-weight:600}\n.ra-ch li::before{content:'';flex:none;width:8px;height:8px;margin-top:7px;border-radius:50%;background:#1652F0}\n"
ARW='<span class="ob-arrow"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"></path><path d="m13 6 6 6-6 6"></path></svg></span>'
I_ARW='<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"></path><path d="m13 6 6 6-6 6"></path></svg>'
I_OK='<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"></path></svg>'
I_DOC='<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"></path><path d="M14 3v5h5M9 13h6M9 17h4"></path></svg>'
def addcss(s):
    return s.replace('</style>',RA+'\n</style>',1)
def dlg(back,icon,tone,title,p,body,acts):
    return f'<a class="ra-scrim" href="{back}" aria-label="Close"></a><div class="ra-dlg" role="dialog" aria-modal="true" aria-label="{title}"><span class="ra-di {tone}">{icon}</span><h2>{title}</h2><p>{p}</p>{body}<div class="ra-da">{acts}</div></div>'
def kv(rows): return '<dl class="ra-kv">'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in rows)+'</dl>'
def btn(h,t): return f'<a class="ds-btn sm2" href="{h}"><span>{t}</span>{ARW}</a>'
def gh(h,t): return f'<a class="ds-ghost sm" href="{h}">{t}</a>'
FOOT='<footer class="v-foot">'
# Earnings
f=P+'Earnings.dc.html';s=open(f).read()
assert s.count('<a class="ds-btn" href="#"><span>Pay out now')==1
s=s.replace('<a class="ds-btn" href="#"><span>Pay out now','<a class="ds-btn" href="EAR-001b-PayOut.dc.html"><span>Pay out now')
E1='EAR-001-Earnings.dc.html'
pay=dlg(E1,I_ARW,'cb','Pay out ₦184,500 now?','It goes to your bank today instead of on 1 Dec.',kv([('Amount','₦184,500'),('To','GTBank ••4417'),('Arrives','Within 1 working day'),('Fee','None')]),gh(E1,'Not now')+btn('EAR-001c-PaidOut.dc.html','Pay out'))
done=dlg(E1,I_OK,'gr','Payout on its way','₦184,500 is going to GTBank ••4417. It should arrive within 1 working day.',kv([('Reference','PAY-2026-1129'),('Sent','28 Nov 2026')]),btn(E1,'Done'))
i=s.index(FOOT,s.index('<main'))
s=s[:i]+f'<sc-if value="{{{{s_pay}}}}" hint-placeholder-val="{{{{ false }}}}">{pay}</sc-if><sc-if value="{{{{s_paid}}}}" hint-placeholder-val="{{{{ false }}}}">{done}</sc-if>\n'+s[i:]
s=s.replace('var KS = ["x"];','var KS = ["x", "pay", "paid"];')
s=addcss(s);open(f,'w').write(s)
# Support
f=P+'Support.dc.html';s=open(f).read()
a='<div class="ws-da"><a class="ds-btn sm2" href="#"><span>Send message'
assert s.count(a)==1;s=s.replace(a,'<div class="ws-da"><a class="ds-btn sm2" href="HLP-001b-Sent.dc.html"><span>Send message')
s=s.replace('href="LEG-001-Terms.dc.html"><span>Review changes','href="LEG-001b-Privacy.dc.html"><span>Review changes')
# privacy row: Read link + accepted variant
old='<span class="ds-tag amber">Changed since you accepted</span><a class="ds-ghost xs" href="#">Read</a>'
assert s.count(old)==1
s=s.replace(old,'<sc-if value="{{pvNew}}" hint-placeholder-val="{{ true }}"><span class="ds-tag amber">Changed since you accepted</span></sc-if><sc-if value="{{pvAcc}}" hint-placeholder-val="{{ false }}"><span class="ds-tag green">Accepted 28 Nov 2026</span></sc-if><a class="ds-ghost xs" href="LEG-001b-Privacy.dc.html">Read</a>')
# banner only when new
m=re.search(r'<div class="ws-ban am pf-ban ob-in2">.*?Review changes</span>.*?</a></div>',s,re.S)
s=s[:m.start()]+'<sc-if value="{{pvNew}}" hint-placeholder-val="{{ true }}">'+m.group(0)+'</sc-if>'+s[m.end():]
# icon tone of the privacy row
s=s.replace('<li><span class="vd-ic am">','<li><span class="vd-ic {{pvIc}}">',1)
L1='LEG-001-Terms.dc.html'
sent=dlg('HLP-001-HelpSupport.dc.html',I_OK,'gr','Message sent','We’ll reply by email within 2 working days.',kv([('Reference','HLP-20431'),('Reply to','a•••@ononuju.com')]),btn('HLP-001-HelpSupport.dc.html','Done'))
doc=dlg(L1,I_DOC,'cb','What changed in the Privacy notice','Version 2.0, effective 1 Sep 2026.','<ul class="ra-ch"><li><span><b>Nova conversations</b>Kept for 90 days, then deleted. Never used to score you.</span></li><li><span><b>Verification page</b>Shows your name, rank and active roles only.</span></li><li><span><b>Payment processors</b>Named in full, with where your bank details are held.</span></li></ul>',gh(L1,'Later')+btn('LEG-001c-Accepted.dc.html','Accept'))
i=s.index(FOOT,s.index('<main'))
s=s[:i]+f'<sc-if value="{{{{s_sent}}}}" hint-placeholder-val="{{{{ false }}}}">{sent}</sc-if><sc-if value="{{{{s_doc}}}}" hint-placeholder-val="{{{{ false }}}}">{doc}</sc-if>\n'+s[i:]
s=s.replace('var KS = ["help", "terms"];','var KS = ["help", "terms", "sent", "doc", "acc"];')
s=s.replace("v.tone = {}[s] || 'cb'; v.rootCls = '';","v.tone = {}[s] || 'cb'; v.rootCls = '';\n    if (s === 'sent') v.s_help = true;\n    if (s === 'doc' || s === 'acc') v.s_terms = true;\n    v.pvAcc = s === 'acc'; v.pvNew = !v.pvAcc; v.pvIc = v.pvAcc ? 'cb' : 'am';",1)
s=addcss(s);open(f,'w').write(s)
print('ok')
