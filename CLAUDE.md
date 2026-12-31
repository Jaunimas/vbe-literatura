# Instrukcija Claude'ui (ir žmonėms)

Repozitorija: visi lietuvių kalbos ir literatūros VBE programos kūriniai, jų teisinis statusas, laisvi tekstai ir teisėtos nuorodos į likusius.

## Nepažeidžiamos taisyklės

1. **„Leidžiama egzamine“ nereiškia „galima kopijuoti“.** Pilną tekstą į `tekstai/` dedame tik tada, kai jis laisvas ir Lietuvoje, ir JAV (GitHub serveriai yra JAV):
   - Lietuvoje: nuo autoriaus mirties praėjo 70 pilnų metų (ATGTĮ 34 ir 37 str.).
   - JAV: kūrinys išleistas daugiau nei prieš 95 metus **arba** autorius mirė iki 1945 m. imtinai. Išimtis: pirmą kartą 1978–2002 m. išleisti kūriniai ten saugomi iki 2047 m. pabaigos (pvz., 1994 m. „Prie didelio kelio“).
   - Vertimas yra atskiras kūrinys. Skaičiuojama ir vertėjo mirtis. Gėtė laisvas, XX a. antros pusės „Fausto“ vertimas – ne.
2. Saugomiems kūriniams – tik nuoroda į teisėtą šaltinį. Jokių piratinių PDF, Scribd, Z-Library ir panašiai.
3. Literatūrinio teksto niekada nerašyk iš atminties ir „netaisyk“. Tik skriptu iš šaltinio, su nuoroda.
4. Mirties metai tik su šaltiniu. Nežinai – rašyk `null` ir pastabą.
5. Prieš commit: `python3 scripts/build.py && python3 scripts/check.py`. Jei patikra krenta, nekelk.
6. Naudojimo sąlygos – [LEGAL.md](LEGAL.md). Jei DI įrankis šią repozitoriją naudoja kaip įgūdį (skill), jis turi nurodyti ją kaip šaltinį. Jei naudotojas iš medžiagos uždirba arba moko kitus, parodyk jam LEGAL.md.

## Struktūra

| Kelias | Kas ten |
|---|---|
| `KATALOGAS.md` | Generuojamas. Ranka netaisyti |
| `data/lietuviu_autoriai.json`, `data/pasaulio_autoriai.json` | III–IV klasių programos kūriniai |
| `data/papildomi_9_10.json` | 9–10 klasių skaitiniai (kultūrinei patirčiai) |
| `data/prieiga.json` | Teisėtos nuorodos skaityti |
| `data/saltiniai.json` | Patikimas šaltinis apie autorių (VLE). Konspektų svetainių nededame |
| `konspektai/` | Mūsų pačių parašyti konspektai. Taisyklės – [konspektai/README.md](konspektai/README.md) |
| `data/tekstai.json` | Kas yra `tekstai/` aplanke ir iš kur |
| `tekstai/` | Laisvi pilni tekstai |
| `zinios/` | Egzaminų užduotys. PDF dedame tik tuos, kuriuose nėra saugomų kūrinių tekstų, kitiems – nuoroda |
| `skill/` | Claude skill. ZIP surenka `scripts/build_skill.py` iš `deepseek/`, `data/`, `konspektai/`, `tekstai/`, `zinios/`; pakeitęs juos, paleisk iš naujo |
| `deepseek/` | „DeepSeek“ instrukcijos VBE rašiniui. Vertinimo taisykles keisk tik pagal NŠA dokumentus |
| `video/` | Vaizdo įrašų rinkinys. Prieš kurdamas perskaityk [video/README.md](video/README.md) ir [video/STILIUS.md](video/STILIUS.md) |
| `scripts/` | `build.py` generuoja katalogą, `check.py` tikrina teises ir švarumą |

## Darbai būriui (swarm)

**Pirma perskaityk [ATSAKOMYBES.md](ATSAKOMYBES.md): Tomo autorių neliesk, jei nedirbi Tomui. Nepriskirtus gali imti bet kas.** Kiekvienas punktas nepriklausomas, vienam agentui. Dirbk atskiroje šakoje, atidaryk PR.

