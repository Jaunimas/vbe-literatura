# python montazas.py audio | python montazas.py out.mp4 [plotis]   balsas: seg_v/, kadrai: fr/, daina: song.mp3 (nepridėta)
import numpy as np, subprocess, scipy.io.wavfile as wf, scipy.signal as ss, os, sys, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D=os.environ.get('TOWN_DIR',os.path.dirname(os.path.abspath(__file__)));VO=D;sys.path[:0]=[D,D+'/vidus']
from tl5 import *
import tl5,laikai as L
from laikai import VS,END,g as gE,gi
fr=L.fr;S0=L.S0;S1=L.S1   # QUIET, DROP and every beat below stay in preview 4's beats
N=fr(END);B=D+'/../kodas/sriftas/LiberationSans-Bold.ttf'
W=int(sys.argv[2]) if len(sys.argv)>2 and sys.argv[1]!='still' else 540;H=W*16//9;K=W/1080
G={k:json.load(open(f'{VO}/balsas/{k}.json',encoding='utf8')) for k in VS};KEEP={'Claude','Tuesday','TUESDAY','I',"I'm"}
order=sorted(VS,key=VS.get)
for a,b in zip(order,order[1:]):
    if VS[a]+G[a]['d']>VS[b]+.03: print('OVERLAP',a,b,round(VS[a]+G[a]['d']-VS[b],2))
PAB=json.load(open(D+'/balso_tekstas.json',encoding='utf8'))['pabaigos_uzrasai']
cap=[];COL={'N':(240,226,110),'G':(255,170,190),'B':(150,205,255)};SHOUT={'i1','i2'}
for k in order:
    t0=VS[k];ws=[]
    for w,a_,b_ in G[k]['words']:
        if ws and (ws[-1][2]-ws[-1][1]<.17 or a_-ws[-1][1]<.17) and len(ws[-1][0])+len(w)<15: ws[-1]=[ws[-1][0]+' '+w,ws[-1][1],b_]
        else: ws.append([w,a_,b_])
    for j,(w,s,e) in enumerate(ws):
        end=ws[j+1][1] if j+1<len(ws) else e+.22
        cap.append((t0+s,t0+min(end,e+.5),w,COL['N'],1))
cap=[(s,min(e,cap[i+1][0]) if i+1<len(cap) else e,*r_) for i,(s,e,*r_) in enumerate(cap)]
STK=[(a+SHIFT,b+SHIFT,*r_) for a,b,*r_ in [(82.9+.3,84.6,'BUMT!',620,(255,90,60)),(85.5,86.4,'TRINKT!',430,(255,255,255)),(86.8,87.7,'PLIAUKŠT!',380,(255,255,255)),(89.0,90.6,'TRAKŠT!',560,(255,90,60))]]
def word(im,t,cy,size,k=1,fill=(240,226,110),rot=0,cx=540):
    f=ImageFont.truetype(B,int(size));l=Image.new('RGBA',(1500,360));d=ImageDraw.Draw(l)
    d.text((756,188),t,font=f,anchor='mm',fill=(0,0,0,170),stroke_width=13,stroke_fill=(0,0,0,170));d.text((750,180),t,font=f,anchor='mm',fill=fill,stroke_width=11,stroke_fill=(0,0,0))
    l=l.crop(l.getbbox());w=l.width*1.12*k;h=l.height*k
    if w>1020:h*=1020/w;w=1020
    l=l.resize((max(int(w*K),2),max(int(h*K),2)),Image.LANCZOS)
    if rot:l=l.rotate(rot,expand=True,resample=Image.BICUBIC)
    im.paste(l,(max(int(16*K),min(int(1064*K)-l.width,int(cx*K-l.width/2))),int(cy*K-l.height/2)),l)
