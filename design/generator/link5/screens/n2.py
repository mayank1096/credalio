# Missing 5B lesson items: 1.1 video, 2.1 reading, 2.2 video, for Workspace (WS-32/33/34) and Practice (PC-19/20/21). Run from canvas5b/project.
import re, json
def blk(s,v):
    a=s.find('<sc-if value="{{%s}}"'%v); b=s.find('</sc-if>',a)+8; return a,b,s[a:b]
ITEMS=['1.1 What is a business cost?','1.2 Fixed vs variable costs','1.3 Tracking expenses','Quiz 1 · 5 questions','2.1 Cash in vs cash out','2.2 Forecasting three months']
TR=[('00:12','A business cost is any money that leaves the business so it can keep trading.'),('00:31','Some costs are obvious, like rent. Others hide in small payments: card fees, software, delivery.'),('00:52','In this lesson we’ll follow a small café through its first month and list every cost it pays.'),('01:14','By the end you’ll have one simple question to ask of any payment: did this help the business run?'),('01:36','If the answer is yes, it’s a business cost, and it belongs in your records.')]
TR2=[('09:48','So the forecast starts with what you already know: your opening balance on the first of April.'),('10:06','Add the cash you expect to come in each month, then take away everything you expect to pay out.'),('10:27','June is the tight month. The closing balance drops to $1,180, below the buffer we set.'),('10:45','That’s the point of a forecast: you see the gap in April, while you still have time to act.'),('11:02','You could delay the equipment purchase, ask for a deposit on large orders, or talk to the bank early.')]
def ctl(t,pct):
    return lambda m: re.sub(r'<span class="vl-t">.*?</span>','<span class="vl-t">%s</span>'%t,m,1).replace('width: 30%%','width: %d%%'%pct).replace('left: 30%%','left: %d%%'%pct)
