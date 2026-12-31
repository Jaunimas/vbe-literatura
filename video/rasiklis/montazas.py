# python montazas.py audio | python montazas.py still <sekundės...> | python montazas.py out.mp4 [plotis]
import numpy as np,subprocess,scipy.io.wavfile as wf,scipy.signal as ss,os,sys,json
from PIL import Image,ImageDraw,ImageFont
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
from tm import *
B=D+'/../kodas/sriftas/LiberationSans-Bold.ttf';W=int(sys.argv[2]) if len(sys.argv)>2 and sys.argv[1]!='still' else 540;H=W*16//9;K=W/1080
G={k:json.load(open(f'{D}/seg/{k}.json',encoding='utf8')) for k in VS};order=sorted(VS,key=VS.get);PENV=lambda k:k[0] in 'bz'
Y=(240,226,110);R_=(255,84,70);cap=[]
for k in order:
    t0=VS[k]
    if PENV(k): cap.append((t0,t0+G[k]['d']+.12,G[k]['text'].upper(),R_));continue
    ws=[]
    for w,a,b in G[k]['words']:
        if ws and (ws[-1][2]-ws[-1][1]<.2 or b-a<.17) and len(ws[-1][0])+len(w)<16: ws[-1]=[ws[-1][0]+' '+w,ws[-1][1],b]
        else: ws.append([w,a,b])
    for j,(w,s,e) in enumerate(ws): cap.append((t0+s,t0+(ws[j+1][1] if j+1<len(ws) else e+.2),w,Y))
cap=[(s,min(e,cap[i+1][0]) if i+1<len(cap) else e,w,c) for i,(s,e,w,c) in enumerate(cap)]
def word(im,t,cy,size,k=1,fill=Y,rot=0,cx=540):
    f=ImageFont.truetype(B,int(size));l=Image.new('RGBA',(1900,360));d=ImageDraw.Draw(l)
    d.text((956,188),t,font=f,anchor='mm',fill=(0,0,0,170),stroke_width=13,stroke_fill=(0,0,0,170));d.text((950,180),t,font=f,anchor='mm',fill=fill,stroke_width=11,stroke_fill=(0,0,0))
    l=l.crop(l.getbbox());w=l.width*1.06*k;h=l.height*k
    if w>1000:h*=1000/w;w=1000
    l=l.resize((max(int(w*K),2),max(int(h*K),2)),Image.LANCZOS)
    if rot:l=l.rotate(rot,expand=True,resample=Image.BICUBIC)
    im.paste(l,(int(cx*K-l.width/2),int(cy*K-l.height/2)),l)
yy,xx=np.mgrid[0:H,0:W];vig=(1-.24*(((xx/W-.5)*1.5)**2+((yy/H-.5)*1.5)**2))[...,None].astype('f4')
FL=[(.38,.5),(LAND[0],.2),(LAND[1],.2),(LAND[2],.25),(7.5,.8),(23.02,.25)]
def grade(a,t):
    x=np.clip((a-.05)*1.18,0,1);x=.45*x+.55*x*x*(3-2*x);g=(x@np.array([.3,.59,.11],'f4'))[...,None];o=(g+(x-g)*1.32)*np.array([1.02,1.0,.95],'f4')*vig
    for c,p in FL:
        if c<=t<c+.17:o=o+(1-o)*p*(1-(t-c)/.17)
    return np.clip(o,0,1)
def frame(i):
    t=(i+.5)/FPS;im=Image.open(f'{D}/fr/{i:04d}.jpg').convert('RGB').resize((W,H),Image.LANCZOS);im=Image.fromarray((grade(np.asarray(im,'f4')/255,t)*255).astype('u1'))
    pop=lambda s:.55+.45*(1-(1-min((t-s)/.09,1))**3)
    for s,e,w,c in cap:
        if s<=t<e:
            if c==R_:word(im,w,330 if t<20 else 1560,150,pop(s)*(1+.03*np.sin(t*60)),c,5*np.sin(t*40)*max(0,1-(t-s)/.4)-3)
            else:word(im,w,1852 if 10.9<t<16.1 else 1560,100 if 10.9<t<16.1 else 118,pop(s),c)
    if t>=21.0:
        k=pop(21.0);word(im,'VBE literatūra',200,128,k);word(im,'nemokamas „Claude“ įrankis',335,76,k,(255,255,255));word(im,'„GitHub“ platformoje',430,76,k,(255,255,255));word(im,'nuoroda – aprašyme',1700,66,k,(255,255,255))
        word(im,'Balsas sukurtas kompiuteriu',1810,38,1,(225,225,225))
    return im
