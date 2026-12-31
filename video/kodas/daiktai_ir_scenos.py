# v3 script (55 s). all b values are absolute beats; timing lives in tl.py
import tl
from tl import SH as SHT,VS
SB=lambda k:VS[k]/BT            # beat at which a phrase starts
rx=lambda a:M.Rotation(a,4,'X');ry=lambda a:M.Rotation(a,4,'Y');rz=lambda a:M.Rotation(a,4,'Z');tl_=lambda *p:M.Translation(p)
FLAT=rx(-pi/2)
def on(*os):
    for o in os:o.hide_render=False
def key(o,v):
    o.hide_render=not v;o.keyframe_insert('hide_render',frame=FR)
def face(ch,f):
    for k,o in ch.faces.items(): key(o,k==f)
def scl(o,m,s):
    setm(o,m);o.scale=s if hasattr(s,'__len__') else (s,s,s);o.keyframe_insert('scale',frame=FR)
def bump(b,b0,d=1): u=(b-b0)/d;return 0 if u<0 or u>1 else 1-u
def img(n,w,h,d=.08,e=.35,alpha=False): return ob(boxmesh(w,d,h,0,mat('m'+n,img=n,emit=e,alpha=alpha),'fit'))
def plane(n,w,h,e=.5):
    me=bpy.data.meshes.new('pl');me.from_pydata([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[],[(0,1,2,3)]);uv=me.uv_layers.new()
    for i,u in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[i].uv=u
    me.materials.append(mat('m'+n,img=n,alpha=True,emit=e));return ob(me)
# --- props
bd=[img('p70',3.6,5.04,.12,.25),img('p0',3.6,5.04,.12,.25)];poles=[box(.3,.3,7.6,hx('6b4a30'),bev=.04) for _ in range(4)]
XD=[[(box(4.4,2.2,.25,hx('b98048')),(0,-1.75,2.35))]+[(box(.3,.3,2.3,hx('7d532c')),(x,-1.75+y,1.15)) for x in(-2,2) for y in(-.8,.8)] for _ in range(4)]
XP=[ob(cm[0,i+1,0]) for i in range(6)]
stamp=[box(.9,.6,.3,hx('1f8a4c'),bev=.06),box(.3,.3,.9,hx('7d532c'),bev=.06)]
p70s=[img('p70',.95,1.33,.03,0) for _ in range(12)]
zs=[plane('zz',1,1,.8) for _ in range(4)]
bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=2,radius=.5)
for v in bm.verts:v.co*=random.uniform(.7,1.15)
cru=bpy.data.meshes.new('cru');bm.to_mesh(cru);bm.free();cru.materials.append(OC)
crum=[]
for i in range(170):
    a=random.uniform(0,2*pi);R=random.uniform(0,1)**.6*7.5;x=R*cos(a);y=R*sin(a)*.75;hh=3.0*max(0,1-math.hypot(abs(x)-4.4,y-1.5)/3.2)
    if abs(x)<2.6 and -3.4<y<1.3: x=2.9*(1 if x>0 else -1)
    g=random.uniform(.72,.92);o=ob(cru,(g,g,g),(20+x,-14+y,.35+hh*random.random()),0);o.rotation_quaternion=Q((random.random(),random.random(),random.random()),random.uniform(0,6));o.scale=[random.uniform(.8,1.35)]*3;crum.append(o)
cal=img('cal',2.6,3.34,.12,.5);one=[img('one0',2.0,2.44,.03,.1),img('one1',2.0,2.44,.03,.1)]
frm=[box(.35,4.6,.35,hx('7d532c'),(1.55,-8,z),.05) for z in(2.6,5.35)]+[box(.35,.35,3,hx('7d532c'),(1.55,-8+s*2.15,4),.05) for s in(-1,1)]
shut=[box(.18,2.1,2.6,hx('2f7d5a'),bev=.05) for _ in(0,1)];fill=[box(3,1,1.3,hx('b5563f'),(0,y,4.667),.07) for y in(-10.5,-5.5)]
nos=ob(boxmesh(.1,2.5,1.46,0,mat('mno',img='no',emit=.5),'fit'));bell=[box(.18,.7,1.0,hx('f4f1ea'),bev=.05),box(.16,.36,.36,hx('d61e22'),bev=.06)]
ug=[ob(boxmesh(5.4,.25,9.0,0,mat(f'mu{i}',img=f'u{i}',emit=.55),'fit')) for i in range(14)]
essay=img('pfull',2.2,3.08,.05,.4)
crack=ob(boxmesh(.02,1.3,3.9,0,mat('mcr',img='crack',alpha=True),'fit'))
gm_=mat('green',(.05,1,.25),emit=7);line=ob(boxmesh(.28,1,.12,0,gm_));
b70=img('b70',2.6,3.25,.12,.3);half=[img('h7',1.3,3.25,.12,.3),img('h0',1.3,3.25,.12,.3)];rod=box(.22,.22,4.2,hx('6b4a30'),bev=.04)
seats=[box(3,1.96,1.3,hx('b5563f'),p,.07,r_) for p,r_ in(((0,-39.6,.65),.05),((-1.9,-38.2,.65),1.2),((1.8,-38.0,.65),-.5))]
pile=[box(3,1.96,1.3,hx('b5563f'),p,.07,r_) for p,r_ in(((2.0,-30.6,.65),.2),((1.9,-30.4,1.95),-.25))]
puff=[ob(cru,(random.uniform(.8,.95),)*2+(.75,)) for _ in range(26)];fist=[box(.8,.8,1.8,CC[i%8],bev=.1) for i in range(6)];balls=[ob(cru,(.9,.9,.88)) for _ in range(14)]
# bird
BP=[(box(.75,1.1,.7,hx('6f86a8'),bev=.12),(0,0,.75)),(box(.56,.56,.56,hx('5a7196'),bev=.1),(0,-.5,1.35)),(box(.2,.36,.16,hx('f4a321'),bev=.03),(0,-.92,1.3)),(box(.5,.6,.12,hx('4b5f80'),bev=.04),(0,.75,.85)),
  (box(.14,.14,.4,hx('f4a321'),bev=.02),(-.18,0,.2)),(box(.14,.14,.4,hx('f4a321'),bev=.02),(.18,0,.2))]
