# Visi paveikslėliai su tekstu (lentos, ekranas, plytų užrašai). Pakeitus tekstą, paleisti iš naujo.
import os,random
from PIL import Image, ImageDraw, ImageFont
D=os.path.dirname(os.path.abspath(__file__));T=D+'/../kodas/tex/'
B=D+'/../kodas/sriftas/LiberationSans-Bold.ttf'
F=lambda s:ImageFont.truetype(B,int(s))
O=(217,119,87);RED=(214,30,34);GR=(25,150,75);INK=(45,42,50)
def fit(d,t,w,h,s):   # largest size up to s that fits
    while s>20:
        x0,y0,x1,y1=d.multiline_textbbox((0,0),t,font=F(s),spacing=s*.06,align='center')
        if x1-x0<=w and y1-y0<=h:break
        s-=2
    return s
def put(d,xy,t,w,h,s,fill,a='mm',**k): s=fit(d,t,w,h,s);d.multiline_text(xy,t,font=F(s),fill=fill,anchor=a,align='center',spacing=s*.06,**k)
def plate(n,w,h,t,s,bg,fg,line=12):
    im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);d.rectangle((8,8,w-9,h-9),outline=fg,width=line);put(d,(w/2,h/2),t,w-56,h-44,s,fg);im.save(T+n+'.png')
plate('books',768,192,'KNYGOS',130,(28,80,60),(255,245,215),8);plate('closed',768,192,'UŽDARYTA',130,(70,72,76),(190,190,190),8);plate('cafe',768,192,'KAVINĖ',130,(150,45,50),(255,245,215),8)
plate('no',512,300,'NE',230,RED,(255,255,255))
W1=['NĖRA TEZĖS','NETIKSLI\nCITATA','KABLELIS','NEPAGRĮSTA','NE Į TEMĄ','KAS TAI\nSAKO?'];W2=['NĖRA\nTEZĖS','NETIKSLI\nCITATA','KABLELIS','NE-\nPAGRĮSTA','NE Į\nTEMĄ','KAS TAI\nSAKO?']
for i in range(6):
    for q,bg,fg in(('r',(252,246,232),(214,22,28)),('g',(28,170,84),(255,255,255))): plate(f'w{q}{i}',780,320,W1[i],150,bg,fg);plate(f'v{q}{i}',540,330,W2[i],150,bg,fg)
