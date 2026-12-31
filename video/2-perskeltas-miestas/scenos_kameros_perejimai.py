# preview 4: neighbouring shots share one camera path (and lights, and poses where the same person stays in place)
GB=0;CAM=None;POSE={}
_look=look;_pose=Char.pose
def look(p,t,fov,roll=0,sh=0):
    global CAM;CAM=(V(p),V(t),fov,roll,sh);_look(p,t,fov,roll,sh)
def _pp(s,**k): POSE[id(s)]=k;_pose(s,**k)
Char.pose=_pp
DEF=dict(h=0,hip=(0,0,0),tor=(0,0,0),head=(0,0,0),hL=(-1.45,-.25,-1.5),hR=(1.45,-.25,-1.5),fL=(-.5,0,0),fR=(.5,0,0),pos=(0,0,0))
def mixpose(ch,a,b,u):
    o={k:(d+0 if 0 else (lambda x,y:x+(y-x)*u if not hasattr(x,'__len__') else lerp3(x,y,u))(a.get(k,d),b.get(k,d))) for k,d in DEF.items()};ch.pose(**o,sit=(a if u<.5 else b).get('sit',False))
# from, to, beat, before, after, detour of the camera (x,y,z), people whose pose is carried over
TR=[(1,2,10.5,.55,.75,(0,0,-1),()),(2,3,14.4,.8,.8,(0,-7,4.5),()),(3,4,19.3,.7,.7,(0,0,2),()),(4,5,24.6,.7,.8,(0,-4,2.5),()),(5,6,35.2,.8,.9,(2,-3,1),()),(6,7,50,.45,.6,(0,0,0),(nar,)),(7,8,62.2,.7,.8,(0,-3,0),()),
 (8,22,66.3,.4,.4,(0,-1.5,0),()),(22,23,74,.4,.4,(0,-3,0),()),(23,24,77,.4,.4,(0,-3,0),()),(24,25,81.5,.4,.4,(0,-3,0),()),(25,26,84.6,.6,.7,(0,-3,1.5),()),(26,9,90.4,.7,.7,(0,-5,3),()),(9,10,97,1.75,0,(0,-1.0,-.6),(nar,)),
 (16,17,121,.7,.8,(0,0,0),()),(17,18,124,.45,.5,(0,-1,.5),(girl,boy)),(18,19,127,.4,.5,(0,-1,0),(girl,)),(19,21,130,.4,1.1,(0,0,1.2),())]
SMP={}
def sampled(n,b):
    k=(n,round(b,3))
    if k not in SMP:
        globals()[f'S{n}'](b);SMP[k]=(CAM,{c:dict(POSE.get(id(c),{})) for c in HERO})
    return SMP[k]
def lights(n):
    e,w_,sc_,bc=LT.get(n,(4.2,.75,(1,.93,.8),(.42,.62,.95)));d=10<=n<=16
    return (e,w_,*sc_,*bc,*((1.05,-.55,-.35) if d else (.75,-.45,.35)),14000 if d else 0)
def setlights(v):
    sun.energy=v[0];sun.color=v[2:5];bg.inputs[1].default_value=v[1];bg.inputs[0].default_value=(*v[5:8],1);so.rotation_euler=v[8:11];spot.energy=v[11]
    spo.location=(-6,2,WH+14);spo.rotation_euler=(V((0,-12.4,WH+3))-spo.location).to_track_quat('-Z','Y').to_euler()
    for o,p in((sun,'energy'),(sun,'color'),(bg.inputs[1],'default_value'),(bg.inputs[0],'default_value'),(so,'rotation_euler'),(spot,'energy')): o.keyframe_insert(p,frame=FR)
def ease(x): x=min(max(x,0),1);return x*x*x*(x*(6*x-15)+10)
def presample(n,bs):
    global FR;SMP.clear();FR=0
    for A,B_,t,wa,wb,arc,ch in TR:
        if n in(A,B_):
            for b in bs:
                if t-wa-.12<b<t+wb+.12: sampled(A,b);sampled(B_,b)
    if n==17: sampled(16,120.95)
    if n==21: sampled(19,129.95)