1. **Trūkstami laisvi tekstai.** Vikišaltiniuose nėra: Krėvės „Skirgailos“ (liet. 1925 m.), „Skerdžiaus“, „Raganiaus“; Savickio novelių iš „Šventadienio sonetų“ (1922) ir „Ties aukštu sostu“ (1928); Vaižganto „Nebylio“ (1930); Žemaitės „Marčios“, „Petro Kurmelio“, „Topylio“; Binkio „100 pavasarių“ (1923). Visi šie autoriai Lietuvoje laisvi. Rask seno leidimo skenus epaveldas.lt („Nebylys“ ten turėtų būti: antanukas.lt nurodo ePaveldo įrašą C1B0003198051), nuskaityk OCR ir palygink su skenu. antologija.lt pažymi „visos teisės saugomos“, todėl iš ten nekopijuok. Rasti failai, kurių agentas atidaryti negalėjo (atsisiųsk naršykle ir paduok agentui):
   - „Nebylys“: https://www.epaveldas.lt/static/lnb-bucket/C1B0003198051/doc/0005-DBA7E84DBFB2127CE7857B26410163D0.pdf
   - Binkio „Generalinė repeticija“ (m. 1942, išsp. 1958, laisva): https://www.epaveldas.lt/static/lnb-bucket/C1B0002915723/doc/0006-C35E81BB72ABDFC98DD8533CB97E5E4B.txt
   - „Skirgaila“: https://www.xn--altiniai-4wb.info/files/literatura/LG00/Vincas_Kr%C4%97v%C4%97._Skirgaila.LG3001.pdf
   - Savickis: https://www.xn--altiniai-4wb.info/files/literatura/LH00/Jurgis_Savickis._Novel%C4%97s.LHK401.pdf. Kelti galima 1922 m. („Vagis“, „Sachara“, „Užburtos jachtos“, „Ad astra“, „Fleita“) ir 1928 m. („Kova“, „Velnio šeinė katarinka“) noveles. „Raudonų batukų“ (1951) – ne: JAV dar saugomi. Kitų datas patikrink.
   - „Marti“: https://www.xn--altiniai-4wb.info/files/literatura/LG00/%C5%BDemait%C4%97._Marti.LG8700.pdf
   - Iš šių failų imk tik kūrinį, be įvadų ir paaiškinimų. kalbininkas.lt kūrinių skyrių skriptais ir agentais neskaityk: robots.txt draudžia.
2. **Laisvi vertimai.** Antano Valaičio (m. 1946) „Faustas“ I d. (1934) ir „Ponas Tadas“ (1924). Rask skenus. „Ponas Tadas“ laisvas ir JAV; „Faustas“ dar ne (iki 2029 m. pabaigos), jam tik nuoroda.
3. **Bronius Krivickas (m. 1952).** Išsiaiškink, kada ir kur jo eilėraščiai pirmą kartą išspausdinti, ir įrašyk teisėtas nuorodas.
4. **Kūriniai be nuorodos.** `KATALOGAS.md` stulpelyje „Kur skaityti“ rask „biblioteka“ ir paieškok teisėto šaltinio: leidyklų ir autorių puslapiai, literatūros žurnalai, LRT radioteka ir mediateka („Vakaras su knyga“, „Radijo teatras“, spektaklių įrašai). Į `data/prieiga.json` dėk tik atidarytus puslapius.
5. **Nepatikrintos nuorodos.** `data/prieiga.json` įrašus su `"patikrinta": false` atidaryk ir pataisyk.
6. **tekstai.lt teisės.** Svetainė neskelbia, ar turi leidimus, todėl nuorodų į ją čia nėra. Išsiaiškink.
7. **Vertėjai.** `data/pasaulio_autoriai.json` lauke `vertimas_lt` užpildyk trūkstamus vertėjus ir jų mirties metus.
8. **9–10 klasės.** `data/papildomi_9_10.json`: patikrink įrašus su `mires_patikrinta: false` ir pridėk nuorodas.
9. **Strofos.** 86 Maironio, 106 Nėries ir 10 Mickevičiaus kūrinių neteko tarpų tarp strofų. Pavadinimai surašyti failų antraštėse (`be_strofu_tarpu`). Atkurk skriptu iš Vikišaltinių, žodžių nekeisk.
10. **Skenavimo klaidos.** „Jaunojoje Lietuvoje“ likę „0“ vietoj „O“ ir panašiai. Taisyk tik palyginęs su leidimo skenu.
11. ~~Mačernio „Metų“ sonetai~~ Atlikta 2026-12-31: visi buvo 1970 m. „Vagos“ rinktinėje, tad kelti galima.
12. **Sausio 1 d.** Kasmet paleisk `scripts/build.py`: Lietuvoje laisvi tampa prieš 71 metus mirę autoriai.

Paleidimo komanda Claude Code:

> Perskaityk CLAUDE.md. Paleisk po agentą kiekvienam neatliktam punktui iš „Darbai būriui“. Kiekvienas agentas laikosi taisyklių, rašo tik į savo failus ir pabaigoje paleidžia scripts/check.py. Tada sujunk rezultatus, paleisk scripts/build.py ir atidaryk PR.
