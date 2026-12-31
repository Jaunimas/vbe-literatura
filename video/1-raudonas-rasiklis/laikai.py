# Laikai sekundėmis. Kada sakoma eilutė, keisk faile balso_tekstas.json; čia – trukmė ir rašiklio šuoliai.
import json,os
_J=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/balso_tekstas.json',encoding='utf8'))
FPS=24;END=25.6;N=round(END*FPS)
VS={e['id']:e['t'] for e in _J['eilutes']};PAB=_J['pabaigos_uzrasai'];PAB_NUO=_J['pabaigos_uzrasai_nuo']
LAND=[2.95,4.15,5.25]   # kada rašiklis nusileidžia ir iššoka lentos
