import time
from laikai import LAND
from bisect import bisect_right
def cr(K):  # smooth curve through (t, values...) without overshoot
    ts=[k[0] for k in K];vs=[k[1:] for k in K];n=len(K);m=[]
    for i in range(n):
        r_=[]
        for j in range(len(vs[0])):
            if i in(0,n-1): r_.append(0);continue
            a=(vs[i][j]-vs[i-1][j])/(ts[i]-ts[i-1]);b=(vs[i+1][j]-vs[i][j])/(ts[i+1]-ts[i]);r_.append(0 if a*b<=0 else 2*a*b/(a+b))
        m.append(r_)
    def f(t):
        t=min(max(t,ts[0]),ts[-1]);i=min(bisect_right(ts,t)-1,n-2);h=ts[i+1]-ts[i];u=(t-ts[i])/h
        return [(2*u**3-3*u*u+1)*vs[i][j]+(u**3-2*u*u+u)*h*m[i][j]+(3*u*u-2*u**3)*vs[i+1][j]+(u**3-u*u)*h*m[i+1][j] for j in range(len(vs[0]))]
    return f
def lerp3(a,b,u): return tuple(x+(y-x)*u for x,y in zip(a,b))
def ease(x): x=min(max(x,0),1);return x*x*x*(x*(6*x-15)+10)
# ---- the pen: origin at the tip, z up
RED_=hx('e01f2d');SIL=hx('d5d9df')
def cone(r1,r2,h,c,z):
    bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=24,radius1=r1,radius2=r2,depth=h);me=bpy.data.meshes.new('cn');bm.to_mesh(me);bm.free();me.materials.append(OC)
    for p in me.polygons:p.use_smooth=len(p.vertices)==4
    return (ob(me,c),V((0,0,z)))
PEN=[cone(.10,.30,.7,hx('30323a'),.35),cone(.30,.98,1.7,SIL,1.55),(box(2.06,2.06,.45,SIL,bev=.12),V((0,0,2.55))),(box(2.0,2.0,7.4,RED_,bev=.22),V((0,0,6.4))),(box(2.1,2.1,.4,SIL,bev=.1),V((0,0,10.2))),(box(1.7,1.7,1.1,hx('8f0f1b'),bev=.2),V((0,0,10.9))),(box(.22,.6,3.4,SIL,bev=.08),V((-1.18,0,8.9)))]
PF={}
for f in('f_angry','f_mad','f_shock','f_happy','f_flat','f_smug'):
    PF[f]=plane(f,2.0,2.0,0);PF[f].data.materials[0]=mat('p'+f,img=f,alpha=True,rough=.5)
# white patch behind the face so the eyes read on red
patch=box(1.78,.1,1.7,hx('ffe9df'),bev=.05)
def penat(m,f,th=0):
    for o,p in PEN:setm(o,m@tl_(*p))
    F=m@tl_(0,-1.0,7.0)@ry(th);setm(patch,F);F=F@tl_(0,-.075,.0)
    for k,o in PF.items():setm(o,F);key(o,k==f)
