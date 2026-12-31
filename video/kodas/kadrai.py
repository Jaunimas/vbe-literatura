# Naujo vaizdo įrašo kadrai. Paleidimas iš video/ aplanko:
#   python kodas/kadrai.py sablonas t 0.8 3 5     bandomieji kadrai (sekundės) -> sablonas/test/
#   python kodas/kadrai.py sablonas 0 180         kadrai nuo 0 iki 179 -> sablonas/fr/ (jau esančių neperpaišo)
# Aplinkos kintamieji: RX kadro plotis (324 peržiūrai, 1080 galutiniam), SPP kokybė (3 / 8), TH procesoriaus gijos
import sys,os,time
K=os.path.dirname(os.path.abspath(__file__));A=sys.argv[1:];D=os.path.abspath(A[0]);os.environ['TOWN_DIR']=D;sys.path[:0]=[K]
import miestas_ir_veikejai as town;N=town.__dict__
for p in(K+'/daiktai_ir_scenos.py',D+'/scena.py'): exec(compile(open(p,encoding='utf8').read(),p,'exec'),N)
import bpy
r,sc=town.r,town.sc;r.threads_mode='FIXED';r.threads=int(os.environ.get('TH',os.cpu_count() or 4));sc.cycles.denoising_prefilter='FAST'
def go(fs,test):
    t0=time.time()
    for h in town.HERO:h.hide()
    for o in town.PROPS+town.NEW:o.hide_render=True
    town.podat(None);town.deskat(None);town.seat.hide_render=True;town.spot.energy=0;town.zl.energy=0;town.FR=0;town.setup()
    for f in(sorted({f+d for f in fs for d in(-1,0,1)}) if test else range(fs[0]-1,fs[-1]+2)): town.FR=f;town.kadras(max(0,f/town.FPS))
    if test:
        r.use_overwrite=True
        for f in fs: sc.frame_set(f);r.filepath=f'{D}/test/{f:04d}';bpy.ops.render.render(write_still=True)
    else: sc.frame_start,sc.frame_end=fs[0],fs[-1];r.filepath=D+'/fr/';bpy.ops.render.render(animation=True)
    print('baigta',len(fs),'kadr.,',round(time.time()-t0,1),'s')
if A[1]=='t':go([round(float(x)*24) for x in A[2:]],True)
else:go(list(range(int(A[1]),int(A[2]))),False)
if 'pabaiga' in N:town.pabaiga()
