# preview 3: dance and fight are shots4.py moved SHIFT beats; the try-out section is new
import tl5
VS['f3']=tl5.VS['f3']-tl5.INS*BT;VS['f4']=tl5.VS['f4']-tl5.INS*BT
_S4={n:globals()[f'S{n}'] for n in range(1,20) if n>9};_S4[21]=S21
def _sh(f): return lambda b:f(b-tl5.SHIFT)
for _n,_f in _S4.items(): globals()[f'S{_n}']=_sh(_f)
warp(1,(0,3.6,8.8,9.5,10.5),(0,4,9,10.1,12));warp(2,(10.5,14.4),(12,16));warp(3,(14.4,19.3),(16,21));warp(4,(19.3,22.2,24.6),(21,24,27))
warp(5,(24.6,28.2,30.4,34,35.2),(27,31,32.5,35.75,37));warp(7,(41,42.1,46.8,53.2),(45,46.25,50.2,57.5));warp(8,(53.2,55.7,57.3),(58,61.0,61.95))
def pages(p,n): return [ob(boxmesh(5.4,.25,9.0,0,mat(f'm{p}{i}',img=f'{p}{i}',emit=.55),'fit')) for i in range(n)]
PG={'sc':pages('sc',10),'er':pages('er',4),'fx':pages('fx',4),'qt':pages('qt',3)}
NEW+=[o for v in PG.values() for o in v]
SP=V((-13,-20,5.2))
def page_(b,p,k,rot=0,pop=0,nx=0):
    m=M.Translation(SP)@rz(rot+.04*sin(pi*b/4))@ry(.02*sin(pi*b/3));setm(bezel,m)
    for i,o in enumerate(PG[p]): setm(o,m@tl_(0,-.06-.1*pop,0));key(o,i==k)
    nar.pose(pos=(-13+nx+.2*sin(pi*b/2),-19.0,6.3+.25*abs(sin(pi*b/2))),hip=(0,0,-.08),tor=(.08*sin(pi*b),.1,0),head=(.14*sin(pi*b),0,.18),hL=(-1.6,-.9,.55),hR=(1.6,-.9,.55))
def S22s(): S8s_()
def S22(b): # the real criteria fill in, then the total
    q=b-57.3;k=min(8,int(q*1.5)) if q<6.1 else 9;u=q/7.7;page_(b,'sc',k,.10-.16*u);t=sm(q,5.6,6.3);face(nar,'f_happy' if k<9 else 'f_shock')
    look(SP+V((1.6-2.0*u,-15.2+.8*u-.6*t,.2)),SP+V((0,0,.55-.5*t)),.70,.03-.05*u,.25*bump(q,6.1,.7))
def S23s(): S8s_()
def S23(b): # mistakes circled one by one, close and tilted
    q=b-65;k=0 if q<.35 else 1 if q<1.05 else 2 if q<1.75 else 3;y=(1.6,1.6,-1.1,-2.3)[k];p=(1.6,1.6,1.6,-1.1)[k];t0=(0,.35,1.05,1.75)[k];y=p+(y-p)*sm(q,t0,t0+.3)
    page_(b,'er',k,-.14);face(nar,'f_shock');look(SP+V((-1.3+.3*q,-13.4,y+.2)),SP+V((0,0,y)),.74,-.05,.12*bump(q,t0,.4))
def S24s(): S8s_()
def S24(b): # what to fix first
    q=b-68;k=0 if q<.3 else 1 if q<2.4 else 2 if q<3.1 else 3;page_(b,'fx',k,.16-.05*q);t=sm(q,2.0,2.8);face(nar,'f_happy');look(SP+V((2.2-.5*q,-14.6-1.6*t,1.9-1.6*t)),SP+V((0,0,1.6-1.3*t)),.68,.05,.15*bump(q,.3,.5))
def S25s(): S8s_()
def S25(b): # quotes compared word for word
    q=b-72.5;k=0 if q<.7 else 1 if q<1.7 else 2;t=sm(q,1.3,1.8);page_(b,'qt',k,-.08);face(nar,'f_happy' if k<2 else 'f_shock');look(SP+V((-1.4+.5*q,-12.2,1.4-2.6*t)),SP+V((0,0,1.3-2.8*t)),.72,-.04,.2*bump(q,1.7,.6))