EY=[(box(.05,.2,.2,(1,1,1),bev=.02),(s*.29,-.6,1.42)) for s in(-1,1)]+[(box(.05,.1,.1,(0,0,0),bev=.01),(s*.32,-.64,1.42)) for s in(-1,1)]
WG=[box(.9,.7,.12,hx('4b5f80'),bev=.04) for _ in(0,1)]
BIRD=[o for o,_ in BP+EY]+WG
BS=1.7
for _o in BIRD:_o.scale=(BS,)*3
def bird(P,h,yaw=0,pit=0,flap=None):
    R=tl_(*P)@rz(h);H=R@tl_(0,-.4*BS,1.2*BS)@rz(yaw)@rx(pit)@tl_(0,.4*BS,-1.2*BS)
    for i,(o,q) in enumerate(BP): setm(o,(H if i in(1,2) else R)@tl_(*(x*BS for x in q)))
    for o,q in EY: setm(o,H@tl_(*(x*BS for x in q)))
    for s,o in zip((-1,1),WG):
        if flap is None: setm(o,R@tl_(s*.42*BS,.05,.8*BS)@ry(s*1.45))
        else: setm(o,R@tl_(s*.38*BS,.05,1.0*BS)@ry(-s*.9*sin(flap))@tl_(s*.45*BS,0,0))
# brick words
BYK={(r_,k):(o,p,a,c_,d) for o,p,r_,k,a,c_,d in blocks}
WM={f'{f}{q}{i}':boxmesh(*((2.75,.06,1.12) if f=='w' else (.06,1.8,1.1)),0,mat(f'm{f}{q}{i}',img=f'{f}{q}{i}',emit=.55),'fit') for f in 'wv' for q in 'rg' for i in range(6)}
FW={4:2,2:0,0:1,5:3,3:4,1:5}  # row -> word on the end of the wall
LAB=[]  # (r,k,side,redobj,greenobj)
for r_,i in FW.items(): LAB.append((r_,0,0,ob(WM[f'wr{i}']),ob(WM[f'wg{i}'])))
rnd=random.Random(7)
for s in(-1,1):
    for k in range(1,16):
        for r_ in range(5):
            if (k*2+r_*3+(s>0))%5==0 and not(s>0 and (r_,k) in((4,2),)): i=rnd.randrange(6);LAB.append((r_,k,s,ob(WM[f'vr{i}']),ob(WM[f'vg{i}'])))
LAB.append((4,2,1,ob(WM['vr0']),ob(WM['vg0'])))
POP={(4,0):84.6}
_c2=[(r_,k) for r_,k,s,*_ in LAB if 1<=k<=7 and r_<4];rnd.shuffle(_c2)
for j,q in enumerate(dict.fromkeys(_c2)): 
    if j<9: POP[q]=86.5+j*.5
BASE={q:tuple(v[0].color[:3]) for q,v in BYK.items()}
GREEN=hx('2fc46a')
def bpos(q,b):
    o,p,a,c_,d=BYK[q];t=(b-POP[q])*BT
    if t<=0: j=.12*max(0,1+t/.19) if t>-.19 else 0;return tl_(p.x*1,p.y-(j if q[1]==0 else 0),p.z)
    sd=0 if q[1]==0 else next((s for r_,k,s,*_ in LAB if (r_,k)==q),1);vx=(2.5 if q[1]==0 else sd*(9+4*a));vy=-9 if q[1]==0 else (c_-.5)*5;z=p.z+(4+3*d)*t-10*t*t
    if z<.68: t=min(t,((4+3*d)+math.sqrt((4+3*d)**2+40*(p.z-.68)))/20);z=.68
    return tl_(p.x+vx*t,p.y+vy*t,z)@rx((c_-.5)*7*t)@rz((d-.5)*8*t)
def wallD(b,first,shk=0,allgreen=999):
    """dance wall: words appear on the drop, popped bricks turn green and leave"""
    for (r_,k),(o,p,a,c_,d) in BYK.items():
        q=(r_,k)
        if q in POP and not allgreen<=b: setm(o,bpos(q,b))
        elif first: setm(o,tl_(*p))
        if k<18 and (r_,k)!=(4,0) or q==(4,0):
            f=max(0,1-abs(b-(tl.DROP+(5-r_)*.28+k*.05))*1.6) if b<tl.DROP+4 else 0;B_=BASE[q];g=1 if (q in POP and b>POP[q]-.5) or b>=allgreen+k*.02 else 0
            if first or f>0 or q in POP or (b>allgreen-1) or b<tl.DROP+4: o.color=(*[(x*(1-g)+y*g)*(1-f)+f*z for x,y,z in zip(B_,GREEN,(6,4,1.2))],1);o.keyframe_insert('color',frame=FR)
    for r_,k,s,ro,go in LAB:
        q=(r_,k);p=BYK[q][1];off=tl_(0,-1.02,0) if s==0 else tl_(s*1.53,0,0)@(rz(pi) if s<0 else M())
        m=(bpos(q,b) if q in POP else tl_(*p))@off
        if first or q in POP: setm(ro,m);setm(go,m)
        app=b>=tl.DROP+(5-r_)*.28+k*.05;g=(q in POP and b>POP[q]-.5) or b>=allgreen+k*.02
        if first or q in POP or b<tl.DROP+4 or b>allgreen-1: key(ro,app and not g);key(go,app and g)
