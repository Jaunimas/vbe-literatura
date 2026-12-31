# Įrašas „Raudonasis rašiklis“: ką redaguoti

Peržiūra: [PERZIURA-raudonas-rasiklis.mp4](PERZIURA-raudonas-rasiklis.mp4) (26 s, maža kokybė). Komandos paleidžiamos iš aplanko `video/`.

| Ką keisti | Failas | Po to paleisk |
|---|---|---|
| Ką sako balsas (titrai pasikeičia kartu) ir kada | [balso_tekstas.json](balso_tekstas.json), `eilutes` | `python kodas/balsas.py 1-raudonas-rasiklis b2` (`b2` – pakeistos eilutės `id`). Jei keitei tik laiką `t`, nieko |
| Užrašai įrašo pabaigoje | [balso_tekstas.json](balso_tekstas.json), `pabaigos_uzrasai` | Nieko |
| Rašiklio lentos: NĖRA TEZĖS, NEPAGRĮSTA, TRŪKSTA KABLELIO | [uzrasai_lentose.py](uzrasai_lentose.py) | `python 1-raudonas-rasiklis/uzrasai_lentose.py` |
| Ekrano puslapiai (kriterijai, klaidos) | [../2-perskeltas-miestas/uzrasai_lentose.py](../2-perskeltas-miestas/uzrasai_lentose.py), bendri abiem įrašams | `python 2-perskeltas-miestas/uzrasai_lentose.py` |
| Judesiai, kamera, rašiklio elgesys | [scena.py](scena.py) | Nieko |
| Įrašo trukmė, kada iššoka lentos | [laikai.py](laikai.py) | Nieko |
| Muzika, garso efektai, spalvos | [montazas.py](montazas.py) | Nieko |

`kadrai.py` tik paleidžia kūrimą, jo keisti nereikia. Balso įrašai – aplanke `balsas/`.

**Svarbu:** vaizdas prie balso čia neprisitaiko. Jei nauja eilutė ilgesnė, pakeisk ir kitų eilučių `t`, kad balsai nesutaptų.

## Peržiūra ir galutinis įrašas

```bash
cd 1-raudonas-rasiklis
python kadrai.py t 4 9 17.5        # bandomieji kadrai (sekundės) aplanke test/
cd ..
python kodas/galutinis.py 1-raudonas-rasiklis
```

Rezultatas: `1-raudonas-rasiklis/GALUTINIS-raudonas-rasiklis.mp4`. Mažos kokybės peržiūra ir laikas aprašyti [../README.md](../README.md#galutinis-įrašas).
