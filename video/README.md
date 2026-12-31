# Vaizdo įrašų rinkinys

Viskas, ko reikia naujam reklaminiam įrašui tuo pačiu stiliumi: veikėjai, miestas, šokiai, balsas, titrai, muzika ir du baigti pavyzdžiai su visu kodu. Vaizdas kuriamas programa „Blender“, valdoma „Python“ kodu, todėl nieko piešti ranka nereikia.

![Veikėjai](personazai/personazai.jpg)

- **[STILIUS.md](STILIUS.md)** – veikėjai, spalvos, kamera, titrai, tempas. Perskaityk prieš kurdamas.
- **[rasiklis/pavyzdys.mp4](rasiklis/pavyzdys.mp4)** – baigtas pavyzdys (26 s), kad matytum, kaip turi atrodyti.

## Paprasčiausias būdas: paprašyk Claude

Atidaryk repozitoriją su Claude Code ir parašyk:

> Perskaityk `video/README.md`, `video/STILIUS.md` ir `video/sablonas/scena.py`. Pagal `sablonas` aplanką sukurk naują 20 s vaizdo įrašą apie [tema]. Pirma parodyk scenarijų, tada kelis bandomuosius kadrus, tada mažos kokybės peržiūrą. Galutinės kokybės nekurk, kol nepasakysiu.

## Paruošimas (vieną kartą)

1. [Python 3.13](https://www.python.org/downloads/) – būtent 3.13, kitoms versijoms šis „Blender“ paketas netinka.
2. [FFmpeg](https://ffmpeg.org/download.html). „Windows“: `winget install ffmpeg`.
3. Šiame aplanke (`video/`):

```bash
python -m pip install -r reikalavimai.txt
```

Atskirai „Blender“ diegti nereikia.

## Naujas įrašas

Nukopijuok aplanką `sablonas`, pavyzdžiui, į `mano-irasas`, ir keisk du failus:

- `tekstas.json` – ką sako pasakotojas ir kada (sekundėmis), užrašai, muzika, trukmė;
- `scena.py` – kas vyksta ekrane.

```bash
python kodas/balsas.py mano-irasas              # įgarsina tekstą
python kodas/kadrai.py mano-irasas t 0.5 3 6    # bandomieji kadrai (sekundės) aplanke test/
python kodas/kadrai.py mano-irasas 0 168        # visi kadrai: sekundės x 24
python kodas/montazas.py mano-irasas            # spalvos, titrai, garsas -> video.mp4
```

Pirmą kartą `balsas.py` atsisiunčia apie 620 MB modelių. Esamų kadrų `kadrai.py` neperpaišo, tad pakeitęs sceną ištrink aplanką `fr/`.

**Kokybė.** Nustatoma aplinkos kintamaisiais: `RX` – plotis, `SPP` – kokybė, `TH` – procesoriaus gijos.

| | RX | SPP |
|---|---|---|
| Peržiūra | 324 | 3 |
| Galutinis | 1080 | 8 |

„Windows“ (PowerShell): `$env:RX=324; $env:SPP=3`. „Mac“ ir „Linux“: `export RX=324 SPP=3`. Galutiniam įrašui montažą paleisk su pločiu: `python kodas/montazas.py mano-irasas 1080`.

7 s šablono peržiūra 4 branduolių kompiuteryje užtruko apie 75 s. Kuo didesnis plotis ir kokybė, tuo ilgiau. Greičiau bus, jei kadrus padalysi keliems langams: `0 84` ir `84 168`.

## Kas kur

| Kelias | Kas ten |
|---|---|
| `kodas/town.py` | Pagrindas: miestas, siena, veikėjai, minia, šviesa, šokiai |
| `kodas/shots3.py` | Daiktai (lentos, ZIP dėžė, balandis, plytų užrašai) ir pagalbinės funkcijos |
| `kodas/tex/` | Veidai, lentos, ekranai (PNG) |
| `kodas/faktura.py` | Naujas veidas ar lenta su tavo tekstu |
| `kodas/balsas.py`, `muzika.py`, `montazas.py` | Balsas, sava muzika, galutinis surinkimas |
| `sablonas/` | Trumpas veikiantis pavyzdys. Pradėk nuo jo |
| `personazai/` | Veikėjų lapas ir `personazai.blend`, kurį atidaro „Blender“ |
| `rasiklis/` | 26 s įrašas apie raudonąjį rašiklį. Muzika sava |
| `miestas/` | 56 s įrašas apie perskeltą miestą. Naudojama ir kaip scenų biblioteka |

## Pavyzdžių paleidimas iš naujo

```bash
cd rasiklis
python kadrai.py 0 614
python montazas.py audio
python montazas.py out.mp4 540
```

`miestas` paleidžiamas taip pat, tik kadrų yra 1350 (`python kadrai.py 0 1350`). Bandomieji kadrai: `python kadrai.py t 9 17.5` (aplanke `miestas` – scenos taktai, ne sekundės). Pakeitęs užrašus faile `tekstai_ant_lentu.py`, paleisk jį prieš kurdamas kadrus.

## Teisės

- **Dainos „Miesto“ įraše čia nėra.** Jos teisės nežinomos. Be jos `montazas.py` palieka tik balsą ir garso efektus. Savo dainą įdėk kaip `miestas/song.mp3`; laikai suderinti su ankstesne daina, tad faile `miestas/tl_lt.py` reikės pataisyti `S0` ir `S1`.
- **Balsas sukurtas kompiuteriu** (Supertonic 3, 7 balsas, licencija OpenRAIL-M). Apie tai privaloma pranešti žiūrovui: šablone tam yra užrašas pabaigoje.
- Kalbos atpažinimo modelis – NVIDIA Parakeet (CC BY 4.0), naudojamas tik balsui patikrinti.
- Šriftas „Liberation Sans“ – SIL OFL, žr. `kodas/sriftas/LICENCIJA.txt`.
- Veikėjai originalūs. Nedėk žaidimų ar kitų prekės ženklų logotipų.
- Visa kita – pagal [LEGAL.md](../LEGAL.md).
