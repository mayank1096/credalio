# Missing 5A screens: QU-08 decision, RA-Q17 (from review), RA-Q28. Run from canvas5a/project.
import re, json
SV='<svg width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>'
X=lambda n:SV%(n,n,'<path d="M6 6l12 12M18 6 6 18"></path>')
CK=lambda n:SV%(n,n,'<path d="m5 12.5 4.5 4.5L19 7.5"></path>')
CLK=lambda n:SV%(n,n,'<circle cx="12" cy="12" r="8.5"></circle><path d="M12 7.5V12l3 2"></path>')
TCK='<svg class="ck" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"></path></svg>'
def blk(s,v):
    a=s.find('<sc-if value="{{%s}}"'%v); b=s.find('</sc-if>',a)+8; return a,b,s[a:b]

# ---------- Qualifications q_declined ----------
q=open('Qualifications.dc.html').read()
_,_,R=blk(q,'q_restricted')
tip=re.search(r'<span class="tip" tabindex="0" aria-label="More info">(<svg.*?</svg>)',R).group(1)
arrow=re.search(r'<span class="ob-arrow">(<svg.*?</svg>)</span>',R).group(1)
head=R[R.find('<div class="vd-head'):R.find('<section')]
head=head.replace('class="on" href="#"><i class="vq-dot ok"></i>Educational','class="" href="#"><i class="vq-dot ok"></i>Educational').replace('aria-selected="true" class="" href="#"><i class="vq-dot ok"></i>Educational','aria-selected="false" class="" href="#"><i class="vq-dot ok"></i>Educational')
head=head.replace('<a role="tab" aria-selected="false" class="" href="#"><i class="vq-dot gy"></i>Subject Matter','<a role="tab" aria-selected="true" class="on" href="#"><i class="vq-dot gy"></i>Subject Matter')
def area(ok,b,sm,tag):
    ic='<span class="vd-ic %s">%s</span>'%('ok' if ok else 'am', CK(19) if ok else CLK(19))
    t='<span class="ds-tag green">%s%s</span>'%(TCK,tag) if ok else '<span class="ds-tag amber">%s</span>'%tag
    return '<li>%s<div><b>%s</b><small>%s</small></div>%s</li>'%(ic,b,sm,t)
D=('<sc-if value="{{q_declined}}" hint-placeholder-val="{{ false }}">'+head+
 '<section class="ds-card vd-focus vq-hero gy ob-in2"><div class="vq-hl"><div class="vq-emb gy">'+X(26)+'</div>'
 '<span class="ds-tag">Not approved</span><h2>Your application wasn’t approved this time</h2>'
 '<p class="vq-sub">Decided 23 Nov · reference <span class="nw">DEC-SMV-1123-0412</span><span class="tip" tabindex="0" aria-label="More info">'+tip+
 '<span class="tip-b" role="tooltip">Two senior validators checked your evidence against the published criteria for Data &amp; Analytics. You can ask us to explain any part of it.</span></span></p>'
 '<div class="vd-fa"><a class="ds-btn sm2" href="R-10-EvidenceList.dc.html"><span>Update my evidence</span><span class="ob-arrow">'+arrow+'</span></a>'
 '<a class="ds-ghost sm" href="SG-Top.dc.html">Ask about the decision</a></div></div>'
 '<div class="vq-hr"><ul class="vq-kv"><li><span class="vd-k">You can reapply from</span><b>23 Dec 2026</b></li>'
 '<li><span class="vd-k">What you keep</span><b>Your readiness answers and evidence</b></li>'
 '<li><span class="vd-k">Training</span><b>Opens once you’re approved</b></li></ul></div></section>'
 '<section class="ds-card vd-card ob-in3"><div class="vd-ch"><h3>How your evidence was assessed</h3><span class="vd-k">2 of 4 areas met</span></div><ul class="vq-setup">'+
 area(1,'Data analysis','Two recent projects with clear outcomes','Met')+
 area(0,'SQL and data modelling','Latest hands-on work is from 2021','Needs recent work')+
 area(1,'Business intelligence','Dashboard portfolio from 2025','Met')+
 area(0,'Data governance','Certificate expired in March 2024','Needs current proof')+
 '</ul></section>'
 '<section class="ds-card vq-facts2 ob-in4"><div><span class="vd-k">Role</span><b>Subject Matter Validator</b></div><div><span class="vd-k">Domain</span><b>Data &amp; Analytics</b></div><div><span class="vd-k">Applied</span><b>19 Nov 2026</b></div><div><span class="vd-k">Decided</span><b>23 Nov 2026</b></div><div><span class="vd-k">Reviewers</span><b>2 senior validators</b></div></section></sc-if>')