im=Image.new('RGB',(700,900),(250,246,236));d=ImageDraw.Draw(im);d.rectangle((8,8,691,891),outline=(190,40,40),width=14);put(d,(350,150),'ĮŽANGA',600,160,150,INK);d.rounded_rectangle((50,270,650,620),40,fill=(24,22,30));put(d,(350,445),'1:47',540,300,250,(255,80,70));put(d,(350,745),'jau antrą\nvalandą',600,210,120,(190,40,40));im.save(T+'cal.png')
def stamp(n,t,c):
    im=Image.new('RGB',(800,1120),(252,250,244));d=ImageDraw.Draw(im);put(d,(400,95),'RAŠINYS',700,120,110,(30,30,40))
    for i in range(14): d.rectangle((80,200+i*60,720-(i*107%180),222+i*60),fill=(150,154,168))
    s=Image.new('RGBA',(760,380),(0,0,0,0));e=ImageDraw.Draw(s);e.rounded_rectangle((14,14,746,366),50,fill=(252,250,244,235),outline=c,width=26);e.text((380,190),t,font=F(230),fill=c,anchor='mm')
    s=s.rotate(14,expand=True,resample=Image.BICUBIC);im.paste(s,((800-s.width)//2,620-s.height//2),s);im.save(T+n+'.png')
stamp('p70','70/70',(20,135,70));stamp('p0','0/70',(205,35,35))
im=Image.new('RGB',(400,560),(252,250,244));d=ImageDraw.Draw(im);d.text((200,50),'RAŠINYS',font=F(44),fill=(30,30,40),anchor='mm');[d.rectangle((40,100+i*30,360-(i*53%90),110+i*30),fill=(70,75,95)) for i in range(14)];im.save(T+'pfull.png')
for n,bad in(('one0',0),('one1',1)):   # the one word: "Litiratūra", a spelling mistake (rš)
    im=Image.new('RGB',(900,1100),(252,250,244));d=ImageDraw.Draw(im);d.text((70,90),'Įžanga',font=F(80),fill=(120,124,140),anchor='lm')
    for i in range(8): d.line((60,300+i*100,840,300+i*100),fill=(196,206,226),width=5)
    d.text((70,300),'Litiratūra',font=F(160),fill=(35,45,110),anchor='ls')
    if bad: d.ellipse((25,120,875,365),outline=RED,width=16);d.text((450,480),'rš',font=F(190),fill=RED,anchor='mm')
    im.save(T+n+'.png')
# --- the essay (own text). marks follow the 2026 exam guidelines: gr, rš, v, S
im=Image.new('RGB',(900,1500),(250,247,240));d=ImageDraw.Draw(im);d.text((50,75),'Claude + VBE įrankis',font=F(48),fill=(60,55,50),anchor='lm');d.rounded_rectangle((470,130,850,220),24,fill=(255,224,130));d.text((660,175),'rašinys.docx',font=F(50),fill=(70,45,20),anchor='mm')
d.rounded_rectangle((40,260,860,1440),30,fill='white',outline=(220,212,198),width=4);d.text((80,340),'Ar lengva būti savimi?',font=F(62),fill=INK,anchor='lm')
E_=['Kiekvienas žmogus nori būti','laimingu. Tačiau ne kiekvienas','išdrįsta būti savimi.','Vinco Mykolaičio-Putino','romano „Altorių šešėly“','veikėjas Liudas Vasaris','supranta kad kunigystė jam','iššaukia kančią. Jis yra poetas','ir nori kurti laisvai.']
for i,l in enumerate(E_): d.text((80,450+i*102),l,font=F(50),fill=(40,50,120),anchor='lm')
im.save(T+'u0.png')
def page(t):
    im=Image.new('RGB',(900,1500),(250,247,240));d=ImageDraw.Draw(im);d.text((50,70),'Claude + VBE įrankis',font=F(42),fill=(130,120,110),anchor='lm');put(d,(50,175),t,800,120,84,INK,'lm');return im,d
ROWS=[('Klausimo supratimas',2,4),('Argumentavimas',4,7),('Arg. pateiktu tekstu',1,3),('Struktūra',1,2),('Gramatika, žodynas',4,7),('Rašyba',4,7),('Skyryba',2,7),('Stilius, logika',4,7)]
assert sum(r[1] for r in ROWS[:4])*2.625+sum(r[1] for r in ROWS[4:])==35
for k in range(10):
    im,d=page('Egzamino kriterijai')
    for j,(n,v,m) in enumerate(ROWS):
        y=275+j*112;on=k>j;d.text((50,y+30),n,font=F(44),fill=INK if on else (190,184,176),anchor='lm');d.rounded_rectangle((520,y+8,740,y+52),20,fill=(228,222,210))
        if on: d.rounded_rectangle((520,y+8,520+int(220*v/m),y+52),20,fill=O);d.text((760,y+30),f'{v}/{m}',font=F(56),fill=INK,anchor='lm')
    if k==9: d.rounded_rectangle((50,1200,850,1440),40,fill=RED);d.text((450,1320),'35/70',font=F(200),fill='white',anchor='mm')
    im.save(T+f'sc{k}.png')
def width(d,t,s): return d.textlength(t,font=F(s))
for k in range(4):
    im,d=page('Tavo rašinys');S=72
    def ln(y,t): d.text((50,y),t,font=F(S),fill=(40,50,120),anchor='lm')
    def tag(y,c,t): d.rounded_rectangle((50,y,850,y+92),22,fill=RED);d.rounded_rectangle((60,y+10,170,y+82),16,fill='white');d.text((115,y+44),c,font=F(56),fill=RED,anchor='mm');put(d,(195,y+46),t,640,80,58,'white','lm')
    def under(y,a,b): x=50+width(d,a,S);d.line((x,y+44,x+width(d,b,S),y+44),fill=RED,width=11)
    ln(325,'Kiekvienas žmogus');ln(420,'nori būti laimingu.');ln(690,'Vasaris');ln(785,'supranta kad kunigystė');ln(1010,'jam iššaukia kančią.')
    if k>0: under(420,'nori būti ','laimingu');tag(495,'gr','būti laimingas')
    if k>1:
        x=50+width(d,'supranta',S)+8;d.line([(x-14,843),(x+4,815),(x+22,843)],fill=RED,width=10);d.text((x-6,785),',',font=F(110),fill=RED,anchor='lm');tag(860,'v','supranta, kad')
    if k>2: under(1010,'jam ','iššaukia');tag(1085,'gr','sukelia kančią');d.rounded_rectangle((50,1260,850,1420),40,outline=RED,width=12,fill='white');d.text((450,1340),'Kur tezė?',font=F(110),fill=RED,anchor='mm')
    im.save(T+f'er{k}.png')
for k in range(4):
    im,d=page('Taisyk pirmiausia')
    for j,(a,b,c) in enumerate((('1','Suformuluok tezę','įžangoje jos nėra'),('2','Pagrįsk teiginį','pateik kūrinio epizodą'),('3','Skirk kableliais','šalutinius sakinius'))):
        y=290+j*390
        if k>j:
            d.rounded_rectangle((50,y,850,y+340),44,fill=O if j==0 else (236,228,214));f='white' if j==0 else INK
            d.text((130,y+170),a,font=F(210),fill=f,anchor='mm');put(d,(230,y+125),b,595,100,80,f,'lm');put(d,(230,y+230),c,595,80,56,f,'lm')
    im.save(T+f'fx{k}.png')
# quotation check: the lines come from the text file in the repository, never typed in here
P=open(D+'/../../tekstai/poezija/maironis-eilerasciai.md',encoding='utf8').read().split('### Trakų pilis')[1].split('\n\n')[2].split('\n');P=[l.strip() for l in P];print(P[:4])
def halves(l): w=l.split();n=(len(w)+1)//2;return [w[:n],w[n:]]
Q=[halves(P[2]),halves(P[0])];BADW={(0,0):'Samanom',(1,1):'seniai'}   # the pupil's misquote: first and last word swapped
for k in range(3):
    im,d=page('Tavo citatos');d.text((50,262),'Maironis, „Trakų pilis“',font=F(50),fill=(120,110,100),anchor='lm')
    for j in range(2):
        y=320+j*570;ok=j==0;c=(GR if ok else RED) if k>j else (200,194,184);d.rounded_rectangle((50,y,850,y+500),44,fill='white',outline=c,width=14)
        ls=[[(BADW.get((a,b),w) if not ok else w) for b,w in enumerate(r)] for a,r in enumerate(Q[j])]
        ls[0][0]='„'+ls[0][0];ls[1][-1]=ls[1][-1].rstrip(',')+'“'
        s=min(fit(d,' '.join(r),700,100,76) for r in ls)
        for a,r in enumerate(ls):
            x=95
            for b,w in enumerate(r):
                bad=not ok and k>j and (a,b) in BADW;wd=width(d,w,s)
                if bad:d.rounded_rectangle((x-6,y+75+a*120,x+wd+6,y+75+a*120+100),14,fill=RED)
                d.text((x,y+125+a*120),w,font=F(s),fill='white' if bad else (40,50,120),anchor='lm');x+=wd+width(d,' ',s)
        if k>j: d.rounded_rectangle((90,y+340,810,y+460),30,fill=c);put(d,(450,y+400),'žodis žodin' if ok else 'pakeisti 2 žodžiai',680,100,76,'white')
    im.save(T+f'qt{k}.png')
TIPS=[('KUR\nTEZĖ?',35),('PAGRĮSK\nTEIGINĮ',41),('PRIDĖK\nCITATĄ',46),('PAAIŠKINK\nCITATĄ',52),('NE Į TEMĄ.\nIŠBRAUK',57),('PATAISYK\nIŠVADĄ',61),('RAŠYK\nTOLIAU!',66),('TRŪKSTA\nKABLELIO',69),('',70)]
for i,(t,s) in enumerate(TIPS):
    ok=s==70;im=Image.new('RGB',(1000,680),(20,150,75) if ok else (24,22,30));d=ImageDraw.Draw(im);d.rounded_rectangle((14,14,985,665),40,outline=(255,255,255) if ok else (255,200,60),width=16)
    if ok: d.text((500,335),'70/70',font=F(330),fill='white',anchor='mm')
    else:
        put(d,(500,250),t,880,380,170,'white');c=(255,90,70) if s<45 else (255,190,60) if s<66 else (120,225,120)
        d.rounded_rectangle((60,480,940,620),30,fill=(60,56,70));d.rounded_rectangle((60,480,60+int(880*s/70),620),30,fill=c);d.text((500,550),f'{s}/70',font=F(120),fill=(12,10,16),anchor='mm',stroke_width=9,stroke_fill='white')
    im.save(T+f'tip{i}.png')
def sheet():
    im=Image.new('RGB',(600,800),(253,251,245));d=ImageDraw.Draw(im);d.rectangle((0,0,599,799),outline=(120,80,45),width=26);d.rounded_rectangle((210,0,390,60),14,fill=(150,152,160));d.text((300,105),'RAŠINYS',font=F(70),fill=(35,40,90),anchor='mm');return im,d
for k in range(9):
    im,d=sheet();random.seed(2)
    for j in range(3+k):
        if j>10:break
        y=180+j*54;x=60;pts=[(x,y)]
        while x<500-(j*83%110): x+=9;pts.append((x,y+random.randint(-13,13)))
        fixed=j<k+1;c=(25,150,75) if fixed and j%2==0 else (214,30,34) if j%2==0 and not k==8 else (35,45,120);d.line(pts,fill=c,width=9)
        if j%2==0:
            if fixed: d.line([(515,y),(532,y+18),(562,y-22)],fill=(25,150,75),width=13)
            else: d.line([(518,y-18),(558,y+18)],fill=(214,30,34),width=13);d.line([(558,y-18),(518,y+18)],fill=(214,30,34),width=13)
    im.save(T+f'note{k}.png')
im,d=sheet();random.seed(4)
for j in range(8):
    y=180+j*54;x=60;pts=[(x,y)]
    while x<430-(j*83%110): x+=9;pts.append((x,y+random.randint(-12,12)))
    d.line(pts,fill=(35,45,120) if j in(3,6) else RED,width=9);d.text((508,y),['S','arg','gr','','v','rš','','st'][j],font=F(50),fill=RED,anchor='mm')
d.ellipse((60,600,540,765),outline=RED,width=12);d.text((300,682),'35/70',font=F(120),fill=RED,anchor='mm');im.save(T+'nred.png')
