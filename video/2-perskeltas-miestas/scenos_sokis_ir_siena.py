# preview 2: overrides on top of shots3.py
_O={n:globals()[f'S{n}'] for n in range(1,22)}
def warp(n,xs,ys):
    def f(b):
        i=0
        while i<len(xs)-2 and b>xs[i+1]:i+=1
        _O[n](ys[i]+(b-xs[i])*(ys[i+1]-ys[i])/(xs[i+1]-xs[i]))
    globals()[f'S{n}']=f
warp(1,(0,3.5,8,8.7,10),(0,4,9,10.1,12));warp(2,(10,13.5),(12,16));warp(3,(13.5,17.5),(16,21));warp(4,(17.5,20.2,22.5),(21,24,27))
warp(5,(22.5,26,27.6,31.2,32),(27,31,32.5,35.75,37));warp(6,(32,37.5),(38,45));warp(7,(37.5,38.75,43,49),(45,46.25,50.2,57.5));warp(8,(49,50.7,52),(58,61.5,66))
warp(19,(88,91),(120,123));warp(21,(91,104),(129,142))
def S9(b):
    N4=SB('f4');red=b>=N4;face(nar,'f_shock' if b>=N4+.2 else 'f_smug');P=scr(b,13 if red else 12,lean=.6*sm(b,N4+.6,N4+2))
    u=sm(b,N4,N4+.3);look(P+V((1.2-1.2*u,-11.5-6*u,5.2-3.2*u)),P+V((0,0,4.6-3.4*u)),.58+.16*u,0,.3*bump(b,N4+.05,.8))
# ---- the dance
TT=[58,60,62,64,66,68,72,74,76.4]
tips=[ob(boxmesh(4.7,.14,3.2,0,mat(f'mt{i}',img=f'tip{i}',emit=.55),'fit')) for i in range(9)]
note=[ob(boxmesh(1.25,.08,1.67,0,mat(f'mn{i}',img=f'note{i}',emit=.3),'fit')) for i in range(9)]
pen=box(.24,.24,1.9,hx('ffc62e'),bev=.05);tipo=box(.17,.17,.3,hx('2a2320'),bev=.05)
NEW+=tips+note+[pen,tipo]
POP.clear();POP[(4,0)]=60.5
for j,q in enumerate(dict.fromkeys(_c2)):
    if j<10:POP[q]=64+j*.45
def st_(b): return max(0,sum(b>=t for t in TT)-1)
def lerp3(a,b,u): return tuple(x+(y-x)*u for x,y in zip(a,b))
def snapb(b):
    n=math.floor(b);u=b-n;x=min(u/.34,1)-1;e=1+2.7*x**3+1.7*x*x;c=1 if n%2 else -1;return c*(2*e-1),math.exp(-5*u),u
def groove(b,kind='A',P=WT,h=0,amp=1):
    s,k,u=snapb(b);p=dict(pos=P,h=h);U=(s+1)/2;j=.16*sin(b*8*pi)*(1-min(max(U,0),1));sp,sn=max(s,0),max(-s,0)
    lo_=(-.15+j,-1.45,-.25);cl=(-.75,-1.3,-.35)
    if kind=='A': # hips and chest thrown side to side, hard stop on every beat
        p.update(hip=(.50*s*amp,-.1*k,-.22-.32*k),tor=(-.40*s*amp,.42*s*amp,.10+.12*k),head=(.42*s*amp,-.30*s,.22*k-.10),hR=lerp3(lo_,(1.55,-.55,1.65),U),hL=lerp3(cl,(-1.5,-.9,.15),U),fL=(-.75,-.25*sp,.45*sp),fR=(.75,-.25*sn,.45*sn))
    if kind=='B': # knee up, opposite fist across the face, hop
        z=.75*sin(pi*min(u/.62,1))*amp;p['pos']=(P[0]+.25*s,P[1],P[2]+z)
        p.update(hip=(-.2*s,.1,-.10-.35*k),tor=(.24*s,-.40*s,-.18),head=(-.25*s,.35*s,-.12+.2*k),hR=lerp3((1.5,-.45,1.75),(.35,-1.45,.95),U),hL=lerp3((-.55,-1.4,.55),(-1.6,-.6,.35),U),fL=(-.5,-.95*sp,1.55*sp),fR=(.5,-.95*sn,1.55*sn))
    if kind=='W': # writing hard, whole body in it
        p.update(hip=(.22*s,0,-.25-.2*k),tor=(-.14*s,.10*s,.20),head=(.24*s,0,.30+.18*k),hR=(-.10+.5*sin(b*4*pi)*.6,-1.5,-.15+.2*sin(b*8*pi)),hL=cl,fL=(-.75,0,.3*sp),fR=(.75,0,.3*sn))
    nar.pose(**p);return s,U
