# Stilius

Kaladėlių miestas, perskeltas mūrinės sienos. Kairė pusė rašo puikiai ir yra spalvota, dešinė nemoka ir yra pilka. Pasakotojas gyvena ant sienos.

![Veidai](personazai/veidai.png)

## Veikėjai

| Veikėjas | Kode | Išvaizda | Būdas |
|---|---|---|---|
| Pasakotojas | `nar` | Oranžinis džemperis `f2762e`, žalsva kepurė `16a08c`, mėlynos kelnės `2a3f73`, balti batai | Ne genijus, bet ir ne tinginys. Pašmaikštauja, pabaigoje patenkintas savimi (`f_smug`) |
| Vaikinas | `boy` | Pilkas džemperis `6d7787`, susivėlę rudi plaukai | Dešinė pusė: antrą valandą rašo įžangą |
| Mergina | `girl` | Vyšninis megztinis `8f2442`, ilgi tamsūs plaukai, akiniai | Kairė pusė: 70/70 net miegodama |
| Poetas | `poet` | Akmeninė statula su ūsais | Fonui ir juokams |
| Raudonasis rašiklis | `PEN`, `penat()` faile `1-raudonas-rasiklis/scena.py` | Milžiniškas, `e01f2d`, su veidu | Priešininkas, vėliau pagalbininkas |
| Balandis | `BIRD`, `bird()` | Pilkai mėlynas | Smulkus juokas šone |

Veidai: `nar.show('f_smile')` arba `face(nar,'f_shock')`, jei keičiasi įrašo metu. Naują veidą nupiešia `kodas/faktura.py`; tada įrašyk jį į veikėjo sąrašą `kodas/miestas_ir_veikejai.py`.

## Judesys

- `nar.pose(pos=, h=, hip=, tor=, head=, hL=, hR=, fL=, fR=)`: vieta, posūkis, klubai, liemuo, galva, rankos ir kojos. Rankų taškai skaičiuojami nuo krūtinės: `(1.45,-.25,-1.5)` – nuleista dešinė, `(1.8,-.4,1.6)` – iškelta.
- `dance(nar, 1–5, taktas, vieta)`: penki paruošti šokio judesiai. Sprogstamesni – `groove()` faile `2-perskeltas-miestas/scenos_sokis_ir_siena.py`.
- Judesiai staigūs ir į taktą, bet tarp padėčių pereina sklandžiai (`sm`, `ease`). Nieko nestovi vietoje: net laukdamas veikėjas siūbuoja.

## Kamera

- Vertikalus kadras 9:16, 24 kadrai per sekundę.
- `look(iš, į, matymo_kampas, posvyris, drebėjimas)`. Plati įžanga iš viršaus, tada arti veikėjo.
- Geriau vienas ilgas kameros judesys nei daug kirpimų. Smūgio metu – trumpas drebėjimas ir balta blykstė.

## Titrai ir užrašai

- Po vieną ar du žodžius, tiksliai su balsu. „Liberation Sans Bold“, geltona `f0e26e`, storas juodas kontūras.
- Priešininko žodžiai raudoni `ff5446`, didžiosiomis, viršuje. Pabaigos užrašai: pavadinimas geltonas, kita balta.
- Užrašai scenoje: raudona `d6161c` – klaida, žalia `1caa54` – ištaisyta, „Claude“ ekranas – oranžinė `d97757`.

## Spalvos ir šviesa

Šilta saulė, melsvas dangus, minkšti šešėliai. Montažas pakelia sodrumą ir kontrastą, patamsina kraštus. Kairė miesto pusė spalvota, dešinė pilka; pusėms susitaikius nuspalvinama viskas (`unite()`).

## Tekstas ir tempas

- 20–60 s. Kabliukas per pirmas 2 s.
- Trumpi sakiniai, po mintį kiekviename, pokštas kas kelias sekundes. Be reklaminių šūkių.
- Taisyklinga bendrinė lietuvių kalba. Rašinys rašomas klasėje, ne namie.
- Sakyk „įrankis“, ne „papildinys“: balsas šį žodį ištaria blogai. „Claude“ balsui rašyk „Klod“ (laukas `sakyk`).
- Pažymių skalė 70 taškų. Vertinimo kriterijus imk iš NŠA dokumentų, neišgalvok.
- Skaičių (pavyzdžiui, kiek konspektų) venk: jie pasensta.
- Pabaigoje: „VBE literatūra“, kad nemokama, kad nuoroda aprašyme, ir „Balsas sukurtas kompiuteriu“.