yy,xx=np.mgrid[0:H,0:W];vig=(1-.26*(((xx/W-.5)*1.5)**2+((yy/H-.5)*1.5)**2))[...,None].astype('f4')
_r=np.random.default_rng(3);nz=[np.asarray(Image.fromarray((_r.random((9,5))*255).astype('u1')).resize((W*2,H),Image.BICUBIC),'f4')/255 for _ in range(2)]
def grade(a,b):
    x=np.clip((a-.05)*1.18,0,1);x=.45*x+.55*x*x*(3-2*x);g=(x@np.array([.3,.59,.11],'f4'))[...,None];o=(g+(x-g)*1.28)*np.array([1.02,1.0,.95],'f4')*vig
    for c,p in((3.6,.18),(8.8,.18),(94.35,.15),*((a+SHIFT,v) for a,v in((58,.5),(60,.12),(62,.35),(64,.35),(68,.3),(72,.35),(73,.3),(76.4,.35),(78,.95),(83.2,.35),(85,.2),(89,.35)))):
        if c<=b<c+.4:o=o+(1-o)*p*(1-(b-c)/.4)
    if QUIET<=b<DROP:   # the held breath: black and white, only the green stays
        g=(o@np.array([.3,.59,.11],'f4'))[...,None];gr=np.clip((o[...,1:2]-np.maximum(o[...,0:1],o[...,2:3])-.10)*6,0,1)*(b>=76.4+SHIFT);x=np.clip((g-.1)*1.5,0,1);w=min(1,(b-QUIET)/.15);o=o*(1-w)+w*(x*(1-gr)+o*gr)
    du=max(0,min(1,(b-79.2-SHIFT)/1.6))*.6 if b<82+SHIFT else .6*max(0,1-(b-82-SHIFT)/2.5)   # dust
    if du:
        s=int((b-70)*9*K)%W;n=(nz[0][:,s:s+W]*.6+nz[1][:,W-s:2*W-s]*.4)[...,None];m=np.clip(du*(.55+n*.9)*(.5+.6*yy[...,None]/H),0,.95);o=o*(1-m)+np.array([.80,.68,.55],'f4')*m
    return np.clip(o,0,1)
def frame(i):
    t=(i+.5)/FPS;b=gE(t/BT);p=f'{D}/fr/{i:04d}.jpg'
    im=Image.open(p).convert('RGB').resize((W,H),Image.LANCZOS);im=Image.fromarray((grade(np.asarray(im,'f4')/255,b)*255).astype('u1'))
    for s,e,w,x,fill in STK:
        if s<=b<e: u=min((b-s)/.18,1);word(im,w,x,150,.4+.75*u-.15*u*u,fill,12 if x<500 else -8,760 if x<400 else 330 if x<500 else 620)
    for s,e,w,c,z in cap:
        if s<=t<e: u=min((t-s)/.07,1);word(im,w,1800 if 57.3<=b-INS<75.6 or 94<=b<97 else 1400 if b<91+SHIFT else 1590,118*z,.55+.45*(1-(1-u)**3),c)
    if b>=38.35/BT+SHIFT:
        u=min((b-38.35/BT-SHIFT)*BT/.18,1);k=.6+.4*(1-(1-u)**3);[word(im,q['tekstas'],q['y'],q['dydis'],k,(240,226,110) if q.get('spalva')=='geltona' else (255,255,255)) for q in PAB]
    return im
