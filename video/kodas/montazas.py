# Spalvos, titrai, garsas, MP4: python kodas/montazas.py sablonas [plotis] -> sablonas/video.mp4
#   python kodas/montazas.py sablonas still 0.8 3 5   tik peržiūra iš fr/ kadrų -> sablonas/perziura.png
import numpy as np,subprocess,scipy.io.wavfile as wf,os,sys,json
from PIL import Image,ImageDraw,ImageFont
D=os.path.abspath(sys.argv[1]);still='still' in sys.argv;FPS=24;J=json.load(open(D+'/tekstas.json',encoding='utf8'));END=J['trukme'];N=round(END*FPS)
B=os.path.dirname(os.path.abspath(__file__))+'/sriftas/LiberationSans-Bold.ttf';W=int(sys.argv[2]) if len(sys.argv)>2 and not still else 540;H=W*16//9;K=W/1080
COL=dict(geltona=(240,226,110),raudona=(255,84,70),balta=(255,255,255));E=sorted(J['eilutes'],key=lambda e:e['t']);G={e['id']:json.load(open(f"{D}/balsas/{e['id']}.json",encoding='utf8')) for e in E}
cap=[]
for e in E:   # po žodį; labai trumpi žodžiai jungiami
    ws=[]
    for w,a,b in G[e['id']]['words']:
        if ws and (ws[-1][2]-ws[-1][1]<.2 or b-a<.17) and len(ws[-1][0])+len(w)<16:ws[-1]=[ws[-1][0]+' '+w,ws[-1][1],b]
        else:ws.append([w,a,b])
    for j,(w,s,z) in enumerate(ws):cap.append((e['t']+s,e['t']+(ws[j+1][1] if j+1<len(ws) else z+.2),w,COL[e.get('spalva','geltona')],e.get('y',1560)))
def word(im,t,cy,size,k=1,fill=COL['geltona']):
    f=ImageFont.truetype(B,int(size));l=Image.new('RGBA',(1900,360));d=ImageDraw.Draw(l)
    d.text((956,188),t,font=f,anchor='mm',fill=(0,0,0,170),stroke_width=13,stroke_fill=(0,0,0,170));d.text((950,180),t,font=f,anchor='mm',fill=fill,stroke_width=11,stroke_fill=(0,0,0))
    l=l.crop(l.getbbox());w=l.width*1.06*k;h=l.height*k
    if w>1000:h*=1000/w;w=1000
    l=l.resize((max(int(w*K),2),max(int(h*K),2)),Image.LANCZOS);im.paste(l,(int(540*K-l.width/2),int(cy*K-l.height/2)),l)
yy,xx=np.mgrid[0:H,0:W];vig=(1-.24*(((xx/W-.5)*1.5)**2+((yy/H-.5)*1.5)**2))[...,None].astype('f4')
def grade(a,t):
    x=np.clip((a-.05)*1.18,0,1);x=.45*x+.55*x*x*(3-2*x);g=(x@np.array([.3,.59,.11],'f4'))[...,None];o=(g+(x-g)*1.32)*np.array([1.02,1.0,.95],'f4')*vig
    for c,p in J.get('blyksniai',[]):
        if c<=t<c+.17:o=o+(1-o)*p*(1-(t-c)/.17)
    return np.clip(o,0,1)
def frame(i):
    t=(i+.5)/FPS;im=Image.open(f'{D}/fr/{i:04d}.jpg').convert('RGB').resize((W,H),Image.LANCZOS);im=Image.fromarray((grade(np.asarray(im,'f4')/255,t)*255).astype('u1'));pop=lambda s:.55+.45*(1-(1-min((t-s)/.09,1))**3)
    for i_,(s,e,w,c,y) in enumerate(cap):
        if s<=t<min(e,cap[i_+1][0] if i_+1<len(cap) else e):word(im,w,y,118,pop(s),c)
    for u in J.get('uzrasai',[]):
        if u['nuo']<=t<u.get('iki',END+1):word(im,u['tekstas'],u['y'],u['dydis'],pop(u['nuo']),COL[u.get('spalva','balta')])
    return im
def garsas():
    r=44100;n=int(END*r);vo=np.zeros(n);mu=np.zeros(n);env=np.ones(n)
    if J.get('muzika'):
        if J['muzika']=='sava':J['muzika']='_sava.wav';subprocess.run([sys.executable,os.path.dirname(os.path.abspath(__file__))+'/muzika.py',str(END),D+'/_sava.wav'],check=True)   # arba savo failo vardas
        subprocess.run(['ffmpeg','-v','error','-y','-i',os.path.join(D,J['muzika']),'-ar','44100','-ac','1',D+'/_m.wav'],check=True);m=wf.read(D+'/_m.wav')[1]/32768.;os.remove(D+'/_m.wav');mu[:len(m)]=m[:n]*.55
    for e in E:
        s=wf.read(f"{D}/balsas/{e['id']}.wav")[1]/32768.;s*=.15/np.sqrt((s[abs(s)>.02]**2).mean());i=int(e['t']*r);s=s[:n-i];vo[i:i+len(s)]+=s;env[max(0,i-2200):i+len(s)+3500]=.36   # muzika pritildoma po balsu
    f=int(.09*r);env=np.convolve(np.pad(env,(f,f),'edge'),np.ones(f)/f,'same')[f:-f];o=np.tanh(mu*env+vo*1.35);wf.write(D+'/mix.wav',r,(o*.96*32767).astype('i2'))
def by(i):return frame(i).tobytes()
if __name__=='__main__':
    if still:
        I=[frame(int(float(a)*FPS)) for a in sys.argv[3:]];S=Image.new('RGB',(W*len(I),H));[S.paste(m,(i*W,0)) for i,m in enumerate(I)];S.save(D+'/perziura.png');sys.exit()
    from multiprocessing import Pool
    garsas();p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',D+'/mix.wav','-c:v','libx264','-crf','20','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',D+'/video.mp4'],stdin=subprocess.PIPE)
    with Pool(min(4,os.cpu_count() or 4)) as q:
        for d in q.imap(by,range(N),chunksize=8):p.stdin.write(d)
    p.stdin.close();print('video.mp4','klaida' if p.wait() else 'paruoštas',N,'kadr.')