NEW=bd+poles+[o for d in XD for o,_ in d]+XP+stamp+p70s+zs+crum+[cal]+one+frm+shut+fill+[nos]+bell+ug+[essay,crack,line,b70]+half+[rod]+seats+pile+puff+fist+balls+BIRD+[o for l in LAB for o in l[3:]]
near=lambda *t:(lambda c:any(f(c) for f in t))
def lamp(p,e,c=(1,.72,.4)): zlo.location=p;zl.energy=e;zl.color=c
def write(ch,P,b,face_=None,hd=0,**k):
    wx=.35*sin(b*pi*2);d=dict(pos=P,hip=(0,.25,-.35),tor=(0,.08*sin(pi*b),.12),head=(.06*sin(pi*b),hd,.14),hR=(.55+wx,-1.45,-.45),hL=(-.8,-1.35,-.45),fL=(-.5,-.9,0),fR=(.5,-.9,0),sit=True);d.update(k);ch.pose(**d);return wx
def zipat(m,s=1,glow=0):
    scl(zipb,m,s)
    if glow: zlo.location=m.translation+V((0,-1.6,.4));zlo.keyframe_insert('location',frame=FR);zl.energy=glow;zl.color=(1,.75,.35)
def zipreset(): zipb.scale=(1,1,1)
# ---- 1 hook: boards slam
def drop_(b,b0,z): 
    if b<b0: return z+max(0,(b0-b)/.8)**1.4*13
    return z+.35*abs(sin((b-b0)*pi*1.4))*max(0,1-(b-b0)/1.4)
def S1s(): nar.show('f_smile');crowdset(False,False,lambda c:abs(c['x'])<10 and c['y']<-13);wallrest();on(*bd,*poles)
def S1(b):
    u=sm(b,0,2.6);pan=-1.5*sm(b,2.4,3.6)+3.0*sm(b,7.2,8.4);sh=.35*max(bump(b,4,.9),bump(b,9,.9));z=1-.12*sm(b,3.5,11)
    look(V((0,-64,44)).lerp(V((pan*.7,-17-26*z,8.2)),u),V((0,10,-4)).lerp(V((pan,-15,6.6)),u),.98-.2*u,.08*sin(pi*u),sh)
    nar.pose(pos=(0,-13.7,WH-1.62),head=(0,-.6*sm(b,2.6,3.6)+1.2*sm(b,7,8),.15),hR=(1.45,-.35,-1.0),hL=(-1.45,-.35,-1.0),fL=(-.5,-1.35,.25+.25*sin(pi*b)),fR=(.5,-1.35,.25-.25*sin(pi*b)),sit=True);crowdpose(b,None)
    for i,s in enumerate((-1,1)):
        z=drop_(b,(4,9)[i],0);x=s*3.35
        for j in(0,1): setm(poles[i*2+j],tl_(x+(j-.5)*3.9,-16.95,3.8+z))
        m=tl_(x,-17,5.2+z)
        if i and b>=10.1:  # one nail goes, it swings, then drops
            sw=sm(b,10.1,10.5)*(.5+.12*sin((b-10.1)*7));f=max(0,b-10.9)*BT;m=tl_(x-1.8,-17.05-1.5*f,7.7-14*f*f)@ry(sw+1.2*f)@rx(-1.5*f)@tl_(1.8,0,-2.5)
        setm(bd[i],m)
# ---- 2 asleep, still writing
DP=[(-25.6,-13,0),(-14.4,-13,0),(-22.9,-7.6,0),(-17.1,-7.6,0)]
def S2s():
    girl.show('f_glsleep');crowdset(False,False,lambda c:c['s']>0 or c['y']<-3);deskat(PL);on(*XP[:4],*stamp,*p70s,*zs,pencil)
    for d,p in zip(XD,DP):
        for o,q in d:on(o);o.location=V(p)+V(q)
def S2(b):
    b-=12;u=b/4;look((-20+2.6-1.3*u,-27+2.2*u,6.6),(-20,-14.4,4.3),.70);crowdpose(b,None);br=sin(pi*b*.5)
    wx=write(girl,PL,b*2,tor=(.05*br,0,.22+.05*br),head=(.42,.12,.30+.08*br));setm(pencil,tl_(-19.5+wx,-15.75,3.1)@ry(.5))
    for i,p in enumerate(DP): setm(XP[i],tl_(p[0],p[1],-.95+.12*abs(sin(pi*b)))@rx(.1))
    st_=abs(sin(pi*b/1.0))**.5;setm(stamp[0],tl_(-21.6,-16.1,2.68+1.5*st_));setm(stamp[1],tl_(-21.6,-16.1,3.23+1.5*st_))
    for i,o in enumerate(p70s):
        if i==0: setm(o,tl_(-21.6,-16.2,2.5)@FLAT);continue
        f=max(b*2-i*.6+4.5,0);sd=-1 if i%3 else 1;e=min(f*.3,3.2);setm(o,tl_(-21.4-1.2*e*(.5+(i*7%5)*.2)*(1 if sd<0 else -2.6),-16.2-(i%3)*.3*e,2.52+e*(2.6+(i%3)*.5)-.75*e*e)@rz(.3*sin(f+i))@rx(-.6+.5*sin(f*.8+i)))
    for i,o in enumerate(zs): f=(b*.45+i*.25)%1;scl(o,tl_(-19.1+1.6*f+.25*sin(f*9),-15.6,5.6+2.6*f)@ry(.3*sin(f*6)),.25+.75*f)