sg=[(img(f's{i}',3.9,2.65,.14,.3),box(.3,.3,3.0,hx('6b4a30'),bev=.04)) for i in range(3)]
cu=bpy.data.curves.new('com','FONT');cu.body=',';cu.size=7;cu.extrude=.32;cu.bevel_depth=.06;_o=bpy.data.objects.new('com',cu);col.objects.link(_o);bpy.context.view_layer.update()
cme=bpy.data.meshes.new_from_object(_o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(_o)
_c=sum((v.co for v in cme.vertices),V())/len(cme.vertices);cme.transform(M.Translation(-_c));cme.materials.clear();cme.materials.append(OC)
com=ob(cme,RED_);CH_=max(v.co.y for v in cme.vertices)-min(v.co.y for v in cme.vertices)
pages={k:[ob(boxmesh(5.4,.25,9.0,0,mat(f'm{k}{i}',img=f'{k}{i}',emit=.55),'fit')) for i in range(n)] for k,n in(('sc',10),('er',4),('fx',4))}
PG=[(k,i) for k in pages for i in range(len(pages[k]))]
SPN=V((0,-48,5.2))
# ---- where he is
STOP=6.95
def runpos(t):
    u=max(0,min(t,STOP)-2.45);T_=STOP-2.45;s=26*(u/T_);return V((1.5*sin(u*2.4)*sm(u,0,.6)*(1-sm(t,6.2,STOP)),-20-s,0))
R0,R1=16.35,18.95
def ride(t):
    x=min(max((t-R0)/(R1-R0),0),1);u=x*x*(3-2*x)*.55+x*.45;a=-pi/2+2*pi*u;T_=V((-sin(a),cos(a),0));z=6.3+4.2*sin(pi*u);dn=sm(x,.84,1);z=z*(1-dn)+0
    return V((cos(a)*12-.6*dn,-34+sin(a)*12,z)),T_,a
def narr(t):
    if t<STOP+.01:return runpos(t)
    if t<10.7:return V((0,-46,0))
    if t<R0:u=ease((t-10.7)/.45);return V((0,-46-1.0*u,6.3*u+1.2*sin(pi*u))).lerp(V((0,-46,6.3)),sm(t,16.0,R0))
    return ride(t)[0]
# ---- where the pen is while it stands or hops: (time, x, y) landings
HOP=[(LAND[0],-2.6,-19.5),(LAND[1],2.6,-27),(LAND[2],-2.4,-34),(6.35,2.2,-39)]
def upright(t):
    """tip position, lean (roll, pitch), face"""
    if t<.38:
        u=t/.38;return V((2.6,-17.8,16*(1-u*u))),(0,0),'f_angry'
    if t<LAND[0]-.42:
        k=max(0,1-(t-.38)/.5);w=sin((t-.38)*24)*.10*k;l=sm(t,.9,1.4);return V((2.6,-17.8,-.5)),(w-.16*l,.22*l+.03*sin(t*9)),'f_angry'
    P=[(LAND[0]-.42,2.6,-17.8)]+HOP
    for (a,x0,y0),(b,x1,y1) in zip(P,P[1:]):
        if t<b:
            f0=b-.62 if b!=LAND[0] else a;u=min(max((t-f0)/(b-f0),0),1);k=max(0,1-(t-a)/.35);z=-.45*(1-sm(u,0,.15))+5.5*(4*u*(1-u))-.45*sm(u,.9,1)
            return V((x0+(x1-x0)*u,y0+(y1-y0)*u,z)),(sin((t-a)*26)*.08*k*(a>2.6),.10+.30*sin(pi*u)),'f_angry'
    if t<7.5: # up and over him, then the stab
        u=ease((t-6.35)/.6);v=min(max((t-7.12)/.38,0),1)**2;p=V((2.2,-39,-.4)).lerp(V((.4,-45.4,11.5)),u);return p+V((-.3*v,-.4*v,-2.6*v)),(0,.12*u),'f_angry'
    u=min((t-7.5)/.8,1);p=V((.1,-45.8,8.9)).lerp(V((2.7,-42.2,-.3)),u);p.z+=3.5*4*u*(1-u)*.6;k=max(0,1-(t-8.3)/.6) if t>8.3 else 0
    r_=2*pi*ease(u)
    if t<R0-.4: return p,(r_+sin(t*22)*.07*k+.05*sin(t*3),-.10-.05*sin(t*2)),'f_shock' if t<15.2 else 'f_flat'
    return p,(0,-.1),'f_happy'
END_P=V((2.75,-44.8,-.3))
def pen_(t):
    if R0-.45<=t<R1+.35:
        N_,T_,a=ride(max(t,R0));up=V((0,0,1));Z=-T_;Y=-(T_.cross(up));X=Y.cross(Z);R=M((X,Y,Z)).transposed();C=N_-up*1.02;tip=C+T_*5.4;q=R.to_quaternion();th=pi/2
        if t<R0:   # tips over and slides in under his feet
            u=ease((t-R0+.45)/.45);p,l,_=upright(R0-.45);q0=Q();q=q0.slerp(q,u);tip=p.lerp(tip,u)+V((0,2.5*sin(pi*u),1.5*sin(pi*u)));th*=u
        if t>R1-.32: # stands up beside him
            u=ease((t-R1+.32)/.67);q=q.slerp(Q(),u);tip=tip.lerp(END_P,u)+V((0,0,3*sin(pi*u)));th*=1-u
        penat(M.Translation(tip)@q.to_matrix().to_4x4(),'f_happy',th);return
    if t<R0: p,(r_,pt),f=upright(t);penat(tl_(*p)@tl_(0,0,5*(t>7.5))@ry(r_)@rx(pt)@tl_(0,0,-5*(t>7.5)),f);return
    l=sm(t,21.75,22.05);k=max(0,1-(t-22.0)/1.0)*(t>22);hop=abs(sin((t-22)*pi*3.2))*.7*(22<=t<22.95);b_=sin(t*pi*2/.8)*.035
    penat(tl_(*(END_P+V((0,0,hop))))@ry(-.17*l+b_*(1-l))@rx(.10*l),'f_happy' if t<21.8 else 'f_angry' if t<23.1 else 'f_smug')
# ---- him
def nar_(t):
    P=narr(t);b=t/.4
    if t<2.45:
        j=max(0,1-abs(t-.62)/.24);k=sm(t,.38,.6);d=sm(t,.75,1.0)
        nar.pose(pos=(P.x-.9*k,P.y-.6*k,1.3*j),hip=(0,0,-.05-.12*k*(1-j)),tor=(-.06*k,.10*k,-.05),head=(.05*sin(b*pi),-.55*k*(1-d)+.05,.05-.15*k*(1-d)),hL=lerp3((-1.45,-.3,-1.4),(-1.7,-.6,.2),k*(1-.6*sm(t,1.3,1.7))),hR=lerp3((1.45,-.3,-1.4),(1.8,-.3,1.2+.1*sin(t*14)),k))
        return 'f_smile' if t<.42 else 'f_shock' if t<.95 else 'f_flat' if t<2.0 else 'f_shock'
    if t<STOP:
        w0=sm(t,2.45,2.6);w1=1-sm(t,6.8,STOP);w=w0*w1;ph=2*pi*2.5*t;s=sin(ph);c_=cos(ph);dr=runpos(t+.05).x-runpos(t-.05).x
        nar.pose(pos=(P.x-.9*(1-w0),P.y-.6*(1-w0),.45*abs(c_)*w),hip=(0,0,-.12),tor=(.9*dr,.28*s*w,.30*w),head=(-.5*dr,-.2*s*w+.55*sm(t,3.0,3.2)*(1-sm(t,3.5,3.7))-.55*sm(t,4.3,4.5)*(1-sm(t,4.8,5)),-.22*w),
          hL=lerp3((-1.45,-.3,-1.4),(-1.25,-.55-.95*s,-.35+.45*abs(s)),w),hR=lerp3((1.45,-.3,-1.4),(1.25,-.55+.95*s,-.35+.45*abs(s)),w),fL=(-.5,-1.15*s*w,max(0,c_)*1.15*w),fR=(.5,1.15*s*w,max(0,-c_)*1.15*w))
        return 'f_shock' if t<6.05 else 'f_flat'
    if t<10.7:
        c_=sm(t,STOP,7.2)*(1-sm(t,7.4,7.56));u=sm(t,7.4,7.56);s=sin(pi*b/2);a=sm(t,10.35,10.7)
        nar.pose(pos=P,hip=(.10*s*u,0,-.05-.6*c_-.3*a),tor=(.05*s*u,0,.25*c_-.05*u),head=(.10*s*u,0,-.35*c_-.22*u),hL=lerp3((-1.3,-.4,-1.0),(-.95,-.25,1.85),u),hR=lerp3((1.3,-.4,-1.0),(.95,-.25,1.85),u),fL=(-.7,0,0),fR=(.7,0,0))
        return 'f_shock' if t<8.1 else 'f_happy'
    if t<R0:
        g=sm(t,16.05,R0);s=sin(pi*b/2);nar.pose(pos=P+V((.2*s*(1-g),0,.2*abs(s)*(1-g))),hip=(0,0,-.08-.25*g),tor=(.08*s,.1,0),head=(.13*s,0,.16),hL=lerp3((-1.6,-.9,.55),(-1.9,-.2,.5),g),hR=lerp3((1.6,-.9,.55),(1.9,-.2,.5),g),fL=(-.5-.5*g,0,0),fR=(.5+.5*g,0,0))
        return 'f_shock' if 14.3<t<15.1 else 'f_smug' if t>15.9 else 'f_happy'
    if t<R1:
        _,T_,a=ride(t);h=math.atan2(T_.y,T_.x);x=(t-R0)/(R1-R0);h=2*pi*((a+pi/2)/(2*pi));w=sin(t*7);e=sm(x,.86,1)
        nar.pose(pos=P,h=h,hip=(0,0,-.35+.1*w),tor=(-.18+.10*w,.25*(1-e),.10),head=(.10*w,-.2,-.05),hL=(-1.9,-.3,.6+.3*w),hR=(1.9,-.4,.6-.3*w),fL=(-1.0+.4*e,0,0),fR=(1.0-.4*e,0,0));return 'f_smug' if t<17.7 else 'f_happy'
    s=sin(pi*b/2);l=sm(t,19.1,19.5);bk=max(0,1-(t-23.02)/.35) if t>23.02 else 0;pt=sm(t,19.6,19.9)*(1-sm(t,21.4,21.8));q=sm(t,23.3,23.6);up=sm(t,22.2,22.5)*(1-sm(t,23.0,23.1))
    nar.pose(pos=P,hip=(.07*s*(1-q),0,-.08-.35*bk-.2*(1-l)),tor=(.05*s*(1-q)+.04,-.10*(1-q),.04),head=(.10*s*(1-q),.35*up+.05,.06-.25*up+.35*bk),hR=lerp3((1.5,-.4,-1.1),(1.75,-.1,.9),l*(1-q*.0)*(1-sm(t,22,22.3))),hL=lerp3(lerp3((-1.45,-.35,-1.3),(-.75,-1.35,.15+.12*sin(t*9)),pt),(-1.7,-.8,-.15),q*(1-sm(t,24.8,25.2))))
    return 'f_smug' if t<22.05 else 'f_shock' if t<23.05 else 'f_flat' if t<24.15 else 'f_smug'
# ---- camera
KC=[(0,-.8,-32.5,4.6,.2,-20,4.1,.70,0),(.40,-.8,-33,4.4,.5,-20,4.6,.74,0),(1.1,-2.4,-37,3.0,1.0,-19,6.0,.86,.05),(2.35,-1.4,-37.5,3.4,.8,-19.5,5.6,.86,-.03),
 (3.2,.8,-40,3.8,0,-22,5.2,.88,-.05),(4.5,-1.2,-47.5,3.6,.1,-30,5.2,.88,.05),(5.6,1.0,-54,3.8,-.1,-37,5.0,.86,-.04),(6.6,.2,-59,4.6,.2,-44,5.6,.80,0),(7.2,0,-62.5,4.4,.1,-46,7.0,.90,0),
 (8.1,-1.6,-61.5,3.4,.4,-46,6.6,.90,.05),(10.5,1.3,-61,4.4,.2,-46,6.2,.86,-.02),(11.1,-.9,-63.2,5.8,0,-48,5.7,.73,0),(13.9,.9,-62.8,5.5,0,-48,5.6,.72,.02),(14.6,-.9,-62.2,6.2,0,-48,5.7,.71,-.03),(15.9,.8,-63.2,5.6,0,-48,5.8,.74,0)]
for t in(16.6,17.0,17.4,17.8,18.2,18.6):
    n_=ride(t)[0];KC.append((t,n_.x*.55,min(n_.y-15.5,-44),n_.z+1.8,n_.x,n_.y,n_.z+1.9,.86,.10*sin((t-16.4)*2.5)))
KC+=[(19.35,-1.6,-59.6,4.6,.7,-46,5.3,.80,.03),(21.3,.2,-58.0,4.9,.8,-46,6.0,.80,0),(22.1,.5,-60.2,4.8,1.0,-46,6.6,.90,0),(23.2,.5,-60.0,4.8,.9,-46,6.6,.89,0),(25.6,-.1,-58.4,5.0,.5,-46,6.3,.84,0)]
CAMF=cr(KC);HIT=[(.38,.55),(LAND[0],.4),(LAND[1],.4),(LAND[2],.45),(7.5,.5),(23.02,.2)]
def setup():
    zipreset();crowdset(False,False,lambda c:abs(c['x'])<8.5);wallrest();on(*[o for o,_ in PEN],patch,zipb,*halo,bezel,com);nar.show('f_smile')
    for a,b in sg:on(a,b)
def frame_(t):
    v=CAMF(t);sh=sum(a*max(0,1-(t-h)/.35) for h,a in HIT if t>=h);look(v[:3],v[3:6],v[6],v[7],0);co.location.x+=sh*.35*sin(t*91);co.location.z+=sh*.6*cos(t*77);co.keyframe_insert('location',frame=FR)
    face(nar,nar_(t));pen_(t);b=t/.4
    for c in crowd:   # both halves flinch at the pen, then dance
        a=.25 if t<7.5 else 1;z=abs(sin(pi*(b/2+c['ph'])))*1.0*a;setm(c['o'],tl_(c['x'],c['y'],z)@rz(c['h'])@ry(.12*sin(pi*(b/2+c['ph']))*a))
    for i,(o,p) in enumerate(sg):
        x,y=HOP[i][1:];x=x*1.28;u=(t-LAND[i]-.03)/.22;k=0.01 if u<=0 else 1 if u>=1 else 1+2.7*(u-1)**3+1.7*(u-1)**2;m=tl_(x,y-1.2,0)@rz(.12*(1 if x<0 else -1))@ry(.06*(-1)**i);scl(o,m@tl_(0,0,3.6*k),max(k,.01));setm(p,m@tl_(0,.1,1.4*k-1.5*(1-k)))
    # the box: bursts up between him and the tip, then turns into the screen
    u=sm(t,7.4,7.56);g=ease((t-10.65)/.4);z=2.8+5.1*u;P=V((0,-46-1.2*(1-u)-.3,z)).lerp(SPN,g);on_=7.38<t<11.05;s=1.12*(1+.35*max(0,1-abs(t-7.6)/.15))*(1-.6*g)
    if on_: scl(zipb,tl_(*P)@rz(.35*sin(t*2.2)+2*pi*g),max(s*sm(t,7.38,7.5),.01))
    key(zipb,on_)
    for i,o in enumerate(halo): a=i*pi/6+t*1.1;R=(2.2+.3*sin(t*12+i))*u;setm(o,tl_(*(P+V((cos(a)*R,.4,sin(a)*R))))@ry(pi/2-a));key(o,7.45<t<10.75)
    zlo.location=P+V((0,-1.8,.2));zlo.keyframe_insert('location',frame=FR);zl.color=(1,.75,.35);zl.energy=900*u*(1-g);zl.keyframe_insert('energy',frame=FR)
    # the screen: spins like a card when the page changes
    vis=10.75<t<16.2;s=max(.01,ease((t-10.75)/.4)*(1-ease((t-15.85)/.35)));fl=2*pi*(ease((t-13.8)/.5)+ease((t-14.88)/.5));m=tl_(*SPN)@tl_(0,0,-5*ease((t-15.85)/.35))@rz(fl+.05*sin(t*1.6))@ry(.02*sin(t*2))
    pg=('sc',0 if t<11.8 else min(9,1+int((t-11.8)/.205))) if t<14.05 else ('er',min(3,max(1,1+int((t-14.2)/.26)))) if t<15.13 else ('fx',min(3,1+max(0,int((t-15.2)/.22))))
    scl(bezel,m,s);key(bezel,vis)
    for k,i in PG:
        o=pages[k][i];c=vis and (k,i)==pg;key(o,c)
        if c or vis:scl(o,m@tl_(0,-.06*s,0),s)
    # one last comma
    T0,T1=22.55,23.02;q=narr(23)+V((0,0,6.15))
    if t<T1: u=max(0,(t-T0)/(T1-T0));p=q+V((0,-.1,7*(1-u*u)));r_=.6*(1-u)
    else: w=t-T1;p=q+V((.0,-.1,.5*abs(sin(w*9))*max(0,1-w*2.2)-.45*max(0,1-w/.3)));r_=.25*sin(w*11)*max(0,1-w*1.3)+.12
    k=1.9/CH_;scl(com,tl_(*p)@ry(r_)@rx(pi/2),k);key(com,t>T0)
r.threads_mode='FIXED';r.threads=int(os.environ.get('TH','4'));sc.cycles.denoising_prefilter='FAST'
def go(fs,test):
    global FR
    t0=time.time()
    for h in HERO:h.hide()
    for o in PROPS+NEW:o.hide_render=True
    podat(None);deskat(None);seat.hide_render=True;spot.energy=0;FR=0;setup()
    for a,_ in[(o,0) for v in pages.values() for o in v]:a.hide_render=True
    for FR in(sorted({f+d for f in fs for d in(-1,0,1)}) if test else range(fs[0]-1,fs[-1]+2)): frame_(max(0,FR/FPS))
    print('keys',round(time.time()-t0,1),flush=True)
    if test:
        for f in fs: sc.frame_set(f);r.use_overwrite=True;r.filepath=f'{W}/test/{f:04d}';bpy.ops.render.render(write_still=True);print(f,round(time.time()-t0,1),flush=True)
    else: sc.frame_start,sc.frame_end=fs[0],fs[-1];r.filepath=W+'/fr/';bpy.ops.render.render(animation=True);print('done',round(time.time()-t0,1))
