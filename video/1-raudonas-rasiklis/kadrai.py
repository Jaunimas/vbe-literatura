# python kadrai.py <pirmas> <paskutinis> | python kadrai.py t <sekundės...>   aplinka: RX (plotis) SPP (kokybė) TH (gijos)
import sys,os;D=os.path.dirname(os.path.abspath(__file__));os.environ.setdefault('TOWN_DIR',D);K=os.path.join(D,'..','kodas');sys.path[:0]=[D,K];import miestas_ir_veikejai as town
exec(compile(open(K+'/daiktai_ir_scenos.py',encoding='utf8').read(),'daiktai_ir_scenos.py','exec'),town.__dict__)
exec(compile(open(D+'/scena.py',encoding='utf8').read(),'scena.py','exec'),town.__dict__)
A=sys.argv[1:]
if A[0]=='t':town.go([round(float(x)*24) for x in A[1:]],True)
else:town.go(list(range(int(A[0]),int(A[1]))),False)