# ---- 3,4 Tuesday
def Rs(): boy.show('f_sad');crowdset(False,False,lambda c:c['s']<0 or c['y']<-3);deskat(PR);on(*crum,pencil);lamp((20.4,-17.2,7.4),700)
def S3s(): Rs();on(cal,one[0]);setm(cal,tl_(23.2,-11.6,5.2)@rz(-.2))
def S3(b):
    b-=16;u=b/5;look((20-1.9+1.2*u,-29.5+2.4*u,8.0-.6*u),(20.9,-13.6,4.0),.70);crowdpose(b,None);t=.5+.5*sin(pi*b*2)
    boy.pose(pos=PR,hip=(0,.25,-.35),tor=(0,0,.15),head=(.08*sin(pi*b*.5),.25*sin(pi*b*.25),.12),hR=(.6,-1.35,-.35+.25*t),hL=(-.45,-1.0,.55),fL=(-.5,-.9,0),fR=(.5,-.9,0),sit=True)
    setm(pencil,tl_(20.6,-15.6,3.15+.25*t)@ry(.8));setm(one[0],tl_(20,-16.0,2.5)@FLAT)
def S4s(): Rs();on(*one)
def S4(b):
    b-=21;u=b/6;look((20.0,-19.6+.6*u,7.6-1.2*u),(20,-15.75,2.7),.60,0,.05*bump(b,3.0,.6));crowdpose(b,None);p=b>=3.0
    boy.pose(pos=(20,-12.6,0),hip=(0,.25,-.35),tor=(0,0,-.05),head=(0,0,.1),hR=(1.6,-.6,-1.0),hL=(-1.6,-.6,-1.0),fL=(-.5,-.9,0),fR=(.5,-.9,0),sit=True)
    for i,o in enumerate(one): setm(o,tl_(20,-15.95,2.5+.0*i)@FLAT);key(o,(i==1)==p)
    setm(pencil,tl_(21.25,-15.7,2.6)@rz(.3)@ry(pi/2))
# ---- 5 window
HOLE=[o for o,p,r_,k,*_ in blocks if (r_==2 and k in(2,3)) or (r_==3 and k in(1,2,3))]
def S5s():
    boy.show('f_meh');girl.show('f_glsmile');crowdset(False,False,lambda c:abs(c['x'])<13);wallrest();on(*frm,*shut,*fill,nos,*bell);lamp((6,-15,8.5),520,(1,.85,.6))
    for o in HOLE:o.hide_render=True
def S5(b):
    b-=27;S=4.0;look((12.8-.25*b,-21.4+.35*b,6.4),(3.4,-8.3,4.1),.70-.008*b,0,.35*bump(b,S,.9));crowdpose(b,None)
    r_=sm(b,.1,.8)*(1-sm(b,4.1,5.0));wv=.3*sin(pi*b*1.6)*r_;d=sm(b,4.2,5.2)*(1-sm(b,7.4,8))+.6*sm(b,9.4,10.2);c=0 if b<3.7 else min(1,(b-3.7)/.3);pr=sm(b,8.2,8.7)*(1-sm(b,9.4,10))
    boy.pose(pos=(5.4-1.0*pr,-8.2-.5*pr,0),h=-pi/2+.9-.5*pr,hip=(0,0,-.06),tor=(0,0,.16*d),head=(0,0,-.05+.45*d),hR=(1.45+.45*r_+wv,-.3-1.4*pr,-1.45+3.6*r_+.9*pr))
    g=sm(b,3.0,3.7);girl.pose(pos=(.5-3.3*g,-8,.1),h=pi/2-.35+.3*g,hL=(-1.3,-.5,-.35),hR=(1.3,-.5,-.35),head=(0,-.1+.5*g,.05))
    for s,o in zip((-1,1),shut): setm(o,tl_(1.62,-8+s*(3.15-2.1*c),4))
    a=sm(b,4.9,5.3);k=bump(b,8.75,1.6);scl(nos,tl_(1.82,-8,4+3*(1-a))@rx(.35*sin((b-5.2)*5)*max(0,1-(b-5.2)/2.2)*(b>5.2)+.12*sin(b*18)*k),1+.25*k);key(nos,b>4.9)
    e=sm(b,5.5,5.9)*(1+.3*bump(b,5.9,.6));[scl(o,tl_(1.6+.09*i,-8.2,1.75),max(e,.01)) for i,o in enumerate(bell)]
# ---- 6 free rent
def S6s(): nar.show('f_smile');crowdset(False,False);wallrest()
def S6(b):
    b-=38;u=b/7;look((3.4-2.2*u,-29+4.2*u,11.8),(0,-13.4,10.2),.70);crowdpose(b,None);a=sm(b,.3,.8)*(1-sm(b,2.0,2.6));w_=sm(b,4.0,4.8);sh=sin(pi*b/2)
    nar.pose(pos=(0,-13.7,WH-1.62),tor=(.06*sh,0,-.12*w_),head=(.12*sh,.15,.12-.2*w_),hR=(1.45-1.1*a+.35*w_,-.35-.55*a,-1.0+1.0*a+1.2*w_),hL=(-1.45-.35*w_,-.35,-1.0+1.2*w_),fL=(-.5,-1.35,.25+.3*sin(pi*b)),fR=(.5,-1.35,.25-.3*sin(pi*b)),sit=True)