if sys.argv[1]=='audio':
    r=44100;SONG=os.path.exists(D+'/song.mp3')
    if SONG:subprocess.run(['ffmpeg','-v','error','-y','-i',D+'/song.mp3','-ar','44100','-ac','2',D+'/song.wav'],check=True)
    else:print('song.mp3 nerasta: garso takelyje bus tik balsas ir garso efektai')
    S=wf.read(D+'/song.wav')[1]/32768. if SONG else np.zeros((44100*600,2));n=int(N/FPS*r);rng=np.random.default_rng(1);fx=np.zeros(n);T=np.arange(n)/r;Bt=np.interp(T/BT,np.linspace(0,END,40001),[gE(q) for q in np.linspace(0,END,40001)])
    # one uncut run of the song up to its quiet part, second half of the quiet part, then its own second drop. no loops
    J=int((L.QUIET+2)*BT*r);x=np.zeros((n,2));i0=int(S0*r);i1=int(S1*r)+J;x[:J]=S[i0:i0+J];x[J:]=S[i1:i1+n-J];c=int(.04*r);w_=np.linspace(0,1,c)[:,None];x[J-c:J]=S[i0+J-c:i0+J]*(1-w_)+S[i1-c:i1]*w_
    lp=lambda y,f:ss.sosfilt(ss.butter(2,f,fs=r,output='sos'),y,axis=0)
    lo=lp(x,1500);o_=np.interp(Bt,[0,86.5+INS,88+INS,120.6+INS,121.4+INS,129.6+INS,130.6+INS,tl5.END],[.25,.25,1,1,.15,.15,.8,.8])[:,None]   # muffled under speech, opens for the dance
    x=lo*(1-o_)+x*o_;g=np.interp(Bt,[0,86+INS,87.9+INS,88+INS,121+INS,121.6+INS,129.6+INS,130.4+INS,tl5.END],[.62,.62,.35,.95,.95,.4,.4,.8,.8]);x*=g[:,None]
    def add(b,s,v): i=int(gi(b)*BT*r);s=s[:max(0,n-i)];fx[i:i+len(s)]+=v*s
    tt=lambda d:np.arange(int(d*r))/r
    def noise(d,lo,hi): return ss.sosfilt(ss.butter(2,[lo,hi],'band',fs=r,output='sos'),rng.standard_normal(int(d*r)))
    def thud(b,v,f=75): k=tt(.5);add(b,(np.sin(2*np.pi*f*k*np.exp(-3*k))+noise(.5,200,3000)*.6)*np.exp(-12*k),v)
    def tone(b,f,v,d=.5,dec=6,f2=None): k=tt(d);fq=f+(0 if f2 is None else (f2-f))*k/d;add(b,np.sin(2*np.pi*np.cumsum(fq)/r)*np.exp(-dec*k),v)
    def whoosh(b,v,d=.3): k=tt(d);add(b-d*.6/BT,noise(d,500,6000)*np.sin(np.pi*k/d)**2,v)
    k=tt(.8);add(0,noise(.8,250,1800)*np.sin(np.pi*k/.8)**2,.5);thud(3.6,.8);thud(8.8,.8);tone(9.5,900,.12,.25,8,500);thud(10.5,.4,130)
    for b in(10.8,12.7):k=tt(.55);add(b,noise(.55,90,420)*np.sin(np.pi*k/.55)*(.6+.4*np.sign(np.sin(2*np.pi*28*k))),.5)
    k=tt(.35);add(22.2,noise(.35,1500,5000)*np.sin(2*np.pi*9*k)**2,.3)
    thud(28.2,1.0,60);thud(29.9,.3,160);tone(33.6,1318,.12,.4,5);k=tt(.35);add(34.3,np.sign(np.sin(2*np.pi*140*k)),.09)
    whoosh(46.9,.3)
    for b in(10.5,14.4,24.7,35.2,62.3,84.7,90.4):whoosh(b,.30,.38)
    whoosh(96.2,.4,.6);whoosh(121.2,.35,.4);whoosh(130.4,.3,.4)
    _add=add;add=lambda b,s_,v:_add(b+INS,s_,v)
    thud(42.1,.8,110);tone(42.2,1800,.12,.4,8,900)
    for j,q in enumerate((880,1108,1318,1760)):tone(46.8+j*.2,q,.10,1.0,4)
    whoosh(53.8,.35)
    for b in(57.3,65,68,72.5,75.6):whoosh(b,.4)
    for i in range(8):tone(57.3+(i+1)/1.5,620+50*i,.10,.12,25)
    thud(63.4,.7,90)
    for b in(65.35,66.05,66.75):thud(b,.35,180)
    thud(68.3,.5,120);thud(70.4,.3,140);thud(71.1,.3,140);tone(73.2,1568,.12,.35,8);tone(74.2,220,.16,.4,7)
    for i in range(41):thud(75.75+i*.098,.13+.003*i,130+3*i)
    thud(79.9,.5,90);k=tt(.5);add(94.4-INS,np.sign(np.sin(2*np.pi*(180-60*k)*k))*np.exp(-5*k),.10)
    add=lambda b,s_,v:_add(b+SHIFT,s_,v)   # from here on: preview 2's beats
    k=tt(.8);add(58-.8/BT,noise(.8,600,7000)*(k/.8)**2.5,.45);thud(58,.9,55)
    for b in(62,64,68,72,73):whoosh(b,.45)
    for b in np.arange(58,74):thud(b,.28,95)
    for j,b in enumerate((60,62,64,66,68,72)):tone(b,988*2**(j/12),.13,.35,9);tone(b+.12,1480*2**(j/12),.10,.35,9)
    for b in np.arange(62,64,.25):add(b,noise(.07,2000,7000)*np.hanning(int(.07*r))[:len(noise(.07,2000,7000))],.35)
    tone(68.8,2600,.10,.12,12,3400);tone(71.3,2900,.12,.2,8,1700)
    add(75.6,noise(.12,1800,7000)*np.exp(-20*tt(.12)),.6)
    for j,q in enumerate((1047,1319,1568,2093)):tone(76.4+j*.12,q,.12,.9,4)
    k=tt(.5);add(78-.5/BT,noise(.5,800,8000)*(k/.5)**3,.5)
    k=tt(1.8);add(78,np.sin(2*np.pi*48*k)*np.exp(-2.5*k),.8);add(78,noise(1.8,40,1200)*np.exp(-1.8*k)*(1+.5*np.sign(np.sin(2*np.pi*11*k))),.9)
    thud(83.2,1.0,60)
    for b in np.arange(83,103,.5):
        v=.38 if b<91 else .09
        if rng.random()<.85:thud(b+rng.random()*.3,v*(.5+rng.random()),rng.integers(90,260))
        if b<91 and rng.random()<.35:tone(b,rng.integers(500,1400),.1,.2,10,300)
    k=tt(.4);add(89,noise(.4,900,8000)*np.exp(-16*k),1.0);tone(98.6,2093,.08,.8,5)
    v=np.zeros(n);bed=(x+fx[:,None]*.6).mean(1);dk=np.ones(n)
    for q in order:
        _,s=wf.read(f'{VO}/balsas/{q}.wav');s=s/32768.;s=s*(.15/np.sqrt((s[abs(s)>.02]**2).mean()));i=int(VS[q]*r);s=s[:n-i];v[i:i+len(s)]+=s
    # steady ducking over each spoken stretch, so the music doesn't pump
    for a_,b_ in((0,.3+VS['f4']+G['f4']['d']),(VS['k1']-.1,VS['k2']+G['k2']['d']+.1)):
        i,j=int(a_*r),int(b_*r);q_=float(np.sqrt((x[i:j].mean(1)**2).mean()));dk[i:j]=min(1,.062/max(q_,1e-6))
    f=int(.12*r);dk=np.convolve(np.pad(dk,(f,f),'edge'),np.ones(f)/f,'same')[f:-f]
    env=np.ones(n);tl_=int(.6*r);env[-tl_:]=np.linspace(1,0,tl_)**1.5
    o=np.tanh((x*.82*dk[:,None]+fx[:,None]*.6*(.55+.45*(dk[:,None]>.9)))*env[:,None]+v[:,None]*1.35);wf.write(D+'/mix.wav',r,(o*.97*32767).astype('i2'))
    bb=x*.82*dk[:,None]
    if SONG:
     for q in order: i=int(VS[q]*r);j=i+int(G[q]['d']*r);print(q,round(20*np.log10(np.sqrt((v[i:j]**2).mean())*1.35/max(np.sqrt((bb[i:j]**2).mean()),1e-6)),1),end=' ')
    # is anything repeating? best self-similarity of the mix at whole-bar lags
    print('\nlen',n/r,'peak',abs(o).max(),'level per 4 beats',[int(100*np.sqrt((o[int(b*BT*r):int((b+4)*BT*r)]**2).mean())) for b in range(0,END-3,4)]);sys.exit()
if sys.argv[1]=='still':
    ims=[frame(int(a)).resize((180,320)) for a in sys.argv[2:]];c=11;S=Image.new('RGB',(180*c,320*((len(ims)+c-1)//c)))
    for i,m in enumerate(ims):S.paste(m,(i%c*180,i//c*320))
    S.save(D+'/perziura.jpg',quality=88);sys.exit()
from multiprocessing import Pool
def by(i): return frame(i).tobytes()
if __name__=='__main__':
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',D+'/mix.wav','-c:v','libx264','-crf','22','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
    with Pool(4) as q:
        for d in q.imap(by,range(N),chunksize=8):p.stdin.write(d)
    p.stdin.close();print(p.wait(),N)