if 'q_declined' not in q:
    a,b,_=blk(q,'q_restricted'); q=q[:b]+D+q[b:]
    q=q.replace('"restricted": "gy"};','"restricted": "gy", "declined": "gy"};')
    q=q.replace("['pending', 'action', 'submitted', 'approved'].indexOf(q)","['pending', 'action', 'submitted', 'approved', 'declined'].indexOf(q)")
open('Qualifications.dc.html','w').write(q)

v=open('Validator.dc.html').read()
a,b,t=blk(v,'s_declined')
t2=t.replace('<a class="ds-btn sm2" href="#"><span>See the decision','<a class="ds-btn sm2" href="QU-08-Decision.dc.html"><span>See the decision')
v=v[:a]+t2+v[b:]; open('Validator.dc.html','w').write(v)

# ---------- Exam q17 / q28 ----------
e=open('Exam.dc.html').read()
_,_,T=blk(e,'x_ten')
Q={1:'RA-Q1-Single',2:'RA-Q2-Multiple',3:'RA-Q3-BestResponse',4:'RA-Q4-Ordering',5:'RA-Q5-Matching',6:'RA-Q6-Evidence',7:'RA-Q7-ScoreJudgement',8:'RA-Q8-ShortAnswer',9:'RA-Q9-Artefact',17:'RA-Q17-Unanswered',28:'RA-Q28-Single',29:'RA-S2-TenMinutes'}
def grid(cur,ans,hide):
    o=[]
    for n in range(1,31):
        c=['a'] if n in ans else []
        if n==3: c.append('f')
        if n==cur: c=['c']
        if n in hide: c.append('h')
        lab='Question %d'%n+(', flagged' if n==3 else (', answered' if n in ans and n!=cur else ''))
        o.append('<a class="ra-n %s" href="%s" aria-label="%s">%d%s</a>'%(' '.join(c),(Q[n]+'.dc.html') if n in Q and n!=cur else '#',lab,n,'<i></i>' if n==3 else ''))
    return '<div class="ra-grid">'+''.join(o)+'</div>'
def opts(xs):
    return ''.join('<span class="ds-opt" role="radio" aria-checked="false" tabindex="0"><b class="vl-l">%s</b><span>%s</span></span>'%(l,x) for l,x in zip('ABCD',xs))
def make(key,n,stem,os,ans,hide,foot,small,pct):
    t=T.replace('{{x_ten}}','{{x_%s}}'%key)
    t=re.sub(r'<div class="ra-ban am ob-in">.*?</div>','',t,count=1,flags=re.S)
    t=t.replace('Question 29 of 30','Question %d of 30'%n)
    t=re.sub(r'<p class="ra-stem">.*?</p>','<p class="ra-stem">%s</p>'%stem,t,count=1)
    t=re.sub(r'<div class="vl-opts" role="radiogroup">.*?</div>','<div class="vl-opts" role="radiogroup">%s</div>'%opts(os),t,count=1,flags=re.S)
    t=re.sub(r'<div class="ra-qf">.*?</section>','<div class="ra-qf">%s</div></section>'%foot,t,count=1,flags=re.S)
    t=re.sub(r'<div class="ra-grid">.*?</div>',grid(n,ans,hide),t,count=1,flags=re.S)
    t=t.replace('26 of 30 answered · 1 flagged',small).replace('width: 87%','width: %d%%'%pct)
    return t
qt=re.search(r'<span class="ra-qt">.*?</span></button><button type="button" class="ra-cl">Clear response</button></span>',T,re.S).group(0)
btn=lambda lab,h:'<a class="ds-btn sm2" href="%s"><span>%s</span><span class="ob-arrow">%s</span></a>'%(h,lab,arrow)
A17=set(range(1,31))-{17,26}
x17=make('q17',17,'A lesson’s knowledge check marks a correct answer as wrong. Which rubric area should your finding sit under?',
 ['Accuracy','Clarity','Engagement','Accessibility'],A17,set(range(1,13)),
 '<span class="ra-sp"></span>'+qt+btn('Back to review','RA-10-Review.dc.html'),'28 of 30 answered · 1 flagged',93)