# ---- 7 the find
def S7s(): zipreset();nar.show('f_smile');crowdset(False,False);wallrest();on(zipb,*halo)
def S7(b):
    b-=45;hit=1.25;land=2.5;u=sm(b,5.0,6.2);z=sm(b,6.4,12);look((-1.6+.25*b,-28.5+.25*b+3*z,12.4),(0,-12.6,11.6+1.2*u),.88-.10*z,-.04,.35*bump(b,hit,.8));crowdpose(b,None);face(nar,'f_smile' if b<hit else 'f_shock' if b<8 else 'f_happy')
    sq=max(0,1-abs(b-hit-.25)*2.2);c=sm(b,1.5,2.4)
    nar.pose(pos=(0,-12.6,WH),hip=(0,0,-.05-.7*c*(1-u)-.5*sq),tor=(0,0,.35*c*(1-u)-.08*u),head=(.25*sq+.1*sin(pi*b)*u,0,.35*sq+.25*c*(1-u)-.35*u),hL=(-1.45+.5*c,-.25-c+.95*u,-1.5+.6*c+2.75*u),hR=(1.45-.5*c,-.25-c+.95*u,-1.5+.6*c+2.75*u))
    if b<hit: P=V((0,-12.6,WH+6.0+14*(1-(max(b,0)/hit)**2)));ro=b*2
    elif b<land: t=(b-hit)/(land-hit);P=V((0,-12.6-1.8*t,WH+6.0-3.8*t+2.4*4*t*(1-t)*.5));ro=2.5*(1-t)
    else: P=V((0,-12.6-1.5*(1-u)-.3,WH+2.2+5.0*u));ro=0
    setm(zipb,M.Translation(P)@rz(ro+.25*sin(pi*b/2)*u)@rx(ro*.7))
    for i,o in enumerate(halo): a=i*pi/6+b*.5;R=2.3+.35*sin(pi*b*2+i)*u;setm(o,M.Translation(P+V((cos(a)*R*u,.4,sin(a)*R*u)))@ry(pi/2-a))
    zlo.location=P+V((0,-1.8,.2));zlo.keyframe_insert('location',frame=FR);zl.energy=900;zl.color=(1,.75,.35)
# ---- 8,9 the skill on screen
def S8s(): crowdset(False,False,lambda c:True);on(bezel);nar.show('f_happy')
def scr(b,st,P=V((-13,-20,5.2)),lean=0):
    m=M.Translation(P)@rz(.06*sin(pi*b/5));setm(bezel,m)
    for i,o in enumerate(ug): setm(o,m@tl_(0,-.06,0));key(o,i==st)
    nar.pose(pos=(-13+.3*sin(pi*b/2),-19.0,6.3+.2*abs(sin(pi*b/2))-lean),hip=(0,0,-.08),tor=(.08*sin(pi*b),.1,0),head=(.12*sin(pi*b),0,.15),hL=(-1.6,-.9,.55),hR=(1.6,-.9,.55));return P
def S8s2(): S8s();on(essay)
S8s_=S8s
def S8s(): S8s_();on(essay)
def S8(b):
    b-=58;u=b/8;st=0 if b<4 else min(5,1+int((b-4)*1.25));P=scr(b,st);z=sm(b,3.4,5)
    look(P+V((-2.4+2.6*u,-20+3.5*u,1.3-1.6*z)),P+V((0,0,.9-2.2*z)),.72-.1*z)
    f=sm(b,.2,2.6);scl(essay,M.Translation(V((-8.2,-27,3)).lerp(P+V((0,-.4,1.2)),f))@rz(3*(1-f))@ry(1.5*(1-f)),max(.02,1.0*(1-sm(b,2.4,3.1))))
def S9s(): S8s_()
def S9(b):
    r_=b;N9=SB('f3');N4=SB('f4');st=min(11,6+int((b-66)*2)) if b<68.0 else 12 if b<N4 else 13;face(nar,'f_happy' if b<71 else 'f_shock' if b>=N4+.2 else 'f_smug' if b>=N9 else 'f_happy')
    P=scr(b,st,lean=.6*sm(b,N4+.6,N4+2.4))
    c=0 if b<N9-.5 else 1
    if not c: u=(b-66)/5;look(P+V((.7-.8*u,-14.5+1.2*u,.4)),P+V((0,0,.6-3.3*sm(b,66.9,68.8))),.62)
    else: u=sm(b,N4,N4+.35);look(P+V((1.2-1.2*u,-11.5-6*u,5.2-3.2*u)),P+V((0,0,4.6-3.4*u)),.58+.16*u,0,.25*bump(b,N4+.05,.8))
# ---- dance: seven shots of him alone
def Ds(fc='f_happy',sk=lambda c:False): zipreset();nar.show(fc);crowdset(False,False,sk);on(zipb)
def back(b):
    c=nar.p['chest'];m=c.rotation_quaternion.to_matrix().to_4x4();m.translation=c.location;zipat(m@tl_(0,1.2,.1),.95,500)
def hold(b,up): zipat(tl_(0,-12.6,WH+5.2+2.0*up)@rz(b*.8),1.0+.15*max(0,1-(b%1)*2)*(b>=80),1200)
for_wall=set()
def first(n): 
    if n in for_wall: return False
    for_wall.add(n);return True
