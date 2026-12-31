# Laikai apskaičiuojami iš balso įrašų (balsas/laikai/), ranka keisti nereikia.
# Lithuanian timing. The scene stays in preview 4's beats ("EN beats"); g(LT beat) says which EN beat to show.
import json,os,numpy as np
from scipy.interpolate import PchipInterpolator as _P
import sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/vidus')
import tl5
from tl5 import BT,FPS
D=os.path.dirname(os.path.abspath(__file__));G={f[:-5]:json.load(open(f'{D}/balsas/laikai/{f}',encoding='utf8')) for f in os.listdir(D+'/balsas/laikai') if f.endswith('.json')}
w=lambda k,i:G[k]['words'][min(i,len(G[k]['words'])-1)][1]
GAP=dict(a1=.04,a2=.08,a3=.12,b1=.14,b2=.10,b3=.10,b4=.08,c1=.12,c2=.34,c3=.08,d1=.16,d2=.06,d4=.10,d5=.20,e1=.18,e2=.14,e3=.16,g1=.12,g3=.12,g5=.10,f3=.16,f4=.14)
def lay(x):
    t=0;V={}
    for k,q in GAP.items(): t+=q+(x if k in('c2','d5','e2','e3','f3','f4') else 0);V[k]=t;t+=G[k]['d']
    return V
def tail(V): return (V['f4']+G['f4']['d'])/BT+1.0     # LT beat that shows EN beat 97
V=lay(0);D_=int(np.ceil(tail(V)-97));x=(97+D_-tail(V))*BT/6;VS=lay(x)       # whole-beat shift, so the dance stays on the song
SHL=D_                                                                      # LT beat = EN beat + SHL from the dance on
VS['k1']=tl5.VS['k1']+SHL*BT;VS['k2']=max(tl5.VS['k2']+SHL*BT,VS['k1']+G['k1']['d']+.18)
at=lambda k,i=None:(VS[k]+(G[k]['d'] if i=='e' else 0 if i is None else w(k,i)))/BT
KN=[(0,0),(at('a2'),2.2),(at('a2',2),3.6),(at('a2','e'),7.0),(at('a3',1),8.8),(at('a3','e'),10.0),(at('b1'),10.5),(at('b2'),14.5),(at('b3'),19.2),(at('b4'),21.0),(at('b4',4),22.2),
 (at('c1'),24.4),(at('c1','e')+.17,28.2),(at('c2'),29.1),(at('c3'),32.4),(at('c3',3),34.2),(at('d1'),35.4),(at('d2'),36.6),(at('d2',2),39.6),(at('d4'),42.5),(at('d5'),46.9),(at('d5','e'),49.4),
 (at('e1'),49.8),(at('e1',5),51.1),(at('e1','e'),53.2),(at('e2'),53.6),(at('e2','e'),55.3),(at('e3','e'),61.9),(at('g1'),62.3),(at('g1',2),65.5),(at('g1','e')-.12,73.4),(at('g3',2),76.6),(at('g3','e'),81.2),(at('g5'),81.7),(at('g5',4),84.7),(at('g5','e'),90.0),
 (at('f3'),90.5),(at('f4'),94.3),(95.6+SHL,95.6),(97+SHL,97)]
_x,_y=map(np.array,zip(*KN))
for _j in range(1,len(_x)):_x[_j]=max(_x[_j],_x[_j-1]+.05)   # jei pakeistame sakinyje mažiau žodžių
assert (np.diff(_x)>0).all() and (np.diff(_y)>0).all(),KN
_f=_P(_x,_y);_i=_P(_y,_x)
_gx=np.linspace(0,97+SHL,20001);_gy=_f(_gx)
g=lambda b:float(np.interp(b,_gx,_gy)) if b<97+SHL else b-SHL
gi=lambda e:float(np.interp(e,_gy,_gx)) if e<97 else e+SHL
END=tl5.END+SHL;QUIET=tl5.QUIET+SHL;DROP=tl5.DROP+SHL;S0=86.92-QUIET*BT;S1=90.02-DROP*BT;fr=lambda b:round(b*BT*FPS);N=fr(END)
if __name__=='__main__':
    print('shift',SHL,'pad',round(x,3),'length',round(END*BT,2),'frames',fr(END),'S0',round(S0,2))
    for (a,b),(c,d) in zip(KN,KN[1:]): print(f'{b:.1f}-{d:.1f}: {(d-b)/(c-a):.2f}',end=' | ')
    for q in(3.6,8.8,22.2,28.2,51.1): print('\n',q,'->',round(gi(q)*BT,2),end='')
