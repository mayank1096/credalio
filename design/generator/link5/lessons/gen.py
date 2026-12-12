import re,sys,json
P='/home/user/credalio/design/canvas5a/project/Training.dc.html'
CK='<svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"></path></svg>'
EX='<svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" aria-hidden="true"><path d="M12 6v7"></path><path d="M12 17.5v.5"></path></svg>'
def blk(b):
    t=b[0]
    if t=='q': return '<div class="rt-bk"><span class="vd-k">%s</span><p class="rt-qt">%s</p></div>'%(b[1],b[2])
    if t=='p': return '<div class="rt-bk"><span class="vd-k">%s</span><p>%s</p></div>'%(b[1],b[2])
    if t=='rows':
        lis=''
        for k,(txt,fl) in enumerate(b[2]):
            tag=''
            tc='amber'
            if isinstance(fl,(tuple,list)):
                if len(fl)>2: tc='' if fl[2]=='g' else fl[2]
                fl,tag=fl[0],fl[1]
            ic={'ok':CK,'gap':EX,'n':str(k+1),'ng':str(k+1)}[fl]
            lis+='<li class="%s"><i>%s</i><span>%s</span>%s</li>'%(fl,ic,txt,'<em class="ds-tag %s">%s</em>'%(tc,tag) if tag else '')
        return '<div class="rt-bk"><span class="vd-k">%s</span><ul class="rt-rw">%s</ul></div>'%(b[1],lis)
    if t=='tab':
        lis=''
        for i,r in enumerate(b[2]):
            cl='tot' if i==len(b[2])-1 and b[4] else (r[2] if len(r)>2 else '')
            tg='<em class="ds-tag amber">%s</em>'%r[3] if len(r)>3 else ''
            lis+='<li%s><span>%s</span>%s<b>%s</b></li>'%(' class="%s"'%cl if cl else '',r[0],tg,r[1])
        note='<small class="rt-note">%s</small>'%b[3] if b[3] else ''
        return '<div class="rt-bk"><span class="vd-k">%s</span><ul class="rt-tb%s">%s</ul>%s</div>'%(b[1],' c2' if len(b)>5 and b[5] else '',lis,note)
    if t=='find':
        subs=''.join('<p class="rt-fs"><b>%s</b>%s</p>'%(a,c) for a,c in b[3])
        return '<div class="rt-bk rt-fd"><span class="vd-k">%s</span><p class="rt-ft">%s</p>%s</div>'%(b[1],b[2],subs)
    if t=='tagf':
        return '<div class="rt-bk rt-fd"><span class="ds-tag %s">%s</span><p class="rt-ft">%s</p><p class="rt-fs">%s</p></div>'%(b[1],b[2],b[3],b[4])
    if t=='do': return '<div class="rt-bk"><span class="vd-k">What the validator should do</span><p>%s</p></div>'%b[1]
    raise Exception(t)
def build(key,D):
    s=open(P).read()
    i=s.index('<sc-if value="{{%s}}"'%key); j=s.index('</sc-if>',i)
    b=s[i:j]
    secs=list(re.finditer(r'<section class="ds-card vl-sec"[^>]*>(.*?)</section>',b,re.S))
    assert len(secs)==4,key
    s1=secs[0].group(1)
    ps=re.findall(r'<p>(.*?)</p>',s1)
    rem=re.search(r'<p class="vl-big">(.*?)</p>',secs[2].group(1)).group(1)
    ps=[p.replace('categoriz','categoris') for p in ps]
    if D.get('np'): ps=ps[:D['np']]
    k3=''
    if D.get('k3'):
        k3='<div class="rt-k3"><span class="vd-k">%s</span><ol class="vo-st">%s</ol></div>'%(D['k3'][0],''.join('<li><i>%d</i><b>%s</b><small>%s</small></li>'%(n+1,a,c) for n,(a,c) in enumerate(D['k3'][1])))
    rest=''.join('<p>%s</p>'%p for p in ps[1:])
    more=('<div class="rt-km%s">%s</div><details class="rt-mo"><summary>Read more</summary>%s</details>'%(' c2' if len(ps)>2 else '',rest,rest)) if rest else ''
    kn=('<section class="ds-card vd-card rt-kn"><h3>What you need to know</h3><div class="rt-kx"><p class="rt-l1">%s</p>%s</div>%s'
        '<div class="vo-sec rt-dr rt-rm"><b>What to remember</b><p>%s</p></div></section>')%(ps[0],more,k3,rem)
    L=''.join(blk(x) for x in D['L']); R=''.join(blk(x) for x in D['R'])
    do=''
    if D.get('B'): do+='<div class="vo-sec rt-bw">%s</div>'%''.join(blk(x) for x in D['B'])
    if D.get('dorow'): do+='<div class="vo-sec rt-dr"><b>What the validator should do</b><p>%s</p></div>'%D['dorow']
    if D.get('steps'):
        lis=''.join('<li class="n"><i>%d</i><span>%s</span></li>'%(k+1,t) for k,t in enumerate(D['steps']))
        do+='<div class="vo-sec rt-dr"><b>What the validator should do</b><div><ul class="rt-rw">%s</ul><p class="rt-dn">%s</p></div></div>'%(lis,D['don'])
    px=('<section class="ds-card vd-card rt-px"><h3 class="rt-ph">See it in practice<span class="tip" tabindex="0" aria-label="More info"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"></circle><path d="M12 11v5"></path><path d="M12 7.6v.2"></path></svg><span class="tip-b" role="tooltip">Every lesson uses one example course: Introduction to Personal Budgeting.</span></span></h3>'
        '<div class="rt-pp"><div class="rt-pl">%s</div><div class="rt-pr">%s</div></div>%s</section>')%(L,R,do)
    rf=secs[3].group(0)
    inner=re.search(r'<h2>Quick reflection</h2>(.*)</div></section>$',rf,re.S).group(1)
    inner=re.sub(r'<p class="rt-pick">.*?</p>','',inner)
    rf2='<section class="ds-card vd-card rt-rf" id="refl"><h3 class="rt-ph">Quick reflection</h3>%s</section>'%inner
    a=secs[0].start(); z=secs[3].end()
    nb=b[:a]+kn+'\n'+px+'\n'+rf2+b[z:]
    s=s[:i]+nb+s[j:]
    open(P,'w').write(s)
D=json.load(open(sys.argv[1]))
for k,v in D.items(): build(k,v)
print('ok',list(D))