_r=random.Random(5);BKC=[hx(h) for h in('c8402f','2f56b8','1f7a4d','e07a2a','7a3fa8','2b8fa8','d43d6b','f4b51e')]
COLS=[(-3.6,.6,11),(3.6,.6,11),(-2.6,2.6,10),(2.6,2.6,9)]
books=[]
for ci,(x,y,n_) in enumerate(COLS):
    for j in range(n_): books.append((box(2.0,1.45,.5,BKC[_r.randrange(8)],bev=.05),box(1.9,1.4,.36,(.93,.9,.8),bev=.02),x+_r.uniform(-.14,.14),y,j,_r.uniform(-.25,.25)))
_ord=sorted(range(41),key=lambda i:(books[i][4],i%4))
NEW+=[o for bk in books for o in bk[:2]]
BKP=(-20,-26)
def S26s(): nar.show('f_happy');crowdset(False,False,lambda c:c['s']>0 or c['y']<-14 or abs(c['x']+20)<7);on(*[o for bk in books for o in bk[:2]])
def S26(b): # 41 books rain down and stack around him
    q=b-75.6;u=q/5.8;a=.35-.6*u;look((BKP[0]+sin(a)*17,BKP[1]-cos(a)*17,3.6+2.2*u),(BKP[0],BKP[1],4.4),.86,.03,.05);crowdpose(b,None)
    for r_,i in enumerate(_ord):
        o,pg,x,y,j,rt=books[i];t=q-(.15+r_*.098);z=.27+j*.51;f=max(0,-t/.75);sq=.18*max(0,1-t/.4)*sin(t*16) if t>0 else 0
        m=tl_(BKP[0]+x,BKP[1]+y,z+11*f**1.3+sq*.3)@rz(rt+2.2*f)@ry(.7*f);setm(o,m);setm(pg,m@tl_(.09,-.06,0))
    s=sin(pi*b);lk=sin(pi*q/2);nar.pose(pos=(BKP[0],BKP[1],0),hip=(.12*s,0,-.1),tor=(.06*s,.3*lk,-.05),head=(.1*s,.5*lk,-.22),hL=(-1.8,-.4,.5+.7*abs(s)),hR=(1.8,-.4,.5+.7*abs(s)))
SH=tl5.SH
def _si(f): return lambda b:f(b-tl5.INS)
for _n in(7,8,9,22,23,24,25,26): globals()[f'S{_n}']=_si(globals()[f'S{_n}'])
def S6s(): nar.show('f_smile');crowdset(False,False);wallrest()
def S6(b): # glance at the full-marks side, glance at the other, then straight at the viewer
    T=lambda k:tl5.VS[k]/BT;L=sm(b,T('d2')+.8,T('d2')+1.3)*(1-sm(b,T('d3')-.1,T('d3')+.3));Rr=sm(b,T('d3')+.5,T('d3')+1.0)*(1-sm(b,T('d4')-.1,T('d4')+.4));h=T('d5');p=sm(b,h-.15,h+.35);u=(b-35.2)/14.8
    cx=2.4-1.2*u;look(V((cx,-28+2.0*u,11.6)).lerp(V((.35,-21.6,11.4)),p),V((0,-13.4,10.2)).lerp(V((0,-13.4,11.0)),p),.70-.05*p,0,.10*bump(b,h,.6));crowdpose(b,None)
    me=sm(b,35.3,35.8)*(1-sm(b,T('d2')+.2,T('d2')+.8));dn=sm(b,T('d4')+.6,T('d4')+1.2)*(1-sm(b,T('d4')+3.2,T('d4')+3.8));tap=.12*sin(b*2*pi)*dn
    face(nar,'f_flat' if T('d2')+1<b<T('d4') else 'f_smug' if b>h-.1 else 'f_smile')
    hR=lerp3((1.45,-.35,-1.0),(.35,-.9,0.0),me);hR=lerp3(hR,(1.75,-.6,.1),max(L,Rr)*.8);hR=lerp3(hR,(1.1,-.9,-1.1+tap),dn);hR=lerp3(hR,(.45,-1.75,.42+.08*sin((b-h)*pi*2)),p)
    hL=lerp3((-1.45,-.35,-1.0),(-1.75,-.6,.1),max(L,Rr)*.8);hL=lerp3(hL,(-1.1,-.9,-1.1-tap),dn)
    yaw=-1.0*L+1.0*Rr+.05*p;nar.pose(pos=(0,-13.7,WH-1.62),tor=(.04*sin(pi*b/2)*(1-p),yaw*.25-.12*p,.02+.10*p),head=(.10*sin(pi*b/2)*(1-p)-.10*p,yaw+.10*p,.10+.12*dn-.02*p),hR=hR,hL=hL,fL=(-.5,-1.35,.25+.3*sin(pi*b)),fR=(.5,-1.35,.25-.3*sin(pi*b)),sit=True)