if sys.argv[1]=='audio':
    r=44100;n=int(END*r);rng=np.random.default_rng(1);BT=.4   # own music, 150 BPM, 64 beats
    tt=lambda d:np.arange(int(d*r))/r
    def noise(d,lo,hi):return ss.sosfilt(ss.butter(2,[lo,hi],'band',fs=r,output='sos'),rng.standard_normal(int(d*r)))
    def put(buf,t,s,v):
        i=int(t*r)
        if i<n: s=s[:n-i];buf[i:i+len(s)]+=v*s
    dr,ba,me,fx,vo=(np.zeros(n) for _ in range(5));mf=lambda m:440*2**((m-69)/12)
    k=tt(.35);kick=np.sin(2*np.pi*np.cumsum(48+130*np.exp(-28*k))/r)*np.exp(-9*k)
    k=tt(.2);clap=noise(.2,900,6000)*np.exp(-22*k);k=tt(.05);hat=noise(.05,7000,15000)*np.exp(-70*k)
    def cow(m,d=.22):
        k=tt(d);f=mf(m);return ss.sosfilt(ss.butter(2,[400,5000],'band',fs=r,output='sos'),np.sign(np.sin(2*np.pi*f*k))+.8*np.sign(np.sin(2*np.pi*f*1.48*k)))*np.exp(-13*k)
    def bass(m,d):k=tt(d);return np.tanh(2.2*np.sin(2*np.pi*mf(m)*k))*np.minimum(1,(d-k)/.03)*np.exp(-1.5*k)
    ROOT=[33,33,29,31];MEL=[[(0,69),(.75,72),(1.5,76),(2,74),(2.75,72),(3.5,69)],[(0,69),(.75,72),(1.5,76),(2,79),(3,76),(3.5,74)],[(0,72),(.75,69),(1.5,65),(2,69),(2.75,72),(3.5,74)],[(0,71),(.75,74),(1.5,79),(2,77),(2.75,74),(3.25,71),(3.5,67)]]
    for bar in range(16):
        t0=bar*4*BT;c=bar%4
        for q in range(8):
            t=t0+q*BT/2;full=t>=7.55 and t<21.9;run=.38<=t<6.9
            if not(full or run):continue
            put(dr,t,hat,.16 if q%2 else .10)
            if full and q in(0,3,4,6):put(dr,t,kick,.8)
            if run and q%2==0:put(dr,t,kick,.6)
            if q in(2,6):put(dr,t,clap,.45 if full else .22)
            if full and q in(0,3,6):put(ba,t,bass(ROOT[c],BT*(1.4 if q<6 else .9)),.42)
            if run:put(ba,t,bass(ROOT[c]+(12 if q%2 else 0),BT*.42),.26)
        for b_,m in MEL[c]:
            t=t0+b_*BT
            if 7.55<=t<21.9:put(me,t,cow(m),.20)
    for t in np.arange(23.4,25.0,BT):put(dr,t,hat,.12)
    for j,m in enumerate((57,64,69,72)):put(me,24.75,cow(m,.6)[:],.13)
    def thud(t,v,f=70):k=tt(.5);put(fx,t,(np.sin(2*np.pi*f*k*np.exp(-3*k))+noise(.5,150,2500)*.6)*np.exp(-11*k),v)
    def whoosh(t,v,d=.35):k=tt(d);put(fx,t,noise(d,400,6000)*np.sin(np.pi*k/d)**2,v)
    def tone(t,f,v,d=.4,dec=7,f2=None):k=tt(d);fq=f+(0 if f2 is None else f2-f)*k/d;put(fx,t,np.sin(2*np.pi*np.cumsum(fq)/r)*np.exp(-dec*k),v)
    k=tt(.38);put(fx,0,np.sin(2*np.pi*np.cumsum(1500-2300*k)/r)*.3+noise(.38,500,5000)*(k/.38)**2,.5);thud(.38,1.1,60)
    for t in LAND:whoosh(t-.45,.3);thud(t,.95,75);k=tt(.3);put(fx,t+.03,noise(.3,1200,4500)*np.exp(-14*k),.35)
    whoosh(6.3,.4,.6);k=tt(.45);put(fx,7.05,np.sin(2*np.pi*np.cumsum(300+1700*k)/r)*(k/.45),.16)
    thud(7.5,1.1,50);[tone(7.55+j*.06,q,.12,1.0,4) for j,q in enumerate((880,1109,1319,1760))];whoosh(7.55,.45,.6);thud(8.3,.5,90)
    whoosh(10.7,.45,.4)
    for i in range(9):tone(11.8+i*.205,640+45*i,.09,.12,25)
    whoosh(13.85,.4);whoosh(14.93,.4)
    for t in(14.2,14.46,14.72):thud(t,.28,190)
    for t in(15.2,15.42,15.64):thud(t,.28,140)
    whoosh(15.95,.6,.5);k=tt(2.5);put(fx,16.4,noise(2.5,250,1600)*np.sin(np.pi*k/2.5)*(1+.4*np.sin(2*np.pi*1.2*k)),.3);thud(19.25,.7,80)
    for j,q in enumerate((1047,1319,1568)):tone(21.0+j*.07,q,.10,.7,5)
    for t in(22.3,22.62,22.93):thud(t,.3,110)
    tone(22.55,1800,.12,.47,1,500);tone(23.02,320,.35,.35,9,180);thud(23.02,.35,160)
    for q in order:
        _,s=wf.read(f'{D}/seg/{q}.wav');s=s/32768.;s=s*((.16 if PENV(q) else .15)/np.sqrt((s[abs(s)>.02]**2).mean()));put(vo,VS[q],s,1)
    mu=dr+ba+me;env=np.ones(n)*1.0
    for q in order:env[int((VS[q]-.05)*r):int((VS[q]+G[q]['d']+.08)*r)]=.36
    f=int(.09*r);env=np.convolve(np.pad(env,(f,f),'edge'),np.ones(f)/f,'same')[f:-f]
    dl=int(.011*r);L_=mu*.55*env;S=np.stack([L_+.10*np.roll(me,dl)*env,L_+.10*np.roll(me,2*dl)*env],1)
    o=np.tanh(S+(fx*.5*(.6+.4*(env>.9)))[:,None]+vo[:,None]*1.35);o[-int(.35*r):]*=np.linspace(1,0,int(.35*r))[:,None];wf.write(D+'/mix.wav',r,(o*.96*32767).astype('i2'))
    bed=S.mean(1)+fx*.5
    for q in order:i=int(VS[q]*r);j=i+int(G[q]['d']*r);print(q,round(20*np.log10(np.sqrt((vo[i:j]**2).mean())*1.35/np.sqrt((bed[i:j]**2).mean())),1),end=' ')
    print('peak',abs(o).max(),[int(100*np.sqrt((o[int(a*r):int((a+1.6)*r)]**2).mean())) for a in np.arange(0,25.5,1.6)]);sys.exit()
if sys.argv[1]=='still':
    ims=[frame(int(float(a)*FPS)).resize((230,409),Image.LANCZOS) for a in sys.argv[2:]];c=9;S=Image.new('RGB',(230*c,409*((len(ims)+c-1)//c)))
    for i,m in enumerate(ims):S.paste(m,(i%c*230,i//c*409))
    S.save(D+'/perziura.png');sys.exit()
from multiprocessing import Pool
def by(i):return frame(i).tobytes()
if __name__=='__main__':
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',D+'/mix.wav','-c:v','libx264','-crf','20','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
    with Pool(4) as q:
        for d in q.imap(by,range(N),chunksize=8):p.stdin.write(d)
    p.stdin.close();print(p.wait(),N)
