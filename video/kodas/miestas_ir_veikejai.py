import bpy, bmesh, math, random, sys, os
from mathutils import Vector as V, Matrix as M, Quaternion as Q
from math import sin,cos,pi
random.seed(4)
W=os.environ.get('TOWN_DIR',os.getcwd()).replace('\\','/');T=os.path.dirname(os.path.abspath(__file__)).replace('\\','/')+'/tex/'; FPS=24; BT=60/154.7
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; col=sc.collection
bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'
# ---------- materials / meshes
def mat(name,c=None,img=None,rough=.5,emit=0,alpha=False,objcol=False):
    m=bpy.data.materials.new(name);
    try: m.use_nodes=True
    except Exception: pass
    n=m.node_tree.nodes;l=m.node_tree.links
    b=next((x for x in n if x.type=='BSDF_PRINCIPLED'),None)
    b.inputs['Roughness'].default_value=rough
    src=None
    if img:
        t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(T+img+'.png',check_existing=True);src=t.outputs['Color']
        if alpha: l.new(t.outputs['Alpha'],b.inputs['Alpha'])
    if objcol:
        o=n.new('ShaderNodeObjectInfo')
        if src:
            x=n.new('ShaderNodeVectorMath');x.operation='MULTIPLY';l.new(src,x.inputs[0]);l.new(o.outputs['Color'],x.inputs[1]);src=x.outputs[0]
        else: src=o.outputs['Color']
    if src: l.new(src,b.inputs['Base Color'])
    elif c: b.inputs['Base Color'].default_value=(*c,1)
    if emit:
        b.inputs['Emission Strength'].default_value=emit
        if src: l.new(src,b.inputs['Emission Color'])
        else: b.inputs['Emission Color'].default_value=(*c,1)
    return m
def hx(h): return tuple((int(h[i:i+2],16)/255)**2.2 for i in(0,2,4))
OC=mat('oc',objcol=True); FAC=mat('fac',img='facade',objcol=True,rough=.7)
def boxmesh(sx,sy,sz,bev=.08,m=None,uv=None):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1)
    bmesh.ops.scale(bm,vec=(sx,sy,sz),verts=bm.verts)
    if uv:
        L=bm.loops.layers.uv.new()
        for f in bm.faces:
            nn=f.normal
            for lo in f.loops:
                p=lo.vert.co
                if uv=='fit': u,v=((p.x*(-1 if nn.y>0 else 1)/sx+.5),p.z/sz+.5) if abs(nn.y)>.5 else ((p.y/sy+.5),p.z/sz+.5) if abs(nn.x)>.5 else (p.x/sx+.5,p.y/sy+.5)
                else: u,v=(p.x/uv+.5*sx/uv,p.z/uv+.5*sz/uv) if abs(nn.y)>.5 else (p.y/uv+.5*sy/uv,p.z/uv+.5*sz/uv) if abs(nn.x)>.5 else ((p.x/uv,p.y/uv) if uv<0 else (.02,.02))
                lo[L].uv=(u,v)
    if bev: bmesh.ops.bevel(bm,geom=list(bm.edges),offset=bev,segments=3,affect='EDGES',profile=.5)
    me=bpy.data.meshes.new('b');bm.to_mesh(me);bm.free()
    for p in me.polygons:p.use_smooth=bool(bev)
    me.materials.append(m or OC);return me
def ob(me,c=(1,1,1),loc=(0,0,0),rz=0):
    o=bpy.data.objects.new('o',me);o.color=(*c,1);o.location=loc;o.rotation_mode='QUATERNION';o.rotation_quaternion=Q((0,0,1),rz);col.objects.link(o);return o
_c={}
def box(sx,sy,sz,c,loc=(0,0,0),bev=.08,rz=0):
    k=(sx,sy,sz,bev)
    if k not in _c:_c[k]=boxmesh(*k)
    return ob(_c[k],c,loc,rz)
def cyl(r,h,c,loc,m=None,seg=48):
    bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r,radius2=r,depth=h)
    bmesh.ops.bevel(bm,geom=[e for e in bm.edges if len(e.link_faces)==2 and any(len(f.verts)>4 for f in e.link_faces)],offset=min(.07,h*.3),segments=2,affect='EDGES')
    me=bpy.data.meshes.new('c');bm.to_mesh(me);bm.free();me.materials.append(m or OC)
    return ob(me,c,loc)
def label(tex,w,h,loc,rz=0,emit=0,bev=0,d=.15):
    return ob(boxmesh(w,d,h,bev,mat(tex,img=tex,emit=emit),'fit'),(1,1,1),loc,rz)
# ---------- town
swap=[] # (obj, grey, colour) for right side
def grey(c,f=.85): 
    g=(c[0]*.3+c[1]*.59+c[2]*.11)*.55+.05; return tuple(g*f+x*(1-f)*.3 for x in c)
WALLS=[hx(h) for h in('f3dfb0','f6c98f','e9a27e','bfe0e8','f5ecd8','a9d3b2','f2b6b0','ffd873')]
ROOFS=[hx(h) for h in('c8402f','2f56b8','1f7a4d','e07a2a','7a3fa8','2b8fa8','d43d6b')]
def side(o,c,right):
    if right: g=grey(c);o.color=(*g,1);swap.append((o,g,c))
