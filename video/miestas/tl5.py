# timing of preview 3 (52 s). from beat 88 on it is preview 2's timeline, SHIFT beats later
BT=60/154.7;FPS=24;INS=9;SHIFT=39;END=143;APP=97;QUIET=113;DROP=117   # INS: extra beats for the longer wall line
from tl4 import SH as _S
SH={1:(0,10.5),2:(10.5,14.4),3:(14.4,19.3),4:(19.3,24.6),5:(24.6,35.2),6:(35.2,50)}
SH.update({n:(a+INS,b+INS) for n,(a,b) in {7:(41,53.2),8:(53.2,57.3),22:(57.3,65),23:(65,68),24:(68,72.5),25:(72.5,75.6),26:(75.6,81.4),9:(81.4,88)}.items()})
SH.update({n:(a+SHIFT,b+SHIFT) for n,(a,b) in _S.items() if n>=10})
VS=dict(a1=.05,a2=.84,a3=2.81,b1=4.03,b2=5.63,b3=7.57,b4=8.45,c1=9.53,c2=11.31,c3=12.65,d1=13.72,d2=14.2,d3=15.42,d4=16.55,d5=18.2,e1=16.36,e2=17.29,e3=18.08,
 g1=20.67,g2=22.24,g3=25.23,g4=26.43,g5=28.15,g6=29.35,f3=31.6,f4=33.04,k1=35.55+SHIFT*BT,k2=37.4+SHIFT*BT)
for k in VS:
    if k[0] in 'efg':VS[k]+=INS*BT
S0=86.92-QUIET*BT;S1=90.02-DROP*BT
fr=lambda b:round(b*BT*FPS)
