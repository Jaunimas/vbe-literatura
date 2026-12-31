# Vaizdo įrašų rinkinys

Viskas, ko reikia naujam reklaminiam įrašui tuo pačiu stiliumi: veikėjai, miestas, šokiai, balsas, titrai, muzika ir du baigti pavyzdžiai su visu kodu. Vaizdas kuriamas programa „Blender“, valdoma „Python“ kodu, todėl nieko piešti ranka nereikia.

![Veikėjai](personazai/personazai.jpg)

- **[STILIUS.md](STILIUS.md)** – veikėjai, spalvos, kamera, titrai, tempas. Perskaityk prieš kurdamas.

## Du paskutiniai įrašai

| Įrašas | Peržiūra | Ką ir kur redaguoti |
|---|---|---|
| **Raudonasis rašiklis** (26 s) | [PERZIURA-raudonas-rasiklis.mp4](1-raudonas-rasiklis/PERZIURA-raudonas-rasiklis.mp4) | [1-raudonas-rasiklis/KA-REDAGUOTI.md](1-raudonas-rasiklis/KA-REDAGUOTI.md) |
| **Perskeltas miestas** (56 s) | [PERZIURA-perskeltas-miestas-be-dainos.mp4](2-perskeltas-miestas/PERZIURA-perskeltas-miestas-be-dainos.mp4) | [2-perskeltas-miestas/KA-REDAGUOTI.md](2-perskeltas-miestas/KA-REDAGUOTI.md) |

Kai viskas pataisyta: [galutinis įrašas](#galutinis-įrašas).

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
| `kodas/miestas_ir_veikejai.py` | Pagrindas: miestas, siena, veikėjai, minia, šviesa, šokiai |
| `kodas/daiktai_ir_scenos.py` | Daiktai (lentos, ZIP dėžė, balandis, plytų užrašai) ir pagalbinės funkcijos |
| `kodas/tex/` | Veidai, lentos, ekranai (PNG) |
| `kodas/faktura.py` | Naujas veidas ar lenta su tavo tekstu |
| `kodas/balsas.py`, `muzika.py`, `montazas.py` | Balsas, sava muzika, galutinis surinkimas |
| `kodas/galutinis.py` | Abu paskutiniai įrašai galutine kokybe, viena komanda |
| `sablonas/` | Trumpas veikiantis pavyzdys. Pradėk nuo jo |
| `personazai/` | Veikėjų lapas ir `personazai.blend`, kurį atidaro „Blender“ |
| `1-raudonas-rasiklis/` | 26 s įrašas. Muzika sava |
| `2-perskeltas-miestas/` | 56 s įrašas. Naudojama ir kaip scenų biblioteka |

## Galutinis įrašas

Abiejų įrašų yra tik mažos kokybės peržiūros. Pirma pataisyk, ką nori (žr. `KA-REDAGUOTI.md` įrašo aplanke), tada aplanke `video/` paleisk:

```bash
python kodas/galutinis.py 1-raudonas-rasiklis
python kodas/galutinis.py 2-perskeltas-miestas
```

- **Pirma greita peržiūra.** Nustatyk `RX=324`, `SPP=3` ir paleisk tą pačią komandą. Kai tinka, grąžink `RX=1080`, `SPP=8` ir paleisk dar kartą: mažus kadrus ji perpaišys pati.
- **Daina.** Prieš kurdamas „Miestą“, įdėk dainą kaip `2-perskeltas-miestas/song.mp3` (jos paprašyk Tomo). Be jos liks tik balsas ir garso efektai. Dainą galima įdėti ir vėliau: paleisk komandą dar kartą, kadrų iš naujo kurti nereikės.
- **Laikas.** 1080 pločio kadras 4 branduolių procesoriui užtrunka apie 15 s, tad „Rašiklis“ (614 kadrų) – maždaug 2,5 val., „Miestas“ (1350 kadrų) – 5,5 val. Komanda rodo, kiek liko. Ją galima nutraukti ir paleisti vėl: gatavi kadrai lieka.
- **Greičiau.** Mažesnis plotis: `RX=720`, `SPP=5`. Jei yra vaizdo plokštė, `GPU=1` (su tikra plokšte neišbandyta; jei netiks, bus naudojamas procesorius).
- **Jei sceną pakeitei jau sukūręs kadrus**, komanda sustos ir paprašys pridėti `--is-naujo` arba `--palikti`.
- **Prieš viešindamas** peržiūrėk visą įrašą su garsu.

## Teisės

- **Dainos „Miesto“ įraše čia nėra.** Jos teisės nežinomos. Be jos `montazas.py` palieka tik balsą ir garso efektus. Jei naudosi kitą dainą, laikai nesutaps: jie suderinti su ankstesne, tad faile `2-perskeltas-miestas/laikai.py` reikės pataisyti `S0` ir `S1`.
- **Balsas sukurtas kompiuteriu** (Supertonic 3, 7 balsas, licencija OpenRAIL-M). Apie tai privaloma pranešti žiūrovui: šablone tam yra užrašas pabaigoje.
- Kalbos atpažinimo modelis – NVIDIA Parakeet (CC BY 4.0), naudojamas tik balsui patikrinti.
- Šriftas „Liberation Sans“ – SIL OFL, žr. `kodas/sriftas/LICENCIJA.txt`.
- Veikėjai originalūs. Nedėk žaidimų ar kitų prekės ženklų logotipų.
- Visa kita – pagal [LEGAL.md](../LEGAL.md).