def building(x,y,w,d,h,rz,right):
    c=random.choice(WALLS);r=random.choice(ROOFS)
    b=ob(boxmesh(w,d,h,0,FAC,3.0),c,(x,y,h/2),rz);side(b,c,right)
    if random.random()<.65:
        bm=bmesh.new();a=w/2+.4;e=d/2+.4;t=random.uniform(2,3.2)
        vs=[bm.verts.new(p) for p in((-a,-e,0),(a,-e,0),(a,e,0),(-a,e,0),(-a,0,t),(a,0,t))]
        for f in((0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4),(3,2,1,0)): bm.faces.new([vs[i] for i in f])
        me=bpy.data.meshes.new('r');bm.to_mesh(me);bm.free();me.materials.append(OC);o=ob(me,r,(x,y,h),rz)
    else: o=box(round(w+.6,1),round(d+.6,1),.7,r,(x,y,h+.3),.1,rz)
    side(o,r,right)
for s in(-1,1):
    for row,x in enumerate((17,31,45,59)):
        y=2+row*1.5
        while y<96:
            w=random.choice((9,10.5,12));h=random.choice((6,9,9,12,15 if row else 9))
            building(s*x,y+w/2,w,9,h,s*pi/2,s>0);y+=w+random.choice((.5,.5,3))
    # front-row awnings / signs face the plaza
    for i,(x,t) in enumerate(((17,'books' if s<0 else 'closed'),(31,'cafe' if s<0 else 'closed'))):
        label(t,6,1.5,(s*x,1.6 if i==0 else 3.1,4.6))
        for k in range(6):
            c=hx('ffffff') if k%2 else (hx('c8402f') if s<0 else hx('5a5c60'))
            a=box(1.2,1.8,.2,c,(s*x-3+k*1.2,1.2 if i==0 else 2.7,3.5),.04);a.rotation_quaternion=Q((1,0,0),.45)
gm=mat('tiles',img='tiles',rough=.8)
ob(boxmesh(260,300,.2,0,gm,-4.0),(1,1,1),(0,50,-.1))
for s in(-1,1):
    road=box(7,96,.12,hx('3a3d44'),(s*7.6,50,.0),0)
    for k in range(22): box(.3,2,.14,hx('f4f0e0'),(s*7.6,5+k*4.2,.0),0)
bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1)
for v in bm.verts:v.co*=random.uniform(.85,1.12)
tree=bpy.data.meshes.new('t');bm.to_mesh(tree);bm.free();tree.materials.append(OC)
def tr(x,y,z,s,c): o=ob(tree,c,(x,y,z));o.scale=(s,s,s);return o
for i in range(620):
    x=random.uniform(-125,125);y=random.uniform(100,175)
    tr(x,y,(y-98)*.22+random.uniform(0,2),random.uniform(2.8,4.6),tuple(q*random.uniform(.6,1.3) for q in hx('2f7a34')))
for s in(-1,1):
    for y in list(range(6,90,9)):
        c=hx('3f9a45');o=tr(s*11.6,y,3.4,1.5,c);side(o,c,s>0);box(.4,.4,2.4,hx('6b4a30'),(s*11.6,y,1.2),.05)
    for (x,y) in((25,-9),(38,-3),(24,-24)):
        c=hx('3f9a45');o=tr(s*x,y,4,2.0,c);side(o,c,s>0);box(.6,.6,3,hx('6b4a30'),(s*x,y,1.4),.05)
# ---------- wall (blocks)
WY0=-14; WH=8.0; blocks=[]
bme=[boxmesh(3,1.96,1.3,.07),]
yb=0
for r in range(6):
    for k in range(52):
        y=WY0+1+k*2+(1 if r%2 else 0)
        c=tuple(q*random.uniform(.75,1.1) for q in hx('b5563f'))
        o=ob(bme[0],c,(0,y,.667+r*1.333));blocks.append((o,V(o.location),r,k,random.random(),random.random(),random.random()))
# ---------- characters
SK=[hx('f1c39a'),hx('d99a6c'),hx('8a5a3c'),hx('ffd9b8')]
def ik(a,t,l1,l2,pole):
    d=t-a;L=min(max(d.length,.05),(l1+l2)*.999);u=d.normalized()
    x=(l1*l1-l2*l2+L*L)/(2*L);h=math.sqrt(max(l1*l1-x*x,0));p=pole-u*pole.dot(u)
    p=p.normalized() if p.length>1e-4 else V((0,-1,0));return a+u*x+p*h,a+u*L
def frame(z,y):
    z=z.normalized();x=y.cross(z);x=x.normalized() if x.length>1e-4 else V((1,0,0));y=z.cross(x);return M((x,y,z)).transposed()