def S10s(): Ds()
def S10(b):
    wallD(b,first(10));u=sm(b,78,79.7);v=sm(b,80,83);look((9.5-1.0*v,-55+5*v,14.5),(0.6,-11,6.6),.62-.03*v,0,.5*bump(b,80,1.2));crowdpose(b,None)
    j=abs(sin(pi*b))*.5 if b>=80 else -.5*sm(b,79.2,79.7)
    nar.pose(pos=(0,-12.4,WH+max(j,0)),hip=(0,0,-.08+min(j,0)),tor=(.12*snap(pi*b)*(b>80),0,-.08*u),head=(0,0,-.3*u),hL=(-.9,-.3,-1.2+3.1*u),hR=(.9,-.3,-1.2+3.1*u));hold(b,u)
def S11s(): Ds()
def S11(b):
    wallD(b,first(11));st=84.1;look((3.4-.3*(b-83),-22.6,7.9),(.1,-13.2,7.6),.60,0,.4*bump(b,st,.8));crowdpose(b,None)
    up=sm(b,83.0,83.7)*(0 if b>=st else 1-max(0,(b-83.85)/.25));k=bump(b,st,.7);s=snap(pi*b) if b>85 else 0
    nar.pose(pos=(0,-12.6,WH),hip=(.15*s,0,-.12-.35*k),tor=(.1*up+.15*s,.1*s,.1*k),head=(0,0,.25),hL=(-1.6,-.4,.4+.5*up),hR=(1.6,-.4,.4+.5*up),fR=(.6,-.45*up,1.25*up),fL=(-.5,0,.5*max(0,s)));back(b)
def S12s(): Ds()
def S12(b):
    wallD(b,first(12));u=(b-86)/4;a=-.7+3.9*(u*.6+.4*sm(u));look((sin(a)*15,-12.4-cos(a)*15,WH+6.2-.8*u),(0,-12.4,WH+1.2),.74,.05*sin(pi*b/2),.1*bump(b%1,0,.4));crowdpose(b,None);dance(nar,1 if b<88 else 3,b+.5,WT);back(b)
def S13s(): Ds(sk=lambda c:c['s']>0 and c['y']<4);on(*BIRD,crack);setm(crack,tl_(1.56,-10.35,6.1))
def S13(b):
    wallD(b,first(13));q=b-90;look((22-.25*q,-13.0+.15*q,10.2),(0,-10.7,9.3),.56-.012*q);crowdpose(b,None);dance(nar,2 if q<3 else 5,b+.5,(0,-13.0,WH),.55);back(b)
    ld=sm(q,0,.9);fl=max(0,q-4.9);P=(.7,-9.2+2.2*(1-ld)+3.2*fl,WH+4.5*(1-ld)**1.5+3.4*fl**1.2);yw=-1.0*sm(q,1.2,1.5)*(1-sm(q,3.0,3.3))+0
    dn=.85*sm(q,1.2,1.6)*(1-sm(q,3.0,3.4));bird(P,.5 if fl==0 else pi,1.0*sm(q,1.2,1.6)*(1-sm(q,3.0,3.3))-.45*sm(q,3.0,3.3)*(fl==0),dn,b*9 if q<.95 or fl>0 else None)
    g=sm(q,1.9,2.5);scl(crack,tl_(1.56,-10.35,7.9-1.95*g),(1,1,max(g,.01)))
def S14s(): Ds();on(line);line.hide_render=False
def S14(b):
    wallD(b,first(14));q=b-96;y0=-13+3*q;look((0,-9+2.6*q,43),(0,-8.9+2.6*q,0),.66,.12*sin(pi*q/3));crowdpose(b,None);dance(nar,2,b+.5,WT,.0);back(b)
    L=.1+34*sm(q,.2,2.8);scl(line,tl_(0,-11.4+L/2,WH+.06),(2.4,L,1));lamp((0,-6,14),0)
def S15s(): Ds()
def S15(b):
    wallD(b,first(15));q=b-99;look((.9-.6*q,-21.0+.5*q,WH+4.9),(0,-12.4,WH+4.5),.50,.05*sin(pi*q));crowdpose(b,None);s=snap(pi*b)
    nar.pose(pos=WT,hip=(.06*sin(pi*b),0,-.1),tor=(.08*sin(pi*b),0,0),head=(.22*sin(pi*b),.1*sin(pi*b),-.05),hL=(-1.3,-.6,1.0+.6*s),hR=(1.3,-.6,1.0-.6*s));back(b)
def S16s(): Ds(sk=lambda c:abs(c['x'])<8)
FZ0,FZ1=102.,103.
def S16(b):
    b0=b;b=b if b<FZ0 else FZ0 if b<FZ1 else FZ0+(b-FZ1);t=max(0,b-FZ0)*BT;f1=first(16)
    look((8.5-1.5*(b-101),-53+1.2*(b-101),14-1.2*max(0,b-FZ0)),(.6,-11,6.6-.5*max(0,b-FZ0)),.60,0,0 if FZ0<=b0<FZ1 else max(.5*bump(b,FZ0-.12,.4),.35*max(0,1-t*.9)*(t>0)))
    if t<=0: wallD(b,f1,allgreen=101.85)
    else:
        for l in LAB: key(l[3],False);key(l[4],False)
        fall(t*1.1)
        for q in POP: o=BYK[q][0];setm(o,bpos(q,95))
    up=sm(b,101,101.6)*(1-max(0,min(1,(b-101.75)/.2)));z=max(WH+3.0*t-9*t*t,1.0);l=z<=1.0;f=1 if l else 0;face(nar,'f_happy' if b0<FZ1+.3 else 'f_shock');w_=sin(16*t)*(1-f)
    if t<=0: nar.pose(pos=(0,-12.6,WH+.9*sin(pi*sm(b,101,101.95))),hip=(0,0,-.1-.4*(1-up)*sm(b,101.75,101.95)),hL=(-1.6,-.2,.6+1.3*up),hR=(1.6,-.2,.6+1.3*up),fR=(.6,-.4*up,1.0*up))
    else: nar.pose(pos=(0,-13-3*min(t,1.3),z-1.0*f),hip=(0,0,-1.1*f),tor=(.2*sin(9*t)*(1-f),0,-.2),hL=(-1.9,-.3,1.2+.5*w_),hR=(1.9,-.3,1.2-.5*w_),fL=(-.7,-.6-.8*f,.3*(1-f)),fR=(.7,-.6-.8*f,0))
    zz=max(WH+2.0+4*t-9*t*t,.9);zipat(tl_(.0-1.8*min(t,1),-12.6+1.2-5*min(t,1.2),zz)@rz(2*t)@rx(3*min(t,1)),.95,500);crowdpose(b,None)
