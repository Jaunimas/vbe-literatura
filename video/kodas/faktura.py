# Nauji veidai ir užrašai. Pavyzdžiai: python kodas/faktura.py veidas f_liudnas akys=o burna=n antakiai=a
#                                      python kodas/faktura.py lenta s3 "KUR|PAVYZDYS?"   ( | = nauja eilutė)
# Failas atsiranda kodas/tex/. Naują veidą dar reikia įrašyti į veikėjo sąrašą kodas/miestas_ir_veikejai.py (nar=Char(...)).
import sys,os
from PIL import Image,ImageDraw,ImageFont
K=os.path.dirname(os.path.abspath(__file__));T=K+'/tex/';F=lambda s:ImageFont.truetype(K+'/sriftas/LiberationSans-Bold.ttf',int(s));I=(25,20,22,255)
def veidas(n,akys='o',burna='u',antakiai='',akiniai=''):
    """akys: o atviros, O išplėstos, ^ džiaugsmingos, - primerktos, z miega, s žiūri į šoną | burna: u šypsena, D juokas, n liūdna, o nustebusi, A šaukia, s šypsnys, - tiesi | antakiai: a pikti, s vienas pakeltas"""
    im=Image.new('RGBA',(512,512),(0,0,0,0));d=ImageDraw.Draw(im)
    for s,x in((-1,150),(1,362)):
        if akys=='o':d.ellipse((x-36,170,x+36,262),fill=I);d.ellipse((x-8,184,x+18,212),fill='white')
        if akys=='O':d.ellipse((x-52,150,x+52,270),fill='white',outline=I,width=8);d.ellipse((x-16,196,x+16,230),fill=I)
        if akys=='^':d.arc((x-44,184,x+44,280),190,350,fill=I,width=16)
        if akys=='-':d.rounded_rectangle((x-42,214,x+42,232),8,fill=I)
        if akys=='z':d.arc((x-44,160,x+44,250),15,165,fill=I,width=16)
        if akys=='s':d.ellipse((x-52,160,x+52,270),fill='white',outline=I,width=8);d.ellipse((x+2,194,x+44,250),fill=I);d.pieslice((x-54,156,x+54,274),180,360,fill=(226,172,130,255),outline=I,width=10)
        if akiniai:d.ellipse((x-76,140,x+76,292),outline=(35,30,40,255),width=13)
        if antakiai=='a':d.line((x-50*s,142,x+50*s,92),fill=I,width=20)
        elif antakiai=='s':d.line((x-48,(118 if s<0 else 78),x+48,(126 if s<0 else 62)),fill=I,width=18)
        else:d.arc((x-46,96,x+46,150),200,340,fill=I,width=13)
        d.ellipse((x-34+s*52,285,x+34+s*52,325),fill=(235,120,110,90))
    if akiniai:d.line((226,210,286,210),fill=(35,30,40,255),width=12)
    if burna=='D':d.chord((166,250,346,430),0,180,fill=(110,25,35,255),outline=I,width=10);d.rectangle((186,340,326,360),fill='white')
    if burna=='u':d.arc((186,270,326,390),20,160,fill=I,width=15)
    if burna=='n':d.arc((186,340,326,450),200,340,fill=I,width=15)
    if burna=='o':d.ellipse((222,330,290,420),fill=(110,25,35,255),outline=I,width=9)
    if burna=='A':d.rounded_rectangle((176,320,336,430),40,fill=(110,25,35,255),outline=I,width=10);d.rectangle((196,330,316,350),fill='white')
    if burna=='s':d.line([(190,372),(250,382),(310,366),(350,326)],fill=I,width=17,joint='curve');d.arc((335,296,385,346),20,120,fill=I,width=10)
    if burna=='-':d.line((196,372,316,372),fill=I,width=16)
    im.save(T+n+'.png')
def lenta(n,t,w=1000,h=680,fonas=(252,246,232),spalva=(214,22,28)):
    t=t.replace('|','\n');im=Image.new('RGB',(w,h),fonas);d=ImageDraw.Draw(im);d.rectangle((14,14,w-15,h-15),outline=spalva,width=26);s=400
    while s>20:
        a=d.multiline_textbbox((0,0),t,font=F(s),spacing=s*.06,align='center')
        if a[2]-a[0]<=w-110 and a[3]-a[1]<=h-110:break
        s-=2
    d.multiline_text((w/2,h/2),t,font=F(s),fill=spalva,anchor='mm',align='center',spacing=s*.06);im.save(T+n+'.png')
if __name__=='__main__':
    if sys.argv[1]=='veidas':veidas(sys.argv[2],**dict(a.split('=',1) for a in sys.argv[3:]))
    else:lenta(sys.argv[2],sys.argv[3])