def make(s,P,B):
    # P: prefix 'w'/'p'; B: board map
    _,_,V=blk(s,P+'_video'); _,_,R=blk(s,P+'_reading')
    done=re.search(r'<a class="ws-it d" href="[^"]*"><i class="ws-st">(<svg(?:(?!</svg>).)*</svg>)</i>',V,re.S).group(1)
    def tree(t,cur,ndone,lp,pct):
        for i,lab in enumerate(ITEMS):
            cls='c' if i==cur else ('d' if i<ndone else '')
            t=re.sub(r'<a class="ws-it [^"]*" href="[^"]*"( aria-current="true")?><i class="ws-st">(?:<svg(?:(?!</svg>).)*</svg>)?</i><span class="ws-itx"><b>%s</b>'%re.escape(lab),
              lambda m:'<a class="ws-it %s" href="%s"%s><i class="ws-st">%s</i><span class="ws-itx"><b>%s</b>'%(cls,B[i]+'.dc.html',' aria-current="true"' if i==cur else '',done if cls=='d' else '',lab),t,1,flags=re.S)
        t=re.sub(r'<div class="ws-lp"><b>[^<]*</b>','<div class="ws-lp"><b>%s</b>'%lp,t,1)
        return re.sub(r'<div class="ws-bar"><i style="width: \d+%"></i>','<div class="ws-bar"><i style="width: %d%%"></i>'%pct,t,1)
    def head(t,k,h1,lo,lot):
        t=re.sub(r'(<div class="ws-ch2"><div><span class="vd-k">)[^<]*(</span><h1 class="ws-h1">)[^<]*',r'\g<1>%s\g<2>%s'%(k,h1),t,1)
        return re.sub(r'<p class="ws-lo"><span class="ds-tag line">[^<]*</span>[^<]*</p>','<p class="ws-lo"><span class="ds-tag line">%s</span>%s</p>'%(lo,lot),t,1)
    def slide(t,title,rows):
        lis=''.join('<li class="%s"><i>%s</i><b>%s</b></li>'%(c,a,b) for c,a,b in rows)
        return re.sub(r'<div class="ws-slide"><span>[^<]*</span><ul>.*?</ul></div>','<div class="ws-slide"><span>%s</span><ul>%s</ul></div>'%(title,lis),t,1,flags=re.S)
    def trans(t,rows,n):
        ps=''.join('<p class="%s"><span>%s</span>%s</p>'%('n' if i==n else '',a,b) for i,(a,b) in enumerate(rows))
        return re.sub(r'<div class="vo-trl">.*?</div>','<div class="vo-trl">%s</div>'%ps,t,1,flags=re.S)
    def res(t,rows):
        lis=re.search(r'<section class="ds-card ws-res">.*?<ul>(<li>.*?</li>)',t,re.S).group(1)
        ic=re.search(r'<span class="vd-ic cb">(<svg.*?</svg>)</span>',lis,re.S).group(1)
        new=''.join('<li><span class="vd-ic cb">%s</span><div><b>%s</b><small>%s</small></div></li>'%(ic,a,b) for a,b in rows)
        return re.sub(r'(<section class="ds-card ws-res">.*?<ul>).*?(</ul>)',lambda m:m.group(1)+new+m.group(2),t,1,flags=re.S)
    def gate(t,prev,gs,nxt,nlab='Next item'):
        g=re.search(r'<div class="ws-gate">.*?</a></div>',t,re.S).group(0)
        ps=re.search(r'<a class="ws-nv" href="[^"]*">(<svg.*?</svg>)<span>',g,re.S).group(1)
        ns=re.search(r'<a class="ws-nv nx" href="[^"]*"><span>[^<]*</span>(<svg.*?</svg>)</a>',g,re.S).group(1)
        gi=re.search(r'<div class="ws-gs">(<svg.*?</svg>)',g,re.S).group(1)
        mr=re.search(r'<span class="ds-ghost sm ws-mr dis".*?</span>',g,re.S).group(0)
        pv=('<a class="ws-nv" href="%s.dc.html">%s<span>Previous item</span></a>'%(prev,ps)) if prev else '<span class="ws-nv dis" aria-disabled="true">%s<span>Previous item</span></span>'%ps
        ng='<div class="ws-gate">%s<div class="ws-gs">%s<span>%s</span></div>%s<a class="ws-nv nx" href="%s.dc.html"><span>%s</span>%s</a></div>'%(pv,gi,gs,mr,nxt,nlab,ns)
        return t.replace(g,ng)
    out=''
    # 1.1 video
    t=V.replace('{{%s_video}}'%P,'{{%s_v11}}'%P).replace('hint-placeholder-val="{{ true }}"','hint-placeholder-val="{{ false }}"')
    t=tree(t,0,0,'0 of 6',0); t=head(t,'Chapter 1 · Lesson 1.1 · Video · 9:40','What is a business cost?','LO1','Distinguish fixed and variable business costs.')
    t=slide(t,'A café’s first month · costs',[('','Coffee beans','$620'),('','Rent','$900'),('','Card-payment fees','$85'),('t','Total','$1,605')])
    t=re.sub(r'<span class="vl-t">[^<]*</span>','<span class="vl-t">00:00 / 09:40</span>',t,1).replace('<i style="width: 30%"></i><b style="left: 30%"></b>','<i style="width: 0%"></i><b style="left: 0%"></b>')
    t=trans(t,TR,-1); t=res(t,[('Cost categories cheat sheet.pdf','View only · 180 KB'),('Worked example · a café’s first month','In the video at 05:10')])
    t=gate(t,None,'Not started · 90% needed',B[1]); out+=t
    # 2.1 reading (single page)
    t=R.replace('{{%s_reading}}'%P,'{{%s_r21}}'%P).replace('hint-placeholder-val="{{ true }}"','hint-placeholder-val="{{ false }}"')
    t=tree(t,4,4,'4 of 6',67); t=head(t,'Chapter 2 · Lesson 2.1 · Reading · 5 min read','Cash in vs cash out','LO3','Explain why a profitable business can still run short of cash.')
    art=('<article class="ws-doc"><span class="vd-k">Reading · 640 words · one page</span><h2>Cash in vs cash out</h2>'
      '<p>Profit tells you whether your business earns more than it spends over a period. <b>Cash flow</b> tells you whether there is money in the bank on the day a bill is due. The two often move at different speeds.</p>'
      '<p>A customer who pays on 30-day terms has given you profit today and cash next month. Meanwhile your rent, wages and suppliers still expect to be paid this month.</p>'
      '<h3>Where the gap comes from</h3><p>Most cash gaps come from timing, not from losing money: customers who pay late, stock bought before it sells, and yearly bills like insurance that land in one month.</p>'
      '<table class="ws-tbl"><thead><tr><th>Month</th><th>Cash in</th><th>Cash out</th><th>Closing balance</th></tr></thead><tbody><tr><td>January</td><td>$6,200</td><td>$5,400</td><td>$2,800</td></tr><tr><td>February</td><td>$4,100</td><td>$5,900</td><td>$1,000</td></tr><tr><td>March</td><td>$7,300</td><td>$5,600</td><td>$2,700</td></tr></tbody></table>'
      '<p><mark class="ws-hl">February made a profit on paper, so the business never had a cash problem.</mark></p>'
      '<div class="ws-key"><span class="vd-k">Key takeaway</span><p>Track when money actually moves, not just whether you’ve earned it. A short monthly cash table shows the tight months before they arrive.</p></div></article>')
    t=re.sub(r'<article class="ws-doc">.*?</article>',lambda m:art,t,1,flags=re.S)
    t=gate(t,B[3],'Read to the end to mark it reviewed',B[5]); out+=t
    # 2.2 video
    t=V.replace('{{%s_video}}'%P,'{{%s_v22}}'%P).replace('hint-placeholder-val="{{ true }}"','hint-placeholder-val="{{ false }}"')
    t=tree(t,5,5,'5 of 6',83); t=head(t,'Chapter 2 · Lesson 2.2 · Video · 12:05','Forecasting three months ahead','LO4','Build a simple three-month cash-flow forecast.')
    t=slide(t,'Cash-flow forecast · April to June',[('','April closing','$3,200'),('','May closing','$2,450'),('hl','June closing','$1,180'),('t','Buffer to keep','$1,500')])
    t=re.sub(r'<span class="vl-t">[^<]*</span>','<span class="vl-t">10:30 / 12:05</span>',t,1).replace('<i style="width: 30%"></i><b style="left: 30%"></b>','<i style="width: 87%"></i><b style="left: 87%"></b>')
    t=trans(t,TR2,2); t=res(t,[('Three-month forecast template.xlsx','View only · 31 KB'),('Worked example · the June gap','In the video at 10:27')])
    t=gate(t,B[4],'87% watched · 90% needed',B[6],'Review summary'); out+=t
    a,b,_=blk(s,P+'_reading')
    if '{{%s_v11}}'%P not in s: s=s[:a]+out+s[a:]
    # wire tree items + gate links in every variant
    for i,lab in enumerate(ITEMS):
        s=re.sub(r'(<a class="ws-it [^"]*" )href="#"(( aria-current="true")?><i class="ws-st">(?:<svg(?:(?!</svg>).)*</svg>)?</i><span class="ws-itx"><b>%s</b>)'%re.escape(lab),r'\1href="%s.dc.html"\2'%B[i],s,flags=re.S)
    a,b,t=blk(s,P+'_reading'); s=s[:a]+t.replace('<a class="ws-nv" href="#">','<a class="ws-nv" href="%s.dc.html">'%B[0],1)+s[b:]
    for st in ('quiz','marked','av'):
        if '{{%s_%s}}'%(P,st) in s:
            a,b,t=blk(s,P+'_'+st); s=s[:a]+re.sub(r'<a class="ws-nv nx" href="#">','<a class="ws-nv nx" href="%s.dc.html">'%B[4],t)+s[b:]
    arr='WK' if P=='w' else 'PK'
    s=re.sub(r'(var %s = \[)'%arr,r'\1"v11", "r21", "v22", ',s,1) if '"v11"' not in s else s
    s=re.sub(r'(MP = \{)',r'\1"v11": "c", "r21": "c", "v22": "c", ',s,1) if '"v11": "c"' not in s else s
    if '.ws-nv.dis' not in s: s=s.replace('</style>','.ws-nv.dis{opacity:.4;pointer-events:none}\n</style>',1)
    return s