def gear(b,wr,k=None):
    """clipboard in the left hand, giant pencil in the right; wr=1 writing"""
    k=st_(b) if k is None else k;c=nar.p['chest'].rotation_quaternion.to_matrix().to_4x4();L=nar.p['hL'].location;Rh=nar.p['hR'].location
    m=M.Translation(L)@c@tl_(-.05,-.42,.25)@rx(-.18)@ry(.10)
    for i,o in enumerate(note):setm(o,m);key(o,i==k)
    tp=m@V((.1+.28*sin(b*4*pi),-.08,.42-.11*k));d1=(tp-Rh).normalized();d2=(c.to_3x3()@V((.25,-.25,1))).normalized();d=(d1*wr+d2*(1-wr));d=d.normalized() if d.length>.01 else d2
    q=frame(-d,V((0,1,.01))).to_4x4();setm(pen,M.Translation(Rh+d*.55)@q);setm(tipo,M.Translation(Rh+d*1.6)@q)
def coach(b,P=(0,-12.6,WH),h=7.6,s=1,k=None):
    k=st_(b) if k is None else k;t0=TT[k];pp=1+.28*bump(b,t0,.5);hit=.25*max(0,1-(b%1)*3);yaw=math.atan2(co.location.x-P[0],-(co.location.y-P[1]))
    C=V(P)+V((.35*sin(b*pi/2),0,h+.25*sin(b*pi)+hit));R=rz(yaw)
    for i,o in enumerate(tips):scl(o,M.Translation(C)@R@ry(.05*sin(b*pi)),pp*s);key(o,i==k)
    zipat(M.Translation(C+V((0,0,2.75*s+.2*hit)))@rz(b*.9),(.95+.25*bump(b,t0,.6))*s,0);zlo.location=C+V((0,-1.5,-1.2));zlo.keyframe_insert('location',frame=FR);zl.energy=260;zl.color=(1,.8,.5) if k<8 else (.4,1,.5)
def Dn(sk=lambda c:False,fc='f_happy'): Ds(fc,sk);on(pen,tipo)
def beatz(b,a=.045): return 1-a*math.exp(-6*(b%1))      # zoom punch on every beat
def S10s(): Dn()
def S10(b): # low hero angle, wide lens, creeping in
    wallD(b,first(10));q=b-58;look((2.7-1.0*q,-25.2+.9*q,8.9-.1*q),(0,-12.4,13.7),1.02*beatz(b),.16-.08*q,.6*bump(b,58,.8));crowdpose(b,None)
    s,U=groove(b,'A');gear(b,1-U);coach(b)
def S11s(): Dn()
def S11(b): # the page, close
    wallD(b,first(11));q=b-62;groove(b,'W');gear(b,1);L=note[0].location;look(L+V((1.6-1.2*q,-6.0+.5*q,1.3-.3*q)),L+V((.55,0,.45)),.66*beatz(b,.06),-.14+.12*q,.06);crowdpose(b,None);coach(b)
def S12s(): Dn()
def S12(b): # fast rising orbit, bricks leaving
    wallD(b,first(12));u=(b-64)/4;a=-1.15+2.3*sm(u,-.1,1.1);R_=17-2.5*sin(pi*u);look((sin(a)*R_,-12.4-cos(a)*R_,WH+.6+5.5*u),(0,-12.4,WH+4.3),.92*beatz(b),.16*sin(pi*(b-64)/2),.25*bump(b%1,0,.35));crowdpose(b,None)
    s,U=groove(b,'B');gear(b,0);coach(b)
def S13s(): Dn(lambda c:c['s']>0 and c['y']<4);on(*BIRD,crack)
def S13(b): # telephoto side view with the bird
    wallD(b,first(13));q=(b-68)*1.5;look((30-.5*q,-13.2+.25*q,9.0),(0,-10.6,11.7),.60*beatz(b,.03),.03);crowdpose(b,None);s,U=groove(b,'A',(0,-12.1,WH),.75);gear(b,1-U);coach(b,(0,-11.9,WH))
    ld=sm(q,0,.9);fl=max(0,q-4.9);P=(.7,-7.9+2.2*(1-ld)+3.2*fl,WH+4.5*(1-ld)**1.5+3.4*fl**1.2);ba=sm(q,3.0,3.3)
    bird(P,.5 if fl==0 else pi,1.0*sm(q,1.2,1.6)*(1-ba)-.45*ba*(fl==0),.85*sm(q,1.2,1.6)*(1-sm(q,3.0,3.4)),b*13 if q<.95 or fl>0 else None)
    g=sm(q,1.9,2.5);scl(crack,tl_(1.56,-10.35,7.9-1.95*g),(1,1,max(g,.01)))
def S14s(): Dn()
def S14(b): # face, whip-tilted, half speed cuts
    wallD(b,first(14));q=b-72;sd=1 if b<73 else -1;look((sd*(4.6-1.2*(q%1)),-22.0,WH+(2.2 if sd>0 else 7.5)),(0,-12.6,WH+6.4),.96*beatz(b,.08),sd*.22,.08);crowdpose(b,None)
    s,U=groove(b*1.0,'A',amp=1.15);gear(b,1-U);coach(b,h=7.8)
