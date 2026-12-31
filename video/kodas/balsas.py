# Įgarsina tekstas.json arba balso_tekstas.json eilutes: python kodas/balsas.py sablonas [eilutės id ...]
# Pirmą kartą atsisiunčia balso (129 MB) ir kalbos atpažinimo (488 MB) modelius į video/modeliai/.
# Kiekvieną eilutę įrašo kelis kartus, atpažinimu patikrina ir palieka aiškiausią. Rezultatas: balsas/<id>.wav ir .json su žodžių laikais.
import sys,os,json,re,subprocess,tarfile,urllib.request
import numpy as np,soundfile as sf,sherpa_onnx as so
from scipy.signal import resample_poly
D=os.path.abspath(sys.argv[1]);MD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','modeliai');U='https://github.com/k2-fsa/sherpa-onnx/releases/download/'
TTS='sherpa-onnx-supertonic-3-tts-int8-2026-05-11';ASR='sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8'
BALSAS=7;GREICIAI=(1.0,1.05,.95,1.1,1.0,1.05)
def gauk(kind,n):
    p=os.path.join(MD,n)
    if not os.path.isdir(p):
        os.makedirs(MD,exist_ok=True);print('siunčiu',n);f=p+'.tar.bz2';urllib.request.urlretrieve(U+kind+'/'+n+'.tar.bz2',f)
        with tarfile.open(f) as t:t.extractall(MD,filter='data')
        os.remove(f)
    return p+'/'
T=gauk('tts-models',TTS);R=gauk('asr-models',ASR);th=min(4,os.cpu_count() or 4)
tts=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(num_threads=th,supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=T+'duration_predictor.int8.onnx',text_encoder=T+'text_encoder.int8.onnx',
  vector_estimator=T+'vector_estimator.int8.onnx',vocoder=T+'vocoder.int8.onnx',tts_json=T+'tts.json',unicode_indexer=T+'unicode_indexer.bin',voice_style=T+'voice.bin'))))
asr=so.OfflineRecognizer.from_transducer(encoder=R+'encoder.int8.onnx',decoder=R+'decoder.int8.onnx',joiner=R+'joiner.int8.onnx',tokens=R+'tokens.txt',model_type='nemo_transducer',num_threads=th)
W=lambda s:re.sub(r'[^\w]','',s.lower())
def sakyk(x,v):
    g=so.GenerationConfig();g.sid=BALSAS;g.speed=v;g.num_steps=14;g.extra={'lang':'lt'};a=tts.generate(x,g);s=np.array(a.samples,'f4');i=np.where(abs(s)>.012)[0];return s[max(0,i[0]-300):i[-1]+900],a.sample_rate
def klausyk(a,sr):
    a=np.concatenate([np.zeros(4800),resample_poly(a,16000//np.gcd(16000,sr),sr//np.gcd(16000,sr)),np.zeros(6400)]).astype('f4');s=asr.create_stream();s.accept_waveform(16000,a);asr.decode_stream(s);w=[]
    for t,z in zip(s.result.tokens,s.result.timestamps):
        if t[0] in ' ▁' or not w:w.append([t.strip(' ▁'),max(0,z-.3)])
        else:w[-1][0]+=t
    return [(W(x),z) for x,z in w if W(x)]
def skirt(a,b):   # kiek raidžių skiriasi
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1):q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
os.makedirs(D+'/balsas',exist_ok=True)
for e in json.load(open(D+('/balso_tekstas.json' if os.path.exists(D+'/balso_tekstas.json') else '/tekstas.json'),encoding='utf8'))['eilutes']:
    if sys.argv[2:] and e['id'] not in sys.argv[2:]:continue
    x=e.get('sakyk',e['tekstas']);best=None    # „sakyk“: kaip tarti, jei rašoma kitaip (pvz., Klod)
    for v in GREICIAI:
        a,sr=sakyk(x,v);h=klausyk(a,sr);k=skirt(''.join(w for w,_ in h),W(x))/len(W(x))
        if best is None or k<best[0]:best=(k,a,sr,h)
    k,a,sr,h=best;f=f"{D}/balsas/{e['id']}.wav";sf.write(f+'.tmp.wav',a,sr);p=e.get('aukstis',1)      # „aukstis“: 0.74 = žemas rašiklio balsas
    subprocess.run(['ffmpeg','-v','error','-y','-i',f+'.tmp.wav','-af',f'asetrate={int(sr*p)},atempo={1/p:.4f},aresample=44100','-ar','44100',f],check=True);os.remove(f+'.tmp.wav')
    d=sf.info(f).duration;xs=[];n=0
    for w,t in h:xs.append((n,t));n+=len(w)
    xs.append((n or 1,d-.03));ws=e['tekstas'].split();m=sum(len(W(w)) for w in ws);c=0;out=[]
    for w in ws:s=np.interp(c/m*xs[-1][0],*zip(*xs));c+=len(W(w));out.append([w,round(float(s),2),round(float(np.interp(c/m*xs[-1][0],*zip(*xs))),2)])
    F=[f[:-4]+'.json']+([f"{D}/balsas/laikai/{e['id']}.json"] if os.path.isdir(D+'/balsas/laikai') else [])
    for q in F:json.dump(dict(d=d,who='N',text=e['tekstas'],words=out),open(q,'w',encoding='utf8'),ensure_ascii=False)
    print('',end='');print(e['id'],f'{d:.2f} s, neatitikimas {k:.0%}, išgirsta:',' '.join(w for w,_ in h),'  <- PAKLAUSYK arba perrašyk sakinį' if k>.25 else '')
