# Danui: konspektai ir likusios problemos

Būklė 2026-12-31, patikrinta pagal `main` pakeitimą `8a52a70`.

## Trumpai

- zmoniskai.lt konspektų **teksto repozitorijoje nėra**. Yra tik nuorodos.
- Tomas nusprendė tų konspektų nenaudoti. Vietoj jų rašome savus arba dedame nuorodas į kitus teisėtus šaltinius.
- Tomo autorių konspektai yra naujame aplanke [konspektai/](konspektai/): 41 kūrinys. 8 parašyti iš teksto, 33 – pagal šaltinius.
- Poetams, esė ir Radzevičiaus, Apučio, Hrabalo apsakymams konspektų nerašėme: kūriniai pasirenkami mokykloje. Jiems skirtos nuorodos „Kur skaityti“.
- Iš tavęs reikia dviejų dalykų: konspektų nepriskirtai daliai ir sprendimo dėl esamų zmoniskai.lt nuorodų.

## Ką radome

| Kur | Kas |
|---|---|
| `data/konspektai.json` | 161 nuoroda į zmoniskai.lt, 124 iš 129 programos įrašų. Tomo autoriams 77, nepriskirtiems 84 |
| `KATALOGAS.md` | tos pačios nuorodos stulpelyje „Konspektas“ (generuoja `scripts/build.py`) |
| `README.md`, `CLAUDE.md`, `scripts/build.py` | tik paminėjimas, kad nuorodos ten veda ir kad tekstų kopijuoti negalima |
| `tekstai/`, `zinios/`, kiti `data/*.json` | zmoniskai.lt nuorodų ar paminėjimų nėra |

Ieškojome svetainės vardo visuose failuose ir egzaminų PDF. Su pačios svetainės tekstais nelyginome, nes jų neatidarėme.

## Ką daryti tau

`ATSAKOMYBES.md` antra pusė dabar pažymėta „nepriskirta“. Jei ją imi tu, darbų eilė tokia:

1. **Nuspręsk dėl `data/konspektai.json`.** Nuorodos teisių nepažeidžia, todėl jų neištrynėme: failą sukūrei tu ir jis apima abi dalis. Galima palikti, pašalinti visas arba šalinti po vieną, kai atsiranda savas konspektas.
2. **Parašyk konspektus.** Taisyklės ir šablonas: [konspektai/README.md](konspektai/README.md).
   - Pirma privalomi: Donelaičio „Metai“, Maironio eilėraščiai, Mykolaičio-Putino „Altorių šešėly“ ir eilėraščiai, Savickio novelės.
   - Tada pasirenkami iš nurodytų: Žemaitė, Vaižgantas, Krėvė, Binkis, Brazdžionis, Mačernis, Nėris.
   - Lengviausia pradėti nuo tų, kurių tekstas jau yra `tekstai/`: „Metai“, Maironis, Žemaitė, „Dėdės ir dėdienės“, Mačernio „Vizijos“ ir sonetai.
3. **Paleisk** `python3 scripts/build.py && python3 scripts/check.py`. Naujas konspektas į katalogą įsirašo pats.

Užduotis Claude Code:

> Perskaityk CLAUDE.md, ATSAKOMYBES.md ir konspektai/README.md. Parašyk savus konspektus nepriskirtiems autoriams, pradėk nuo privalomų. zmoniskai.lt neatidaryk ir jo tekstų nenaudok. Jei kūrinio tekstas yra tekstai/ aplanke, perskaityk jį visą ir rašyk iš jo. Pabaigoje paleisk scripts/build.py ir scripts/check.py ir atidaryk PR.

## Problemos

1. **[PR 1](https://github.com/danassidlauskas2005-lang/vbe-literatura/pull/1) konfliktuoja su `main`.** Jo šaka atsišakojo ties `f7d6d24`, o vėliau `main` pasikeitė `data/prieiga.json` ir `KATALOGAS.md`. Prieš sujungiant reikia suderinti `data/prieiga.json`, o katalogą sugeneruoti iš naujo.
2. **Saugomi kūriniai be teisėtos nuorodos.** Pagal `ATSAKOMYBES.md` nuorodos neturi 24 nepriskirti ir 28 Tomo įrašai. PR 1 prideda nuorodas daliai Tomo įrašų.
3. **Nepatikrintos nuorodos.** `data/prieiga.json` 91 iš 111 įrašų pažymėtas `"patikrinta": false`, iš jų 42 nepriskirtų autorių.
4. **antologija.lt automatiškai neskaitoma.** Mūsų įrankis negavo svetainės `robots.txt` ir puslapio neatidarė. Kūrinius ten reikia skaityti naršyklėje.
5. **Saugomų kūrinių konspektai silpnesni.** Kai laisvo teksto nėra, remiamės kitais šaltiniais. Tokie konspektai pažymėti `pagrindas: šaltiniai`, juos turi peržiūrėti kūrinį skaitęs žmogus.
6. **Nėra rašymo teisių.** `Jaunimas` negali kelti šakų į šią repozitoriją, todėl viskas eina per PR iš [fork'o](https://github.com/Jaunimas/vbe-literatura). Prieigą suteikti galima Settings → Collaborators.