# ---- 17 they stare
def rubble(): fall(9);zipreset()
def S17s(): boy.show('f_meh');girl.show('f_glsmile');nar.show('f_shock');rubble();crowdset(False,False,lambda c:c['y']<-27 or abs(c['x'])<4)
def look_at(c,b,mv=0): return -(-pi/2) if c['s']<0 else -pi/2
def crowdface(b,amp=0,rush=0):
    for c in crowd:
        s=c['s'];x=c['x']*(1-.45*rush)+amp*.8*sin(pi*(b*1.5+c['ph']*2));z=amp*abs(sin(pi*(b*1.2+c['ph'])))*1.1
        setm(c['o'],tl_(x,c['y'],z)@rz((pi/2-.35)*(-s)+c['h']*.4)@rx(.12+amp*.18*sin(pi*(b*2+c['ph'])))@ry(amp*.2*sin(pi*(b*1.5+c['ph']))))
def S17(b):
    b-=106;look((.4*sin(b*.3),-52+.9*b,7.6-.15*b),(0,-22,4.0),.66);crowdface(b);bl=1 if 3.0<b%5<3.3 else 0
    girl.pose(pos=(-3.0,-28.5,0),h=pi/2-.55,hL=(-1.45,-.25,-1.4),head=(0,.1,0));boy.pose(pos=(3.0,-28.5,0),h=-pi/2+.55,head=(0,-.1,.05*sin(b)))
    k=sm(b,1.0,2.0);nar.pose(pos=(0,-24.5,-3.6+2.2*k),head=(0,-.7*sm(b,2.4,2.8)+1.4*sm(b,4.2,4.7),-.05),hL=(-1.5,-.8,.5),hR=(1.5,-.8,.5))
# ---- 18 brawl
def cloud(b,P,R=1):
    P=V(P)
    for i,o in enumerate(puff): a=i*2.4+b*(1.1 if i%2 else -.9);r_=(1.6+1.6*((i*7)%5)/5)*R;scl(o,M.Translation(P+V((cos(a)*r_*1.5,sin(a)*r_*.6,(sin(a*1.7+i)*1.4+.4)*R)))@rz(a)@rx(b+i),(2.2+.7*sin(b*4+i))*R)
    for i,o in enumerate(fist): a=i*pi/3+.6*sin(b*1.3+i);e=(2.6+1.5*abs(sin(pi*(b*1.5+i*.37))))*R;setm(o,M.Translation(P+V((cos(a)*e*1.3,-1.4,sin(a)*e+.4)))@ry(pi/2-a))
    for i,o in enumerate(balls): f=(b*.55+i*.173)%1;a=i*2.1;scl(o,M.Translation(P+V((cos(a)*(1+7*f),-2*f,1+(4+i%3)*f*4*(1-f)+.4)))@rx(b*5+i),.7)
def S18s(): boy.show('f_mad');girl.show('f_glangry');rubble();crowdset(False,True,lambda c:c['y']<-25 or (abs(c['x'])<9 and c['y']<-15));on(*puff,*fist,*balls)
def S18(b):
    I2=SB('i2');g=b<I2;a=b;talk=int(b*3.2)%2;face(girl,('f_glangry' if talk else 'f_glmad') if g else 'f_glmad');face(boy,'f_mad' if g else ('f_angry' if talk or b>I2+2.4 else 'f_mad'))
    u=sm(b,I2-.35,I2+.1);q=b-113;look((-2.0+4.0*u,-43.6+.12*q,5.2),(-.9+1.8*u,-29,4.3),.52,.04*(1-2*u),.10*bump(b%1,0,.5));crowdface(b,1,.55);cloud(b,(0,-20,4.2))
    j=abs(sin(pi*b))*.35
    girl.pose(pos=(-1.9,-29.4,j if g else 0),h=pi/2-.75,tor=(0,0,.22 if g else -.12),head=(.08*sin(pi*b*2),0,0),hR=(1.0,-1.3-.25*sin(pi*b*2),.35) if g else (1.5,-.4,-.9),hL=(-1.5,-.5,-.6))
    boy.pose(pos=(1.9,-29.4,0 if g else j),h=-pi/2+.75,tor=(0,0,-.15 if g else .15),head=(.08*sin(pi*b*2),0,0),hL=(-1.5,-.4,-.9) if g else (-1.7,-.3,1.3+.3*sin(pi*b*2)),hR=(1.5,-.4,-.9) if g else (1.7,-.3,1.3-.3*sin(pi*b*2)))
