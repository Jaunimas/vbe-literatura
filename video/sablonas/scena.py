# Šablonas: pasakotojas ant sienos pasisveikina, iššoka lenta, jis pašoka. Laikas t – sekundėmis.
# Viskas iš kodas/miestas_ir_veikejai.py ir kodas/daiktai_ir_scenos.py čia jau pasiekiama (nar, boy, girl, poet, crowd, look, dance, sm, img, box...).
VIETA=(0,-12.4,WH)                                   # ant sienos viršaus; WH – sienos aukštis
lenta=img('p70',3.6,5.04,.12,.25)                    # kodas/tex/p70.png kaip 3,6 x 5,04 dydžio lenta
def setup():                                         # kas matoma
    zipreset();crowdset(False,False);wallrest();nar.show('f_smile');on(lenta)
def kadras(t):                                       # viena funkcija visam įrašui: kamera, veikėjai, daiktai
    b=t/.4                                           # taktai: 150 per minutę
    u=sm(t,0,1.6)                                    # sm(t,nuo,iki): sklandžiai nuo 0 iki 1
    p=sm(t,2.7,3.5);look((1.6-1.2*u+.6*p,-34+7*u-2.5*p,15-2.6*u),(1.5*p,-12,10.6),.80-.04*sin(t),0)   # kamera iš, į, matymo kampas, posvyris
    crowdpose(b,None)                                # kairė pusė šoka, dešinė liūdi
    face(nar,'f_smile' if t<2.9 else 'f_happy' if t<5.2 else 'f_smug')
    if t<2.8:                                        # moja
        m=sm(t,.3,.6)*(1-sm(t,2.3,2.7));stand(nar,VIETA,0,b,head=(.08*sin(pi*b/2),0,0),hR=(1.45+.35*m*sin(pi*b),-.4,-1.4+3.0*m))
    else: dance(nar,1 if t<5.2 else 5,b,VIETA)       # penki šokio judesiai: 1–5
    k=sm(t,2.95,3.2);scl(lenta,tl_(3.7,-12.6,WH+2.6*k)@rz(-.12)@ry(.04*sin(pi*b)),max(.85*k,.01));key(lenta,k>0)
