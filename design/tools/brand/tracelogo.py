import sys, numpy as np, potrace
from PIL import Image, ImageFilter
def tr(src,out,k,blur,am,ot):
    a=Image.open(src).convert('RGBA').split()[3]
    a=a.resize((a.width*k,a.height*k),Image.BILINEAR).filter(ImageFilter.GaussianBlur(k*blur))
    m=np.array(a)>=128
    p=potrace.Bitmap(~m).trace(turdsize=k*k,alphamax=am,opticurve=True,opttolerance=ot)
    W,H=a.width/k,a.height/k; d=[]
    for c in p:
        s=c.start_point; d.append('M%.3f %.3f'%(s.x/k,s.y/k))
        for g in c.segments:
            if g.is_corner: d.append('L%.3f %.3f L%.3f %.3f'%(g.c.x/k,g.c.y/k,g.end_point.x/k,g.end_point.y/k))
            else: d.append('C%.3f %.3f %.3f %.3f %.3f %.3f'%(g.c1.x/k,g.c1.y/k,g.c2.x/k,g.c2.y/k,g.end_point.x/k,g.end_point.y/k))
        d.append('Z')
    open(out,'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %g %g"><path fill="currentColor" fill-rule="evenodd" d="%s"/></svg>'%(W,H,' '.join(d)))
    print(out,len(p))
tr('credalio-wordmark-pad.png','wordmark.svg',16,float(sys.argv[1]),1.2,0.8)
tr('credalio-mark-pad.png','mark.svg',24,float(sys.argv[1]),1.2,0.8)