WB=['WS-32-Video11','WS-02-Reading','WS-01-Video','WS-03-Assessment','WS-33-Reading21','WS-34-Video22','WS-11-Summary']
PB=['PC-19-Video11','PC-03-Reading','PC-02-Video','PC-04-Assessment','PC-20-Reading21','PC-21-Video22','PC-10-Summary']
for f,P,B in (('Workspace.dc.html','w',WB),('Practice.dc.html','p',PB)):
    o=make(open(f).read(),P,B); open(f,'w').write(o)
c=json.load(open('canvas.json'))
def board(name,src,prop,val,title,mob,x,y,tplname):
    tpl=open(tplname+('-Mobile' if mob else '')+'.dc.html').read()
    old=re.search(r'<title>(.*?)</title>',tpl).group(1)
    t=tpl.replace(old,title+(' · Mobile' if mob else ' · Desktop'))
    t=re.sub(r'<dc-import name="\w+" \w+="\w+"','<dc-import name="%s" %s="%s"'%(src,prop,val),t,1)
    open(name+'.dc.html','w').write(t)
    ob=c['boards'][tplname+('-Mobile' if mob else '')+'.dc.html']
    nb=dict(ob); nb.update(x=x,y=y,title=title+(' · Mobile' if mob else ' · Desktop'))
    c['boards'][name+'.dc.html']=nb
    if name+'.dc.html' not in c['order']:
        prev=[k for k in c['order'] if c['boards'][k]['y']==y and c['boards'][k]['x']<x]
        c['order'].insert(max(c['order'].index(k) for k in prev)+1,name+'.dc.html')
for (nm,v,ti),x in zip([('WS-32-Video11','v11','Workspace · lesson 1.1 video'),('WS-33-Reading21','r21','Workspace · lesson 2.1 reading'),('WS-34-Video22','v22','Workspace · lesson 2.2 video, last item')],(10750,12900,15050)):
    board(nm,'Workspace','w',v,ti,0,x,140,'WS-01-Video'); board(nm+'-Mobile','Workspace','w',v,ti,1,x+1520,140,'WS-01-Video')
for (nm,v,ti),x in zip([('PC-19-Video11','v11','Practice · lesson 1.1 video'),('PC-20-Reading21','r21','Practice · lesson 2.1 reading'),('PC-21-Video22','v22','Practice · lesson 2.2 video, last item')],(12900,15050,17200)):
    board(nm,'Practice','p',v,ti,0,x,25104,'PC-02-Video'); board(nm+'-Mobile','Practice','p',v,ti,1,x+1520,25104,'PC-02-Video')
json.dump(c,open('canvas.json','w'),indent=1,ensure_ascii=False)
