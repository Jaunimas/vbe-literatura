# rašiklio lentelės: NĖRA TEZĖS, NEPAGRĮSTA, TRŪKSTA KABLELIO
import os;K=os.path.dirname(os.path.abspath(__file__))+'/../kodas/'
from PIL import Image,ImageDraw,ImageFont
B=K+'sriftas/LiberationSans-Bold.ttf'
for n,t,s in(('s0','NĖRA\nTEZĖS',250),('s1','NEPA-\nGRĮSTA',230),('s2','TRŪKSTA\nKABLELIO',190)):
    im=Image.new('RGB',(1000,680),(252,246,232));d=ImageDraw.Draw(im);d.rectangle((14,14,985,665),outline=(214,22,28),width=26)
    d.multiline_text((500,340),t,font=ImageFont.truetype(B,s),fill=(214,22,28),anchor='mm',align='center',spacing=s*.06);im.save(K+f'tex/{n}.png')
