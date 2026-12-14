# Reviewer fixes on the new Link 5 screens. Run from design/.
import re
def blk(s,v):
    a=s.find('<sc-if value="{{%s}}"'%v); b=s.find('</sc-if>',a)+8; return a,b,s[a:b]
def sub(s,v,pairs):
    a,b,t=blk(s,v)
    for o,n in pairs:
        assert o in t,(v,o[:60]); t=t.replace(o,n)
    return s[:a]+t+s[b:]
# ---- 5A Qualifications: first-time applicant (no role tabs), 3 areas as in R-10, CTA + rows
f='canvas5a/project/Qualifications.dc.html'; q=open(f).read()
a,b,t=blk(q,'q_declined')
t=re.sub(r'<div class="vq-tabs ob-in".*?</div>','',t,count=1,flags=re.S)
t=t.replace('<span>Update my evidence</span>','<span>Prepare to reapply</span>')
t=t.replace('<li><span class="vd-k">Training</span><b>Opens once you’re approved</b></li>','<li><span class="vd-k">What to add</span><b>Hands-on SQL work from the last 3 years</b></li>')
t=re.sub(r'<li><span class="vd-ic am">(?:(?!</li>).)*Data governance(?:(?!</li>).)*</li>','',t,flags=re.S)
t=t.replace('2 of 4 areas met','2 of 3 areas met').replace('Data analysis','Data Analysis').replace('SQL and data modelling','SQL').replace('Business intelligence','Business Intelligence')
t=t.replace('<section class="ds-card vd-card ob-in3">','<section class="ds-card vd-card vq-dec ob-in3">',1)
t=t.replace('Data &amp; Analytics. You can ask','Data &amp; Analytics. Your evidence stays saved, so you only add what’s missing. You can ask')
q=q[:a]+t+q[b:]
css='.vq-dec .vq-setup{grid-template-columns:minmax(0,1fr) !important}\n.vq-dec .vq-setup > li:nth-child(2){border-top:1.5px solid #F0F2F8 !important}\n'
if '.vq-dec' not in q.split('</style>')[0]: q=q.replace('</style>',css+'</style>',1)
open(f,'w').write(q)
# ---- 5A Exam: amber tag rule, Q17 Previous
f='canvas5a/project/Exam.dc.html'; e=open(f).read()
if '.ds-tag.amber{' not in e: e=e.replace('</style>','.ds-tag.amber{background:#FFF4E0;color:#8A5A00}\n</style>',1)
a,b,t=blk(e,'x_q17')
if '<span class="ra-sp"></span>' in t: e=e[:a]+t.replace('<span class="ra-sp"></span>','<a class="ds-ghost sm" href="#">Previous</a>',1)+e[b:]
open(f,'w').write(e)
# ---- 5B Workspace / Practice
for f,P in (('canvas5b/project/Workspace.dc.html','w'),('canvas5b/project/Practice.dc.html','p')):
    s=open(f).read()
    s=sub(s,P+'_v22',[('<h1 class="ws-h1">Forecasting three months ahead</h1>','<h1 class="ws-h1">Forecasting three months</h1>')])
    s=sub(s,P+'_r21',[('Lesson 2.1 · Reading · 5 min read','Lesson 2.1 · Reading · 4 min read')])
    s=sub(s,P+'_v11',[('<small>In the video at 05:10</small>','<small>In the video from 00:52</small>')])
    open(f,'w').write(s)