x17=x17.replace('<span class="vl-k">Question 17 of 30 · Single choice</span>','<span class="vl-k">Question 17 of 30 · Single choice</span><span class="ds-tag amber">Not answered yet</span>')
A28=set(range(1,26))-{17}|{27}
x28=make('q28',28,'Which of these is a valid reason to return a course to its creator for changes?',
 ['The examples use a different industry from your own','A worked figure in lesson 3 doesn’t add up','You would have ordered the chapters differently','The course is longer than similar ones'],A28,set(range(1,22)),
 '<a class="ds-ghost sm" href="#">Previous</a>'+qt+btn('Next question','RA-S2-TenMinutes.dc.html'),'25 of 30 answered · 1 flagged',83)
if 'x_q17' not in e:
    a,b,_=blk(e,'x_q9'); e=e[:b]+x17+x28+e[b:]
    e=e.replace('"q9", "offline"','"q9", "q17", "q28", "offline"')
    e=e.replace('"q9": "31:04", "offline"','"q9": "31:04", "q17": "24:02", "q28": "10:41", "offline"')
for st in ('x_ten','x_timeup'):
    a,b,t=blk(e,st); e=e[:a]+t.replace('<a class="ds-ghost sm" href="#">Previous</a>','<a class="ds-ghost sm" href="RA-Q28-Single.dc.html">Previous</a>')+e[b:]
for st in ('x_review',):
    a,b,t=blk(e,st)
    t=t.replace('<a class="ds-ghost sm" href="#">Go to first unanswered</a>','<a class="ds-ghost sm" href="RA-Q17-Unanswered.dc.html">Go to first unanswered</a>')
    t=t.replace('<a class="ra-rt u" href="#"><b>Q17</b>','<a class="ra-rt u" href="RA-Q17-Unanswered.dc.html"><b>Q17</b>').replace('<a class="ra-rt a" href="#"><b>Q28</b>','<a class="ra-rt a" href="RA-Q28-Single.dc.html"><b>Q28</b>').replace('<a class="ra-rt a" href="#"><b>Q29</b>','<a class="ra-rt a" href="RA-S2-TenMinutes.dc.html"><b>Q29</b>')
    e=e[:a]+t+e[b:]
# palette 17/28/29 links in other states
e=e.replace('<a class="ra-n h" href="#" aria-label="Question 17">','<a class="ra-n h" href="RA-Q17-Unanswered.dc.html" aria-label="Question 17">')
e=e.replace('<a class="ra-n a" href="#" aria-label="Question 28, answered">','<a class="ra-n a" href="RA-Q28-Single.dc.html" aria-label="Question 28, answered">')
open('Exam.dc.html','w').write(e)

# ---------- boards ----------
c=json.load(open('canvas.json'))
def board(name,src,prop,val,title,w,h,x,y):
    mob=w==390; tpl=open('RA-Q9-Artefact%s.dc.html'%('-Mobile' if mob else '')).read()
    title=title+(' · Mobile' if mob else ' · Desktop')
    t=tpl.replace('Question 9 · artefact review · '+('Mobile' if mob else 'Desktop'),title).replace('<dc-import name="Exam" x="q9"','<dc-import name="%s" %s="%s"'%(src,prop,val))
    oh=996 if mob else 900
    t=t.replace('"width":%d,"height":%d'%(w,oh),'"width":%d,"height":%d'%(w,h)).replace('height: %dpx'%oh,'height: %dpx'%h).replace('390px,%dpx'%oh,'390px,%dpx'%h).replace('100%%,%dpx'%oh,'100%%,%dpx'%h)
    open(name+'.dc.html','w').write(t)
    c['boards'][name+'.dc.html']=dict(x=x,y=y,w=w,h=h,title=title,page='main',**({} if mob else {'expand':'fill'}),is_interactive=True)
    if name+'.dc.html' not in c['order']:
        prev=[k for k in c['order'] if c['boards'][k]['y']==y and c['boards'][k]['x']<x]
        i=max(c['order'].index(k) for k in prev)+1 if prev else len(c['order'])
        c['order'].insert(i,name+'.dc.html')
for nm,src,p,val,ti,x,y in [('QU-08-Decision','Qualifications','q','declined','Qualification decision',15050,13545),
    ('RA-Q17-Unanswered','Exam','x','q17','Question 17 · from review',19350,69509),
    ('RA-Q28-Single','Exam','x','q28','Question 28 · single choice',21500,69509)]:
    board(nm,src,p,val,ti,1440,900,x,y); board(nm+'-Mobile',src,p,val,ti,390,1000,x+1520,y)
print(c['boards']['QU-07-Restricted.dc.html'])
json.dump(c,open('canvas.json','w'),indent=1,ensure_ascii=False)
