# Sava fono muzika (150 dūžių per minutę), be svetimų teisių: python kodas/muzika.py 20 muzika.wav
import sys,numpy as np,scipy.signal as ss,scipy.io.wavfile as wf
r=44100;BT=.4;n=int(float(sys.argv[1])*r);rng=np.random.default_rng(1);o=np.zeros(n);tt=lambda d:np.arange(int(d*r))/r;mf=lambda m:440*2**((m-69)/12)
def band(s,lo,hi):return ss.sosfilt(ss.butter(2,[lo,hi],'band',fs=r,output='sos'),s)
def put(t,s,v):
    i=int(t*r)
    if i<n:s=s[:n-i];o[i:i+len(s)]+=v*s
k=tt(.35);kick=np.sin(2*np.pi*np.cumsum(48+130*np.exp(-28*k))/r)*np.exp(-9*k)
k=tt(.2);clap=band(rng.standard_normal(len(k)),900,6000)*np.exp(-22*k);k=tt(.05);hat=band(rng.standard_normal(len(k)),7000,15000)*np.exp(-70*k)
def bell(m):k=tt(.22);f=mf(m);return band(np.sign(np.sin(2*np.pi*f*k))+.8*np.sign(np.sin(2*np.pi*f*1.48*k)),400,5000)*np.exp(-13*k)
def bass(m,d):k=tt(d);return np.tanh(2.2*np.sin(2*np.pi*mf(m)*k))*np.minimum(1,(d-k)/.03)*np.exp(-1.5*k)
ROOT=[33,33,29,31];MEL=[[(0,69),(.75,72),(1.5,76),(2,74),(2.75,72),(3.5,69)],[(0,69),(.75,72),(1.5,76),(2,79),(3,76),(3.5,74)],[(0,72),(.75,69),(1.5,65),(2,69),(2.75,72),(3.5,74)],[(0,71),(.75,74),(1.5,79),(2,77),(2.75,74),(3.25,71),(3.5,67)]]
for bar in range(int(n/r/(4*BT))+1):
    t=bar*4*BT;c=bar%4
    for q in range(8):
        put(t+q*BT/2,hat,.16 if q%2 else .1)
        if q in(0,3,4,6):put(t+q*BT/2,kick,.8)
        if q in(2,6):put(t+q*BT/2,clap,.45)
        if q in(0,3,6):put(t+q*BT/2,bass(ROOT[c],BT*(1.4 if q<6 else .9)),.42)
    for b,m in MEL[c]:put(t+b*BT,bell(m),.2)
e=int(.35*r);o[-e:]*=np.linspace(1,0,e);wf.write(sys.argv[2],r,(np.tanh(o*.7)*32767).astype('i2'))
