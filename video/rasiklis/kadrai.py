# python kadrai.py <pirmas> <paskutinis> | python kadrai.py t <sekundės...>   aplinka: RX (plotis) SPP (kokybė) TH (gijos)
import sys,os;D=os.path.dirname(os.path.abspath(__file__));os.environ.setdefault('TOWN_DIR',D);K=os.path.join(D,'..','kodas');sys.path[:0]=[D,K];import town
exec(compile(open(K+'/shots3.py',encoding='utf8').read(),'shots3.py','exec'),town.__dict__)
exec(compile(open(D+'/scene_p.py',encoding='utf8').read(),'scene_p.py','exec'),town.__dict__)
A=sys.argv[1:]
if A[0]=='t':town.go([round(float(x)*24) for x in A[1:]],True)
else:town.go(list(range(int(A[0]),int(A[1]))),False)