POST={}
def frame_(n,b):
    global GB;GB=b;globals()[f'S{n}'](b);Lg=lights(n);cam_=CAM
    for A,B_,t,wa,wb,arc,ch in TR:
        if n in(A,B_) and t-wa<b<t+wb+(.12 if wb==0 else 0):
            u=ease((b-t+wa)/(wa+wb));(ca,pa),(cb,pb)=sampled(A,b),sampled(B_,b);s=sin(pi*u)
            cam_=(ca[0].lerp(cb[0],u)+V(arc)*s,ca[1].lerp(cb[1],u),ca[2]+(cb[2]-ca[2])*u,ca[3]+(cb[3]-ca[3])*u,ca[4]*(1-u)+cb[4]*u);_look(*cam_)
            for c in ch: mixpose(c,pa[c],pb[c],u)
            Lg=tuple(x+(y-x)*u for x,y in zip(lights(A),lights(B_)))
    setlights(Lg)
    if n in POST:POST[n](b)
# --- the same town stays in place while the camera travels
def standin(who):
    wallrest();on(*bd,*poles)
    for i,s in enumerate((-1,1)):
        x=s*3.35
        for j in(0,1): setm(poles[i*2+j],tl_(x+(j-.5)*3.9,-16.95,3.8))
        setm(bd[i],tl_(x,-17,5.2) if i==0 else tl_(x+.4,-18.6,.12)@rz(.3)@FLAT)
    if who: nar.show('f_smile');nar.pose(pos=(0,-13.7,WH-1.62),head=(0,0,.12),hR=(1.45,-.35,-1.0),hL=(-1.45,-.35,-1.0),fL=(-.5,-1.35,.25),fR=(.5,-1.35,.25),sit=True)
_set={n:globals()[f'S{n}s'] for n in(2,3,4,5,8,22,23,24,25,26,17,21)}
def S2s(): _set[2]();standin(1)
def S3s(): _set[3]();standin(1)
def S4s(): _set[4]();standin(1);setm(cal,tl_(23.2,-11.6,5.2)@rz(-.2));on(cal)
def S5s(): _set[5]();deskat(PR);on(*crum);nar.show('f_smile');nar.pose(pos=(0,-13.7,WH-1.62),head=(0,.3,.12),hR=(1.45,-.35,-1.0),hL=(-1.45,-.35,-1.0),fL=(-.5,-1.35,.25),fR=(.5,-1.35,.25),sit=True)
for _n in(8,22,23,24,25,26): globals()[f'S{_n}s']=(lambda f:lambda:(f(),wallrest()))(_set[_n])
# --- glances: the camera swings with his head
_g6=S6
def S6(b):
    _g6(b);T=lambda k:tl5.VS[k]/BT;L=sm(b,T('d2')+.7,T('d2')+1.5)*(1-sm(b,T('d3')-.1,T('d3')+.7));Rr=sm(b,T('d3')+.1,T('d3')+1.1)*(1-sm(b,T('d4')-.1,T('d4')+.7));p,t,f,ro,sh=CAM;k=Rr-L;look(p+V((-2.6*k,0,.8*abs(k))),t+V((2.9*k,0,-.5*abs(k))),f+.16*abs(k),ro+.05*k,sh)
# --- the screen spins like a card, the page changes while its back is showing
def flip(): return 2*pi*sum(ease((GB-t+.42)/.84) for t in(66.3,74,77,81.5))
def _card(fn):
    def g(*a,**k):
        r_=fn(*a,**k);f=flip()%(2*pi)
        if .001<f<2*pi-.001:
            P=bezel.location.copy();R=tl_(*P)@rz(f)@tl_(*-P)
            for o in [bezel]+ug+[x for v in PG.values() for x in v]: 
                m=o.rotation_quaternion.to_matrix().to_4x4();m.translation=o.location;setm(o,R@m)
        return r_
    return g
scr=_card(scr);page_=_card(page_)
# --- "it had notes" on top of the wall, then one pull-out into the dance
red=ob(boxmesh(1.25,.08,1.67,0,mat('mnred',img='nred',emit=.35),'fit'));NEW.append(red)
def S9s(): zipreset();nar.show('f_smug');crowdset(False,False);wallrest();on(red,pen,tipo)
def _S9(b):
    N4=SB('f4');n_=sm(b,N4-.05,N4+.4);s=sin(pi*b/2);face(nar,'f_shock' if N4+.1<=b<87.1 else 'f_smug' if b<87.1 else 'f_happy')
    nar.pose(pos=(0,-12.4,WH),hip=(.12*s,0,-.08),tor=(.07*s*(1-n_),-.15*(1-n_),-.10*(1-n_)+.10*n_),head=(.14*s*(1-n_),.12*(1-n_),-.10+.25*n_),hL=lerp3((-1.25,-.85,-.95),(-.35,-1.5,-.15),n_),hR=lerp3((.45,-.98,.05+.08*sin(b*pi*2)),(1.55,-.6,.5),n_))
    q=b-81.4;pg=nar.p['hL'].location;C1=(V((1.9-.25*q,-21.2+.35*q,WH+5.0)),V((0,-12.6,WH+4.4)),.62);C2=(V((.1,-19.8,WH+3.7)),V((-.3,-13.2,WH+3.5)),.60)
    look(C1[0].lerp(C2[0],n_),C1[1].lerp(C2[1],n_),C1[2]+(C2[2]-C1[2])*n_,.04*(1-n_),.12*bump(b,N4+.3,.5))
