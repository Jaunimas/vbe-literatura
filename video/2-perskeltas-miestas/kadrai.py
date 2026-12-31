# python kadrai.py <pirmas> <paskutinis>   |   python kadrai.py t <scenos taktai...>    aplinka: RX (plotis) SPP (kokybė) TH (gijos)
import sys,os;D=os.path.dirname(os.path.abspath(__file__));os.environ.setdefault('TOWN_DIR',D);K=os.path.join(D,'..','kodas');sys.path[:0]=[D,D+'/vidus',K];import tl4;sys.modules['tl']=tl4;import miestas_ir_veikejai as town
for f in('daiktai_ir_scenos.py','scenos_sokis_ir_siena.py','scenos_irankio_ekranas.py','scenos_kameros_perejimai.py'): exec(compile(open((K if f=='daiktai_ir_scenos.py' else D)+'/'+f,encoding='utf8').read().replace('tl.DROP','tl.APP'),f,'exec'),town.__dict__)
town.LT.update({n:(3.0,.42,(1,.74,.50),(.24,.28,.60)) for n in range(10,17)});town.LT[17]=town.LT[18]=(4.0,.7,(1,.90,.74),(.45,.60,.90))
town.r.threads_mode='FIXED';town.r.threads=int(os.environ.get('TH','4'));town.c.denoising_prefilter='FAST'
import laikai as L
exec('''
import laikai as L,time
def en(f): return L.g(f/FPS/BT)
def shot_of(f):
    e=en(f+.001)
    return next((n for n,(a,b) in SH.items() if a<=e<b),21)
def part(n,a,b,test=None):
    global FR
    t=time.time();ks=sorted({f+d for f in test for d in(-1,0,1)}) if test else list(range(a-1,b+1))
    presample(n,[en(f) for f in ks])
    for d in(sun,spot,w.node_tree):
        if d.animation_data:d.animation_data_clear()
    prep(n)
    for FR in ks: frame_(n,en(FR))
    if test:
        for f in test: sc.frame_set(f);r.use_overwrite=True;r.filepath=f'{W}/test/{f:04d}';bpy.ops.render.render(write_still=True)
    else: sc.frame_start,sc.frame_end=a,b-1;r.filepath=W+'/fr/';bpy.ops.render.render(animation=True);print('SHOT',n,b-a,round(time.time()-t,1),flush=True)
''',town.__dict__)
A=sys.argv[1:]
if A[0]=='t': fs=[round(L.gi(float(x))*L.BT*L.FPS) for x in A[1:]]
else: fs=list(range(int(A[0]),min(int(A[1]),L.fr(L.END))))
gr={}
for f in fs: gr.setdefault(town.shot_of(f),[]).append(f)
for n,v in gr.items():
    if A[0]=='t': town.part(n,0,0,v)
    else: town.part(n,v[0],v[-1]+1)