# ---- 19 70 snaps
def S19s(): girl.show('f_glangry');rubble();crowdset(False,True,lambda c:c['y']<-24 or (abs(c['x'])<9 and c['y']<-15));on(*puff,*fist,*balls,b70,rod,*half,*pile)
def S19(b):
    b-=120;hit=1.0;look((.6,-47+.4*b,6.4),(.35,-30,4.6),.70,0,.45*bump(b,hit,.8));crowdface(b,1,.55);cloud(b,(1,-19,4.2));face(girl,'f_glangry' if b<hit+.35 else 'f_glsleep' if 0 else 'f_glmad')
    th=-.35-.25*sm(b,0,.55)+1.95*max(0,min(1,(b-.6)/.4))**2;Pv=V((-1.0,-31.2,4.6 if b<hit else 4.2));m=M.Translation(Pv)@ry(th);k=max(0,min(1,(b-.6)/.4))
    girl.pose(pos=(-1.9,-29.8,0),h=.35,tor=(.18*k,0,.1+.15*k),hR=(.9,-1.3,.9-.7*k),hL=(-.2,-1.35,.7-.7*k),head=(0,-.2,0));setm(rod,m@tl_(0,0,1.0))
    setm(b70,m@tl_(0,-.15,3.3));key(b70,b<hit);t=max(0,b-hit)*BT
    for s,o in zip((-1,1),half): setm(o,tl_(1.5+s*(.75+2.4*t),-31.6-2.5*t,4.0+8.5*t-8.5*t*t+(.4 if s>0 else 0)*t)@ry(s*2.2*t+ .15*s));key(o,b>=hit)
# ---- 20 nowhere to live, 21 smug
def Es(): rubble();crowdset(False,True,lambda c:c['y']<-22 or (abs(c['x'])<9 and c['y']<-15));on(*seats,*puff,*fist,*balls,zipb)
def S20s(): nar.show('f_sad');Es()
def sitp(b,sad,pat=0):
    nar.pose(pos=(0,-39.9,.1),hip=(0,0,-.55),tor=(0,0,.06+.10*sad),head=(.08*sin(pi*b/4)*sad+.10*(1-sad),.12*(1-sad),.05+.22*sad-.05*(1-sad)),hL=(-1.0,-1.35,-.75),hR=(1.0,-1.35,-.75+.55*pat),fL=(-.7,-1.5,0),fR=(.7,-1.5,0),sit=True)
    zipat(tl_(0,-41.5,2.15)@rz(.12),.62,260)
def S20(b): b-=123;look((.8-.05*b,-53.5+.2*b,6.3),(0,-37,4.5),.70);crowdface(b,1,.5);cloud(b,(0,-20,4.6),1.25);sitp(b,1)
def S21s(): nar.show('f_sad');Es()
def S21(b):
    k1=SB('k1');u=sm(b,129,141);sw=k1+.4;face(nar,'f_sad' if b<sw else 'f_smug');s=1-sm(b,sw-.3,sw+.6);P=.5*(1-abs(((b-137.6)%1)*2-1)) if 137.6<b<139.6 else 0
    look((.7-.7*u,-52.6+4.9*u,6.2-.9*u),(0,-39.6,4.35+.25*u),.62-.06*u);crowdface(b,1,.5);cloud(b,(0,-20,4.6),1.25);sitp(b,s,P)
SH=SHT
NI=(.55,.30,(.5,.65,1),(.10,.17,.42));DN=(2.0,.42,(1,.82,.62),(.30,.40,.75));LT={3:NI,4:(1.2,.45,(.7,.8,1),(.2,.3,.6)),5:(2.2,.7,(.7,.8,1),(.2,.3,.6)),17:(3.0,.8,(1,.85,.65),(.75,.65,.5)),**{n:DN for n in range(10,17)}}
def prep(n):
    global FR
    for o in list(bpy.data.objects)+[cam]:
        if o.animation_data:o.animation_data_clear()
    for a in list(bpy.data.actions): bpy.data.actions.remove(a)
    for h in HERO:h.hide()
    for o in PROPS+NEW:o.hide_render=True
    for q,v in BYK.items(): v[0].hide_render=False;v[0].color=(*BASE[q],1)
    for o,g,c_ in swap:o.color=(*g,1)
    for_wall.clear();podat(None);deskat(None);zl.energy=0;seat.hide_render=True;spot.energy=0
    e,w_,sc_,bc=LT.get(n,(4.2,.75,(1,.93,.8),(.42,.62,.95)));sun.energy=e;sun.color=sc_;bg.inputs[0].default_value=(*bc,1);bg.inputs[1].default_value=w_
    FR=0;globals()[f'S{n}s']()
def run(n,frames=None):
    global FR
    import time;prep(n);a,b=fr(SH[n][0]),fr(SH[n][1])
    if frames:
        ks=sorted({f+d for f in frames for d in(-1,0,1)})
        for FR in ks: globals()[f'S{n}'](FR/FPS/BT)
        for f in frames: sc.frame_set(f);r.use_overwrite=True;r.filepath=f'{W}/test/{f:04d}';t=time.time();bpy.ops.render.render(write_still=True);print('T',n,f,round(time.time()-t,2),flush=True)
    else:
        for FR in range(a-1,b+1): globals()[f'S{n}'](FR/FPS/BT)
        sc.frame_start,sc.frame_end=a,b-1;sc.frame_step=int(os.environ.get('STEP','1'));r.filepath=W+'/fr/';t=time.time();bpy.ops.render.render(animation=True);print('SHOT',n,b-a,round(time.time()-t,1),flush=True)
