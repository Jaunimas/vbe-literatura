# Galutinis įrašas viena komanda, iš video/ aplanko:
#   python kodas/galutinis.py 1-raudonas-rasiklis     -> 1-raudonas-rasiklis/GALUTINIS-raudonas-rasiklis.mp4 (1080x1920)
#   python kodas/galutinis.py 2-perskeltas-miestas    -> 2-perskeltas-miestas/GALUTINIS-perskeltas-miestas.mp4 (su daina, jei yra song.mp3)
# Galima bet kada nutraukti (Ctrl+C) ir paleisti vėl: gatavi kadrai lieka. Kokybė: RX (plotis, 1080) ir SPP (8). Su vaizdo plokšte: GPU=1.
# Jei po pradžios pakeitei sceną ar užrašus: --is-naujo (ištrinti kadrus) arba --palikti (naudoti esamus)
import sys,os,subprocess,time,glob,hashlib
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
K=os.path.dirname(os.path.abspath(__file__));V=os.path.dirname(K);n=os.path.basename(os.path.normpath(sys.argv[1])) if len(sys.argv)>1 else ''
if n not in('1-raudonas-rasiklis','2-perskeltas-miestas'):sys.exit('Pasirink: 1-raudonas-rasiklis arba 2-perskeltas-miestas')
D=os.path.join(V,n).replace('\\','/');OUT='GALUTINIS-'+n[2:]+'.mp4';N=int(subprocess.run([sys.executable,'-c','import laikai;print(laikai.N)'],cwd=D,capture_output=True,text=True,check=True).stdout)
RX=int(os.environ.get('RX',1080));G=1 if os.environ.get('GPU')=='1' else max(1,min(4,(os.cpu_count() or 4)//4));DALIS=25
# kadrai priklauso nuo scenos kodo, paveikslėlių ir (tik mieste) balso laikų
h=hashlib.sha256()
for p in sorted(glob.glob(D+'/*.py')+glob.glob(D+'/vidus/*.py')+glob.glob(D+'/balsas/laikai/*.json')+glob.glob(K+'/tex/*.png')+[K+'/miestas_ir_veikejai.py',K+'/daiktai_ir_scenos.py']):
    if os.path.basename(p) not in('montazas.py','uzrasai_lentose.py'):h.update(open(p,'rb').read().replace(b'\r\n',b'\n'))
os.makedirs(D+'/fr',exist_ok=True);VF=D+'/fr/versija.txt';ver=h.hexdigest();kadrai=glob.glob(D+'/fr/*.jpg')
if '--is-naujo' in sys.argv:
    for p in kadrai:os.remove(p)
elif kadrai and '--palikti' not in sys.argv and not(os.path.exists(VF) and open(VF).read()==ver):sys.exit(f'Scena ar užrašai pakeisti po to, kai sukurti {len(kadrai)} kadrai. Pridėk --is-naujo (kurti iš naujo) arba --palikti (naudoti esamus).')
open(VF,'w').write(ver)
env=dict(os.environ,RX=str(RX),SPP=os.environ.get('SPP','8'),TH=os.environ.get('TH',str(max(1,(os.cpu_count() or 4)//G))),TOWN_DIR=os.path.abspath(D))
f=lambda i:f'{D}/fr/{i:04d}.jpg'
def geras(i):
    try:
        with Image.open(f(i)) as im:im.load();return im.width==RX
    except OSError:return False
def yra(i):   # sugadinti ar kito dydžio kadrai perpaišomi
    if geras(i):return True
    if os.path.exists(f(i)):os.remove(f(i))
    return False
truksta=[i for i in range(N) if not yra(i)];dalys=sorted({i//DALIS for i in truksta});t0=time.time();baigta=0;print(f'Liko kadrų: {len(truksta)} iš {N}',flush=True)
def dalis(k):
    global baigta
    a,b=k*DALIS,min(N,(k+1)*DALIS);r=subprocess.run([sys.executable,'kadrai.py',str(a),str(b)],cwd=D,env=env,capture_output=True,text=True,encoding='utf8',errors='replace');blogi=[i for i in range(a,b) if not geras(i)]
    if blogi:raise RuntimeError(f'Nepavyko kadrai {blogi}:\n'+(r.stdout+r.stderr)[-1500:])
    baigta+=1;print(f'{baigta}/{len(dalys)} dalių, liko apie {(time.time()-t0)/baigta*(len(dalys)-baigta)/60:.0f} min.',flush=True)
with ThreadPoolExecutor(G) as p:
    try:
        for _ in p.map(dalis,dalys):pass
    except BaseException as e:p.shutdown(cancel_futures=True);sys.exit(str(e) or 'Nutraukta')
subprocess.run([sys.executable,'-W','ignore','montazas.py','audio'],cwd=D,env=env,check=True);subprocess.run([sys.executable,'montazas.py',OUT,str(RX)],cwd=D,env=env,check=True);print('Baigta:',os.path.abspath(D+'/'+OUT))