def S15s(): Dn()
def S15(b): # everything stops: one comma
    wallD(b,first(15),allgreen=76.4);q=b-74;u=sm(b,74,78);look((.0,-37+5.5*u,11.0+.8*u),(0,-12.4,11.9+.9*u),.66-.06*u,.0,.12*bump(b,76.4,.6));crowdpose(b,None)
    a=sm(b,75.4,75.75)*(1-sm(b,75.85,76.2));k_=sm(b,76.9,77.6);d=1-max(0,(b-77.75)/.25)
    nar.pose(pos=(0,-12.4,WH+1.6*sin(pi*.5*k_)*(d if b>77.75 else 1)),hip=(0,.05,-.12),tor=(-.10*(1-k_),.1*(1-k_),.12-.3*k_),head=(.12*(1-k_),0,.25*(1-k_)-.3*k_),hR=lerp3(lerp3((1.3,-.8,1.3),(-.1,-1.45,-.35),a),(1.2,-.2,2.1),k_),hL=lerp3((-.85,-1.3,-.25),(-1.2,-.2,2.0),k_),fL=(-.5,-.3*k_,.8*k_*d),fR=(.5,-.3*k_,.8*k_*d))
    gear(b,a);coach(b,h=7.6+1.7*k_)
def S16s(): Dn(lambda c:abs(c['x'])<8);on(line)
def S16(b): # the drop
    t=max(0,b-78)*BT;first(16);z=max(WH+3.6*t-9*t*t,1.0);f=1 if z<=1.0 else 0;v=t/1.55
    look((5.5-3*v,-34-9*sm(v,0,.6),6.0+3.0*v),(0,-12,9.0-2.2*v),.86,.10*(1-v),1.0*max(0,1-t*1.3)**1.5)
    for l in LAB: key(l[3],False);key(l[4],False)
    fall(t*1.25);line.hide_render=True
    for q in BYK: 
        if q[1]<18: BYK[q][0].color=(*GREEN,1)
    for q in POP: setm(BYK[q][0],bpos(q,74))
    w_=sin(18*t)*(1-f);face(nar,'f_happy' if t<.5 else 'f_shock')
    nar.pose(pos=(0,-13-3*min(t,1.3),z-1.0*f),hip=(0,0,-1.1*f),tor=(.25*sin(9*t)*(1-f),0,-.2),hL=(-1.8,-.3,1.4+.5*w_),hR=(1.8,-.3,1.4-.5*w_),fL=(-.7,-.6-.8*f,.4*(1-f)),fR=(.7,-.6-.8*f,0));gear(b,0);coach(b,(0,-14,WH-.5*v),9.2,1.15,8);crowdpose(b,None)
# ---- straight into the fight
def S17s(): boy.show('f_angry');girl.show('f_glangry');rubble();crowdset(False,True,lambda c:c['y']<-25);on(*puff,*fist,*balls)
def S17(b): # both halves charge, cloud bursts where they meet
    q=b-82;r_=sm(q,0,1.25);k=sm(q,1.0,1.4)*(1+.25*bump(q,1.3,.7));look((-1.5+q,-52+1.6*q,5.0),(0,-24,5.0),.74,.06*(1-q),.5*bump(q,1.1,.9))
    crowdface(b,1,-.35+1.0*r_);cloud(b,(0,-25,4.0),.02+1.25*k);j=abs(sin(pi*b*1.5));sw=.8*sin(pi*b*3)
    for ch,s in((girl,-1),(boy,1)): ch.pose(pos=(s*(6.2-5.2*r_),-29+3.0*k,.7*j),h=-s*(pi/2-.45),tor=(0,0,.30),hL=(-1.3,-.9,1.5+sw),hR=(1.3,-.9,1.5-sw),fL=(-.5,-.7*sin(pi*b*3),.3*j),fR=(.5,.7*sin(pi*b*3),.3*j))
def S18s(): boy.show('f_angry');girl.show('f_glangry');rubble();crowdset(False,True,lambda c:c['y']<-26 or (abs(c['x'])<6 and c['y']<-15));on(*puff,*fist,*balls,*p70s[:2])
def S18(b): # they pop out of the cloud, swat with rolled essays, get pulled back
    q=b-85;look((2.0-1.5*q,-44+.6*q,4.0),(0,-27,4.6),.66*beatz(b,.05),-.10+.07*q,.22*bump(b%1,0,.5));crowdface(b,1,.6);cloud(b,(0,-24.5,4.4),1.15)
    for ch,s,p in((girl,-1,0),(boy,1,1)):
        x,k,u=snapb(b+p);o=(x+1)/2;ch.pose(pos=(s*(1.0+1.5*o),-29.2+1.6*(1-o),.9*(1-o)+.35*k),h=-s*(pi/2-.7),tor=(s*.25*(1-o),0,.35*o-.2),head=(.15*sin(b*6),0,0),hL=(-1.4,-.7,1.6-1.9*o),hR=(1.4,-.8,1.7-2.2*o),fL=(-.6,-.5*o,.6*(1-o)),fR=(.6,0,0))
        setm(p70s[p],M.Translation(ch.p['hR'].location+V((0,-.2,.6)))@ry(s*(.5+1.2*o))) 