class Char:
    def __init__(s,skin,top,leg,shoe,hair,style,faces):
        B=lambda *a:box(*a)
        s.p={'waist':B(1.95,1.0,.55,leg),'chest':B(2.0,1.05,1.3,top),'head':B(1.45,1.35,1.3,skin,(0,0,0),.2)}
        for q in 'LR':
            s.p['ua'+q]=B(.78,.8,.95,top);s.p['fa'+q]=B(.74,.76,.85,top);s.p['h'+q]=B(.7,.72,.5,skin,(0,0,0),.15)
            s.p['th'+q]=B(.93,.95,1.0,leg);s.p['sh'+q]=B(.9,.92,.8,leg);s.p['ft'+q]=B(.94,1.25,.36,shoe)
        s.ext=[] # (obj,parent,offset matrix)
        def add(o,par,off,rot=None): s.ext.append((o,par,M.Translation(off)@(rot or M())))
        s.faces={}
        for f in faces:
            m=mat(f,img=f,alpha=True,rough=.6);me=bpy.data.meshes.new('f');me.from_pydata([(-.62,0,-.58),(.62,0,-.58),(.62,0,.6),(-.62,0,.6)],[],[(0,1,2,3)])
            uv=me.uv_layers.new();[setattr(uv.data[i],'uv',u) for i,u in enumerate(((0,0),(1,0),(1,1),(0,1)))];me.materials.append(m)
            o=ob(me);s.faces[f]=o;add(o,'head',(0,-.69,-.02))
        s.face=faces[0]
        if style=='cap':
            add(B(1.56,1.46,.42,hair,(0,0,0),.15),'head',(0,.02,.62));add(B(1.3,.5,.12,hair,(0,0,0),.05),'head',(0,-.88,.56));add(B(1.52,.5,.8,hx('4a2d1c'),(0,0,0),.1),'head',(0,.5,.1))
        elif style=='long':
            add(B(1.62,1.0,.45,hair,(0,0,0),.15),'head',(0,.22,.6));add(B(1.62,.55,2.1,hair,(0,0,0),.15),'head',(0,.55,-.3))
            for q in(-1,1): add(B(.25,.8,1.5,hair,(0,0,0),.1),'head',(q*.75,.2,-.15))
            add(B(1.3,.3,.3,hair,(0,0,0),.1),'head',(0,-.62,.6))
        elif style=='messy':
            for i in range(9): add(B(.6,.6,.5,hair,(0,0,0),.1),'head',((i%3-1)*.5,(i//3-1)*.45,.68+.1*(i%2)),M.Rotation(i*.7,4,'Z')@M.Rotation(.3*(i%3-1),4,'Y'))
            add(B(1.55,.5,.9,hair,(0,0,0),.12),'head',(0,.5,.15))
        elif style=='poet':
            add(B(1.6,1.2,.4,hair,(0,0,0),.15),'head',(0,.2,.62));add(B(1.6,.5,1.2,hair,(0,0,0),.12),'head',(0,.52,.0));add(B(1.2,.2,.35,hx('8f9296'),(0,0,0),.08),'chest',(0,-.55,.45))
        if style!='poet':
            add(B(1.1,.12,.3,tuple(q*.6 for q in top),(0,0,0),.05),'chest',(0,-.52,-.35))
            add(B(.5,.1,.25,(.9,.9,.85),(0,0,0),.04),'chest',(0,-.53,.5))
        s.bad=False
    def objs(s): return list(s.p.values())+[e[0] for e in s.ext]
    def hide(s): 
        for o in s.objs(): o.hide_render=True
    def show(s,face):
        for o in s.objs(): o.hide_render=False
        for f,o in s.faces.items(): o.hide_render=(f!=face)
    def pose(s,pos=(0,0,0),h=0,hip=(0,0,0),tor=(0,0,0),head=(0,0,0),hL=(-1.45,-.25,-1.5),hR=(1.45,-.25,-1.5),fL=(-.5,0,0),fR=(.5,0,0),sit=False):
        """tor/head=(roll,yaw,pitch). hands relative to chest centre in torso frame; feet in root frame"""
        W=M.Translation(pos)@M.Rotation(h,4,'Z');X={}
        hp=V((hip[0],hip[1],2.12+hip[2]))
        TR=M.Translation(hp)@M.Rotation(tor[1],4,'Z')@M.Rotation(tor[0],4,'Y')@M.Rotation(tor[2],4,'X')
        WA=M.Translation(hp)@M.Rotation(tor[1]*.4,4,'Z')@M.Rotation(tor[0]*.3,4,'Y')
        X['waist']=WA@M.Translation((0,0,.2));ch=TR@M.Translation((0,0,1.1));X['chest']=ch
        X['head']=ch@M.Translation((0,0,.68))@M.Rotation(head[1],4,'Z')@M.Rotation(head[0],4,'Y')@M.Rotation(head[2],4,'X')@M.Translation((0,0,.67))
        R3=ch.to_3x3()
        for q,sg,ht,ft in(('L',-1,hL,fL),('R',1,hR,fR)):
            a=ch@V((sg*1.4,0,.36));t=ch@V(ht);el,wr=ik(a,t,.85,.95,R3@V((sg*.5,.7,-.5)))
            for nm,p0,p1,ov in(('ua',a,el,.0),('fa',el,wr,.12)):
                X[nm+q]=M.Translation((p0+p1)/2-(p1-p0).normalized()*ov)@frame(p0-p1,R3@V((0,1,0))).to_4x4()
            X['h'+q]=M.Translation(wr)@frame(el-wr,R3@V((0,1,0))).to_4x4()
            a=WA@V((sg*.5,0,0));f=V(ft)+V((0,0,.3));kn,an=ik(a,f,1.0,.95,V((sg*.12,-1,.0 if not sit else .6)))
            X['th'+q]=M.Translation((a+kn)/2)@frame(a-kn,V((0,1,0))).to_4x4();X['sh'+q]=M.Translation((kn*.55+an*.45))@frame(kn-an,V((0,1,0))).to_4x4()
            X['ft'+q]=M.Translation(an+V((0,-.14,-.12)))
        for k,o in s.p.items(): setm(o,W@X[k])
        for o,par,off in s.ext: setm(o,W@X[par]@off)
FR=0
def setm(o,m):
    l,r,_=m.decompose()
    if o.get('pr'): 
        if Q(o['pr']).dot(r)<0:r=-r
    o['pr']=tuple(r);o.location=l;o.rotation_quaternion=r
    o.keyframe_insert('location',frame=FR);o.keyframe_insert('rotation_quaternion',frame=FR)
nar=Char(SK[0],hx('f2762e'),hx('2a3f73'),hx('f4f1ea'),hx('16a08c'),'cap',['f_smile','f_happy','f_shock','f_sad','f_smug','f_yawn','f_flat'])
boy=Char(SK[3],hx('6d7787'),hx('33363f'),hx('d0d0d0'),hx('6b4326'),'messy',['f_sad','f_meh','f_shock','f_happy','f_angry','f_mad'])
girl=Char(SK[1],hx('8f2442'),hx('23284a'),hx('2a1a18'),hx('2a1712'),'long',['f_glsmile','f_glhappy','f_glsleep','f_glangry','f_glmad'])
st=hx('c9ccd0');poet=Char(st,st,hx('b4b7bb'),hx('a5a8ac'),hx('aeb1b5'),'poet',['f_stone'])
HERO=[nar,boy,girl,poet]
# crowd: single-mesh people
def crowdmesh(up,skin,top,leg,hair):
    bm=bmesh.new();mats=[]
    def a(sx,sy,sz,c,x,y,z):
        i=len(mats);mats.append(c);n0=len(bm.faces);me=boxmesh(sx,sy,sz,.08)
        me.transform(M.Translation((x,y,z)));bm.from_mesh(me);bm.faces.ensure_lookup_table()
        for f in bm.faces[n0:]:f.material_index=i
    a(2,1,1.9,top,0,0,3);a(.95,1,2,leg,-.5,0,1);a(.95,1,2,leg,.5,0,1);a(1.4,1.3,1.3,skin,0,0,4.65);a(1.5,1.4,.5,hair,0,.08,5.2);a(1.5,.6,1,hair,0,.45,4.8)
    for s in(-1,1): a(.75,.8,1.9,top,s*1.4,0,4.5 if up else 2.95);a(.7,.75,.5,skin,s*1.4,0,5.6 if up else 1.85)
    for s in(-1,1): a(.18,.1,.28,(.02,.02,.02),s*.33,-.66,4.75)
    me=bpy.data.meshes.new('cr');bm.to_mesh(me);bm.free()
    for c in mats: me.materials.append(mat('cc',c))
    for p in me.polygons:p.use_smooth=True
    return me
CC=[hx(h) for h in('e23b3b','2d7be0','f4b51e','2fae62','a34bd1','ff7fb0','18b5c4','f58a2c')]
cm={}
for g in(0,1):
    for i in range(8):
        t=CC[i];l=random.choice([hx('2a3f73'),hx('4a4d55'),hx('7a5a3a')]);hr=random.choice([hx('2a1712'),hx('6b4326'),hx('d9a441'),hx('111111')]);k=SK[i%4]
        if g:t,l,k,hr=grey(t),grey(l),tuple(.75*a+.25*b for a,b in zip(grey(k,.5),k)),grey(hr)
        for up in(0,1): cm[g,i,up]=crowdmesh(up,k,t,l,hr)
crowd=[]
for i in range(130):
    s=-1 if i%2 else 1
    for _ in range(50):
        x=s*random.uniform(4,34);y=random.uniform(-44,-1)
        if all((x-c['x'])**2+(y-c['y'])**2>9 for c in crowd) and not(abs(abs(x)-20)<5 and -20<y<-8): break
    o=ob(cm[0,0,0],(1,1,1),(x,y,0));crowd.append(dict(o=o,x=x,y=y,s=s,i=i%8,ph=random.random(),h=random.uniform(-.5,.5)))
def crowdset(united,up,skip=lambda c:False):
    for c in crowd: c['o'].data=cm[(1 if c['s']>0 and not united else 0),c['i'],1 if up else 0];c['o'].hide_render=skip(c)
def crowdpose(b,amp):
    for c in crowd:
        a=amp if amp is not None else (1 if c['s']<0 else 0)
        z=abs(sin(pi*(b/1+c['ph']*.25)))*.9*a; r=sin(pi*(b+c['ph']*.3))*.12*a
        setm(c['o'],M.Translation((c['x'],c['y'],z))@M.Rotation(c['h'],4,'Z')@M.Rotation(r,4,'Y')@M.Rotation(0 if a else .13,4,'X'))
# ---------- props
def podium(c1,c2):
    return [(cyl(3.1,.5,c1,(0,0,0)),.25),(cyl(3.16,.14,hx('d9a93c'),(0,0,0)),.48),(cyl(2.1,.12,c2,(0,0,0)),.54)]
pod=podium(hx('17523a'),hx('fbe9a6'))
def podat(p):
    for o,z in pod:o.hide_render=p is None;o.location=V(p or (0,0,0))+V((0,0,z))
desk=[(box(4.4,2.2,.25,hx('b98048'),(0,0,0)),(0,-1.75,2.35))]+[(box(.3,.3,2.3,hx('7d532c'),(0,0,0)),(x,-1.75+y,1.15)) for x in(-2,2) for y in(-.8,.8)]+[(box(1.8,1.2,.3,hx('7d532c')),(0,.25,1.45)),(box(.4,.4,1.4,hx('7d532c')),(0,.25,.7))]
def deskat(p):
    for o,q in desk:o.hide_render=p is None;o.location=V(p or (0,0,0))+V(q)
pm={k:boxmesh(.95,.03,1.33,0,mat(k,img=k),'fit') for k in('pfull','pblank')}
sheets=[ob(pm['pfull']) for _ in range(26)]
pencil=box(.12,.12,1.1,hx('ffc62e'),bev=.03)
zipb=ob(boxmesh(1.7,1.7,1.7,.1,mat('zipm',img='zip',emit=.9),'fit'))
halo=[box(.14,.14,random.choice((1.2,2.0)),(1,1,1),bev=.03) for _ in range(12)]
gl=mat('gl',(1,.72,.2),emit=9)
for o in halo:o.data=o.data.copy();o.data.materials[0]=gl
zl=bpy.data.lights.new('z','POINT');zl.energy=0;zl.color=(1,.75,.35);zl.shadow_soft_size=1;zlo=bpy.data.objects.new('z',zl);col.objects.link(zlo)
ui=[ob(boxmesh(5.4,.25,9.0,.0,mat(f'ui{i}',img=f'ui{i}',emit=.55),'fit')) for i in range(4)]
bezel=box(5.9,.3,9.5,hx('1c1c22'),bev=.14)
PROPS=[pencil,zipb,bezel]+halo+ui+sheets
# ---------- light/render
w=bpy.data.worlds.new('w');sc.world=w
try:w.use_nodes=True
except Exception:pass
bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=(.42,.62,.95,1);bg.inputs[1].default_value=.75
sun=bpy.data.lights.new('s','SUN');sun.energy=4.2;sun.angle=.05;sun.color=(1,.93,.8);so=bpy.data.objects.new('s',sun);so.rotation_euler=(.75,-.45,.35);col.objects.link(so)
spot=bpy.data.lights.new('sp','SPOT');spot.energy=0;spot.spot_size=.75;spot.spot_blend=.4;spo=bpy.data.objects.new('sp',spot);col.objects.link(spo)
cam=bpy.data.cameras.new('c');cam.sensor_fit='VERTICAL';co=bpy.data.objects.new('c',cam);co.rotation_mode='QUATERNION';col.objects.link(co);sc.camera=co
r=sc.render;r.engine='CYCLES';r.resolution_x=int(os.environ.get('RX',720));r.resolution_y=r.resolution_x*16//9;r.fps=FPS;r.use_motion_blur=True;r.motion_blur_shutter=.5
r.use_persistent_data=True;r.use_overwrite=False;r.image_settings.file_format='JPEG';r.image_settings.quality=95
c=sc.cycles;c.samples=int(os.environ.get('SPP',10));c.use_adaptive_sampling=False;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=3;c.diffuse_bounces=2;c.glossy_bounces=1;c.transparent_max_bounces=6;c.caustics_reflective=False
if os.environ.get('GPU')=='1':   # vaizdo plokštė; jei netinka, lieka procesorius
    pr=bpy.context.preferences.addons['cycles'].preferences
    for k in('OPTIX','CUDA','HIP','ONEAPI','METAL'):
        try:pr.compute_device_type=k;pr.refresh_devices()
        except Exception:continue
        dv=[d for d in pr.devices if d.type==k]
        if dv:
            for d in pr.devices:d.use=d.type==k
            sc.cycles.device='GPU';print('GPU:',k,dv[0].name,flush=True);break
    else:print('Tinkamos vaizdo plokštės nerasta, naudojamas procesorius',flush=True)
sc.view_settings.view_transform='AgX';sc.view_settings.exposure=.55
try: sc.view_settings.look='AgX - Punchy'
except Exception as e: print(e)
def sm(x,a=0,b=1): x=min(max((x-a)/(b-a),0),1);return x*x*(3-2*x)
def snap(x): s=sin(x);return math.copysign(abs(s)**.6,s)
def look(p,t,fov,roll=0,sh=0):
    p=V(p);t=V(t)
    if sh: p+=V((random.uniform(-sh,sh),0,random.uniform(-sh,sh)))
    q=(t-p).to_track_quat('-Z','Y')@Q((0,0,1),roll);setm(co,M.Translation(p)@q.to_matrix().to_4x4());cam.angle_y=fov;cam.keyframe_insert('lens',frame=FR)
# ---------- dances (b = beats)
def dance(ch,v,b,pos,h=0):
    s=snap(pi*b);k=abs(cos(pi*b));p=dict(pos=pos,h=h)
    if v==1: p.update(hip=(.32*s,0,-.12-.2*k),tor=(.26*s,.4*s,.05),head=(.22*s,-.3*s,.1*k),hL=(-1.5+.3*s,-1.1,-.1-.9*s),hR=(1.5+.3*s,-1.1,-.1+.9*s))
    if v==2: p.update(hip=(.2*s,0,-.1-.15*k),tor=(-.16*s,0,-.05),head=(-.25*s,0,-.1),hL=(-1.2+.9*s,-.3,2.0-.3*abs(s)),hR=(1.2+.9*s,-.3,2.0-.3*abs(s)),fL=(-.5,-.5*max(s,0),.95*max(s,0)),fR=(.5,-.5*max(-s,0),.95*max(-s,0)))
    if v==3: # arms swing opposite to hips
        p.update(hip=(-.42*s,0,-.18-.1*k),tor=(.12*s,.1*s,.08),head=(-.12*s,.15*s,0),hL=(-1.2+1.0*s,-.75*(1 if sin(pi*b/2)>0 else -.8),-1.35),hR=(1.2+1.0*s,-.75*(1 if sin(pi*b/2)>0 else -.8),-1.35))
    if v==4:
        z=abs(sin(pi*b))*.8;p['pos']=(pos[0],pos[1],pos[2]+z);p.update(hip=(0,0,-.25*k),tor=(.1*s,.2*s,0),head=(.15*s,0,-.15),hL=(-1.6,-.2,1.75+.3*s),hR=(1.6,-.2,1.75-.3*s),fL=(-.6,0,-.0),fR=(.6,0,0))
    if v==5: # point up / down
        u=(s+1)/2;p.update(hip=(.25*s,0,-.12-.12*k),tor=(.15*s,-.35*s,0),head=(0,.35*s,-.15*u),hR=(-1.0+2.9*u,-.9+.5*u,-1.0+2.9*u),hL=(-1.35,-.55,-.75))
    ch.pose(**p)
def stand(ch,pos,h=0,b=0,**k): ch.pose(pos=pos,h=h,hip=(0,0,-.05-.04*sin(pi*b)),**k)
WT=(0,-12.4,WH)
def wallrest(b=None,amp=0):
    for o,p,r,k,a,c_,d in blocks:
        j=amp*max(0,1-(b%1)*2.2) if b is not None else 0
        setm(o,M.Translation(p+V(((a-.5)*j*1.3,(c_-.5)*j,0)))@M.Rotation((d-.5)*j*.25,4,'Z'))
def fall(t,narr=False):
    for o,p,r,k,a,c_,d in blocks:
        t0=.05+k*.022+ (5-r)*.05+a*.08;u=max(t-t0,0);vx=(a-.5)*13;vy=-3-6*c_ if k<4 else (c_-.5)*5;vz=2+5*d
        gz=.68 if r<3 else .68+1.0*(a>.55)
        A=11.;tl=(vz+math.sqrt(vz*vz+4*A*max(p.z-gz,0)))/(2*A);uu=min(u,tl);z=p.z+vz*uu-A*uu*uu
        s=min(u,tl+.25);m=1.0
        setm(o,M.Translation((p.x+vx*s*m,p.y+vy*s,z))@M.Rotation((c_-.5)*4*min(uu,tl),4,'X')@M.Rotation((d-.5)*5*min(uu,tl),4,'Z'))
# ---------- shots: name,(b0,b1),setup,anim(b)
def S1s(): nar.show('f_smile');crowdset(False,False);wallrest()
def S1(b):
    u=sm(b,0,6.6);u2=u**1.15;look(V((0,-66,50)).lerp(V((1.3,-26,12.0)),u2),V((0,26,-6)).lerp(V((0,-13,9.9)),sm(b,0,4.6)),.95-.25*u,.12*sin(pi*u),0)
    w_=sm(b,6.4,7.2);wv=sin(pi*b)*.35*w_
    nar.pose(pos=(0,-13.7,WH-1.62),hip=(0,0,0),tor=(.05*sin(pi*b/2),0,-.04),head=(.12*sin(pi*b/2),0,.05),hR=(1.5+wv*w_,-.5,-.95+2.6*w_),hL=(-1.45,-.35,-1.0),fL=(-.5,-1.35,.25+.25*sin(pi*b)),fR=(.5,-1.35,.25-.25*sin(pi*b)),sit=True);crowdpose(b,None)
PL=(-20,-14,0);PR=(20,-14,0)
def S2s():
    girl.show('f_glhappy');crowdset(False,False,lambda c:c['y']<-15 or c['s']>0);deskat(PL);pencil.hide_render=False;[setattr(o,'hide_render',False) for o in sheets]
    for o in sheets:o.data=pm['pfull']
def S2(b):
    b-=11;u=b/4;look((-20+3.2-1.4*u,-25+1.6*u,6.0),(-20,-14,3.9),.72);crowdpose(b,None)
    wx=.35*sin(b*pi*4);hR=(.55+wx,-1.45,-.45);girl.pose(pos=PL,hip=(0,.25,-.35),tor=(0,.1*sin(pi*b*2),.12),head=(.06*sin(pi*b),0,.12),hR=hR,hL=(-.8,-1.35,-.45),fL=(-.5,-.9,0),fR=(.5,-.9,0),sit=True)
    setm(pencil,M.Translation((-20+.5+wx,-15.75,3.1))@M.Rotation(.5,4,'Y'))
    for i,o in enumerate(sheets):
        if i==0: setm(o,M.Translation((-20+.3,-15.9,2.5))@M.Rotation(-pi/2,4,'X'));continue
        u=b*2.6-i*.42+4;sd=-1 if i%2 else 1;f=max(u,0)
        if f<=0: setm(o,M.Translation((-20-1.4,-15.6,2.5))@M.Rotation(-pi/2,4,'X'));continue
        e=min(f*.4,3);setm(o,M.Translation((-20+sd*(1.7+e*(1.0+(i*7%5)*.35)),-15.4-(i*3%4)*.35*e,2.6+e*(3.1+(i%3)*.5)-.75*e*e))@M.Rotation(f*1.3+i,4,'Z')@M.Rotation(f*1.7,4,'X'))
def S3s():
    boy.show('f_sad');crowdset(False,False,lambda c:c['y']<-15 or c['s']<0);deskat(PR)
    for o in sheets:o.hide_render=False;o.data=pm['pblank']
def S3(b):
    b-=15;look((20-2.2+.5*b,-24.6+.5*b,6.2),(20,-14.4,3.8),.72,.05,0 if b<2 else .12*max(0,1-(b-2)*1.5));crowdpose(b,None)
    d=sm(b,1.55,2.0)**2;boy.pose(pos=PR,hip=(0,.25,-.35),tor=(0,0,.1+.72*d),head=(.1*(1-d),.12*sin(pi*b*1.0),.15+.35*d),hR=(1.0,-1.0-.3*(1-d),-.3+1.2*(1-d)*0+.1*d),hL=(-1.0,-1.2,-.4),fL=(-.5,-.9,0),fR=(.5,-.9,0),sit=True)
    for i,o in enumerate(sheets):
        e=max(b-2,0)*.9;a=i*2.4;sp=2+(i*7%5)*.7
        if e<=0 : setm(o,M.Translation((20+(.3 if i==0 else -1.3),-16.0,2.5+i*.012))@M.Rotation(-pi/2,4,'X'));continue
        setm(o,M.Translation((20+cos(a)*(1.0+sp*e),-15.6+min(sin(a),.1)*sp*.4*e,2.6+(4+i%4)*e-2.4*e*e))@M.Rotation(a+e*4,4,'Z')@M.Rotation(e*5-pi/2,4,'X'))
def S4s():
    nar.show('f_shock');crowdset(False,False);wallrest();zipb.hide_render=False;[setattr(o,'hide_render',False) for o in halo]
def S4(b):
    b-=18;u=sm(b,.6,1.8);p=(0,-12.6,WH);look((-1.6+1.0*b*.5,-27.5+.5*b,12.6),(0,-12.6,11.0+1.7*u),.85,-.05);crowdpose(b,None)
    nar.pose(pos=p,hip=(0,0,-.75*(1-u)),tor=(0,0,.35*(1-u)-.08*u),head=(0,0,.25*(1-u)-.35*u),hL=(-.95,-1.25+.95*u,-.9+2.75*u),hR=(.95,-1.25+.95*u,-.9+2.75*u))
    z=WH+2.2+5.0*u;P=V((0,-12.6-1.5*(1-u)-.3,z));setm(zipb,M.Translation(P)@M.Rotation(.25*sin(pi*b/2)*u,4,'Z'))
    for i,o in enumerate(halo): 
        a=i*pi/6+b*.5;R=2.3+.35*sin(pi*b*2+i)*u;setm(o,M.Translation(P+V((cos(a)*R*u,.4,sin(a)*R*u)))@M.Rotation(pi/2-a,4,'Y'))
    zlo.location=P+V((0,-1.6,.2));zl.energy=900
UP=(-20,-22,0)
def S5s():
    crowdset(False,False,lambda c:True);bezel.hide_render=False;girl.hide();nar.show('f_happy')
def S5(b):
    b-=22;st=0 if b<1 else 1 if b<2 else 2 if b<3.5 else 3
    P=V((-13,-20,5.2));u=b/5;look(P+V((-1.8+2.4*u,-19.0+2.0*u,1.1)),P+V((0,0,.6)),.74)
    m=M.Translation(P)@M.Rotation(.1*sin(pi*b/2.5),4,'Z');pn=1+.0*b
    setm(bezel,m)
    for i,o in enumerate(ui): setm(o,m@M.Translation((0,-.06,0)));o.hide_render=(i!=st);o.keyframe_insert('hide_render',frame=FR)
    nar.pose(pos=(-13+.5*sin(pi*b/2),-19.0,6.3+.25*abs(sin(pi*b/2))),h=0,hip=(0,0,-.08),tor=(.08*sin(pi*b),.1,0),head=(.12*sin(pi*b),0,.15),hL=(-1.6,-.9,.55),hR=(1.6,-.9,.55))
WP=(0,-12.0,WH)
def S6s(): nar.show('f_happy');crowdset(False,False);wallrest();podat(WP)
def camd(P,b,k=1,sd=0): 
    pun=.35*max(0,1-(b%2)*1.6);look(V(P)+V((sd+.5*sin(b*.6),-11.6*k+pun,2.6)),V(P)+V((0,0,3.35)),.72+.05*pun,.03*sin(pi*b/2))
def S6(b):
    b-=27;camd(WP,b*.0+.7,1.05);u=sm(b,.7,1.4);crowdpose(b,None);o=1.15*sm(b,.2,.9)*(1-sm(b,.9,1.4))
    nar.pose(pos=(0,-12,WH+.6),hip=(0,0,-.05-.2*(1-u)*sm(b,0,.6)),head=(0,0,-.12*u),hL=(-1.45-.55*u-o*.8,-.25,-1.5+3.0*u),hR=(1.45+.55*u+o*.8,-.25,-1.5+3.0*u))
def S7s(): nar.show('f_happy');crowdset(False,True);wallrest();podat(WP)
def S7(b): b-=30;camd(WP,b);dance(nar,1,b+.5,(0,-12,WH+.6));crowdpose(b,1)
def S8s(): boy.show('f_shock' if 0 else 'f_happy');crowdset(False,True,lambda c:c['y']<-13 );podat((17,-15,0))
def S8(b): b-=34;camd((17,-15,0),b,1,-1.5);dance(boy,3 if b<2 else 2,b+.5,(17,-15,.6));crowdpose(b,1)
def S9s(): girl.show('f_glhappy');crowdset(False,True,lambda c:c['y']<-13);podat((-17,-15,0))
def S9(b): b-=38;camd((-17,-15,0),b,1,1.5);dance(girl,5 if b<2 else 1,b+.5,(-17,-15,.6));crowdpose(b,1)
def S10s(): nar.show('f_happy');crowdset(False,True);podat(WP)
def S10(b): b-=42;look((0,-50+2.2*b,9+.5*b),(0,-10,6.2),.72,0,.35*max(0,1-(b%1)*2.5));wallrest(b,.35+.28*b);dance(nar,4,b,(0,-12,WH+.6));crowdpose(b,1)
def S11s(): nar.show('f_shock');crowdset(False,True,lambda c:abs(c['x'])<8);
def S11(b):
    b-=46;t=b*BT;look((-7+2.2*b,-43+1.2*b,7.5+1.6*b),(0,-6,6.0-.35*b),.8,0,.35*max(0,1-t*.9));fall(t)
    z=max(WH+.6+5*t-9*t*t,1.0);l=z<=1.0;f=0 if not l else 1
    nar.pose(pos=(0,-13-3*min(t,1.3),z-1.0*f),hip=(0,0,-1.1*f),tor=(.2*sin(9*t)*(1-f),0,-.2),hL=(-1.9,-.3,1.2+.5*sin(16*t)*(1-f)),hR=(1.9,-.3,1.2-.5*sin(16*t)*(1-f)),fL=(-.7,-.6-.8*f,.3*(1-f)),fR=(.7,-.6-.8*f,.0));crowdpose(b,1)
    for o,g,c_ in swap:
        d=.35+(abs(o.location.x)+max(o.location.y,0))*.018;u=sm(t,d,d+.35);o.color=(*[a+(q-a)*u for a,q in zip(g,c_)],1);o.keyframe_insert('color',frame=FR)
def unite():
    for o,g,c_ in swap:o.color=(*c_,1)
def S12s():
    unite();[setattr(boy.p[k],'color',(*hx('2d7be0'),1)) for k in('chest','uaL','uaR','faL','faR')];nar.show('f_happy');boy.show('f_happy');girl.show('f_glhappy');poet.show('f_stone');crowdset(True,True,lambda c:c['y']<-27 or (abs(c['x'])<9 and c['y']<-19));[fall(9)]
def S12(b):
    b-=52;a=-.5+.125*b;P=V((0,-25,0));look(P+V((sin(a)*21,-cos(a)*21,4.8+.35*b)),P+V((0,0,3.5)),.78,.02*sin(pi*b/2));crowdpose(b,1)
    v=1 if b<4 else 4
    for i,(c_,x,y) in enumerate(((nar,-1.8,-28),(boy,1.8,-28),(girl,-4.0,-24),(poet,4.0,-24))): dance(c_,[v,v,5 if b<4 else 4,2 if b<4 else 4][i],b+.5,(x,y,0))
def S13s(): unite();nar.show('f_sad');crowdset(True,True,lambda c:abs(c['x'])<7 and c['y']<-14);fall(9);boy.hide()
PB=(0,-24,0);stub=[]
def S13(b):
    b-=60;look((.6,-35+.35*b,5.6),(0,-24,4.6),.80);crowdpose(b,1);sh=sm(b,1.5,2.2)*(1-sm(b,3.6,4.4))
    nar.pose(pos=(0,-24,.1),hip=(0,0,-.55),tor=(.0,0,.06-.05*sh),head=(.2*sh+.1*sin(pi*b/2),0,.12),hL=(-1.0-1.0*sh,-1.2,-.95+.7*sh),hR=(1.0+1.0*sh,-1.2,-.95+.7*sh),fL=(-.6,-1.3,0),fR=(.6,-1.3,0),sit=True)
SH={1:(0,11),2:(11,15),3:(15,18),4:(18,22),5:(22,27),6:(27,30),7:(30,34),8:(34,38),9:(38,42),10:(42,46),11:(46,52),12:(52,60),13:(60,68)}
seat=box(3,1.96,1.3,hx('b5563f'),(0,-23.6,.62),.07)
def fr(b): return round(b*BT*FPS)
def run(n,frames=None):
    global FR
    for o in list(bpy.data.objects)+[cam]: 
        if o.animation_data:o.animation_data_clear()
    for a in list(bpy.data.actions): bpy.data.actions.remove(a)
    for h in HERO:h.hide()
    for o in PROPS:o.hide_render=True
    for o,g,c_ in swap:o.color=(*g,1)
    podat(None);deskat(None);zl.energy=0;seat.hide_render=n!=13
    spot.energy=0;sun.energy=4.2;bg.inputs[1].default_value=.75
    if n in(7,8,9,10): # moody light for the monochrome drop
        sun.energy=2.2;bg.inputs[1].default_value=.35
        P={7:WP,8:(17,-15,0),9:(-17,-15,0),10:WP}[n];spo.location=V(P)+V((-4,-9,11));spo.rotation_euler=(V(P)+V((0,0,2.5))-spo.location).to_track_quat('-Z','Y').to_euler();spot.energy=9000 
    FR=0;globals()[f'S{n}s']()
    a,b=fr(SH[n][0]),fr(SH[n][1]);todo=frames or range(a,b)
    ks=sorted({x+d for x in todo for d in(-1,0,1)}) if frames else range(a-1,b+1)
    for f in ks: FR=f;globals()[f'S{n}'](f/FPS/BT)
    import time
    if frames:
        for f in frames: sc.frame_set(f);r.filepath=f'{W}/test/{f:04d}';t=time.time();bpy.ops.render.render(write_still=True);print('T',n,f,round(time.time()-t,1),flush=True)
    else:
        sc.frame_start,sc.frame_end=a,b-1;r.filepath=W+'/fr/';t=time.time();bpy.ops.render.render(animation=True);print('SHOT',n,b-a,round(time.time()-t,1),flush=True)
if __name__=='__main__':
    A=sys.argv[1:]
    if A[0]=='test':
        for n in map(int,A[1:]):
            a,b=SH[n]
            for q in ([.05,.6] if n==12 else [.4,.9]): run(n,[fr(a+(b-a)*q)])
    else:
        for n in map(int,A): run(n)