S9=_si(_S9)
def p9(b):
    gear(b-tl5.SHIFT,0,0);m=note[0].rotation_quaternion.to_matrix().to_4x4();m.translation=note[0].location;setm(red,m);w_=b>96.6;key(pen,b>94.3);key(tipo,b>94.3);key(note[0],w_);key(red,not w_)
    g=sm(b,95.6,97);v=b>95.5
    if v: coach(b-tl5.SHIFT,(0,-12.6+2.2*(1-g),WH),3.2+4.4*g,max(.05,g),0)
    key(zipb,v)
    if not v:
        for o in tips:key(o,False)
        zl.energy=0
POST[9]=p9
# --- wall break to fight: same camera, same rubble, he and the box are still there
def S17s():
    _set[17]();nar.show('f_shock');on(zipb)
def p17(b):
    q=b-121;pz=SMP[(16,120.95)][1][nar];nar.pose(**pz);v=q<1.7
    if v: coach(82+q,(0,-14,WH-.5),9.2+7*max(0,q)**2,1.15,8)
    else:
        for o in tips:key(o,False)
    key(zipb,v);g=1-sm(q,.6,1.8)
    for (r_,k),x in BYK.items():
        if k<18: x[0].color=(*[p+(c-p)*g for p,c in zip(BASE[(r_,k)],GREEN)],1);x[0].keyframe_insert('color',frame=FR)
POST[17]=p17
# --- fight to ending: pull back, he sits up into the picture
def p21(b):
    r_=1-sm(b,130,130.8)
    if r_>0:
        k=dict(POSE[id(nar)]);p=k['pos'];k['pos']=(p[0],p[1],p[2]-3.4*r_);nar.pose(**k);setm(zipb,tl_(0,-41.5,2.15-3.4*r_)@rz(.12))
POST[21]=p21
_prep=prep
def run(n,frames=None):
    global FR
    import time;a,b=fr(SH[n][0]),fr(SH[n][1]);ks=sorted({f+d for f in frames for d in(-1,0,1)}) if frames else list(range(a-1,b+1))
    for f in RNG or (): pass
    if RNG and not frames: a,b=fr(SH[n][0]+(SH[n][1]-SH[n][0])*RNG[0]),fr(SH[n][0]+(SH[n][1]-SH[n][0])*RNG[1]);ks=list(range(a-1,b+1))
    t=time.time();presample(n,[f/FPS/BT for f in ks])
    for d in(sun,spot,w.node_tree):
        if d.animation_data:d.animation_data_clear()
    prep(n)
    for FR in ks: frame_(n,FR/FPS/BT)
    if frames:
        for f in frames: sc.frame_set(f);r.use_overwrite=True;r.filepath=f'{W}/test/{f:04d}';bpy.ops.render.render(write_still=True)
    else: sc.frame_start,sc.frame_end=a,b-1;r.filepath=W+'/fr/';bpy.ops.render.render(animation=True);print('SHOT',n,b-a,round(time.time()-t,1),flush=True)
RNG=None
# the girl and the bricks from the fight stay in the picture; she jumps back into the cloud
def S21s(): _set[21]();girl.show('f_glangry');on(*pile)
def p21b(b):
    p21(b);k=dict(sampled(19,129.95)[1][girl]);g=sm(b,130.3,131.5);p=k['pos'];k['pos']=(p[0]+1.5*g,p[1]+11*g,p[2]+2.6*sin(pi*g)-1.0*g);girl.pose(**k)
    for o in girl.objs():
        if o not in girl.faces.values() or o is girl.faces['f_glangry']:key(o,g<1)
POST[21]=p21b
