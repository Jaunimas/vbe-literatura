# Įrašas „Perskeltas miestas“: ką redaguoti

Peržiūra: [PERZIURA-perskeltas-miestas-be-dainos.mp4](PERZIURA-perskeltas-miestas-be-dainos.mp4) (56 s, maža kokybė, be dainos). Komandos paleidžiamos iš aplanko `video/`.

| Ką keisti | Failas | Po to paleisk |
|---|---|---|
| Ką sako balsas (titrai pasikeičia kartu) | [balso_tekstas.json](balso_tekstas.json), `eilutes` | `python kodas/balsas.py 2-perskeltas-miestas b2` (`b2` – pakeistos eilutės `id`) |
| Užrašai įrašo pabaigoje | [balso_tekstas.json](balso_tekstas.json), `pabaigos_uzrasai` | Nieko |
| Rašinys, klaidos, kriterijai, citatos, plytų užrašai, iškabos | [uzrasai_lentose.py](uzrasai_lentose.py) | `python 2-perskeltas-miestas/uzrasai_lentose.py` |
| Įrankio ekranas: kriterijai, klaidos, konspektų lietus | [scenos_irankio_ekranas.py](scenos_irankio_ekranas.py) | Nieko |
| Šokis ant sienos, sienos griūtis, muštynės | [scenos_sokis_ir_siena.py](scenos_sokis_ir_siena.py) | Nieko |
| Kameros perėjimai tarp scenų, pabaiga | [scenos_kameros_perejimai.py](scenos_kameros_perejimai.py) | Nieko |
| Pradžia: lentos 70/70 ir 0/70, mergina, vaikinas, langas | [../kodas/daiktai_ir_scenos.py](../kodas/daiktai_ir_scenos.py) | Nieko |
| Garso efektai, spalvos, komiksiniai užrašai (BUMT!) | [montazas.py](montazas.py) | Nieko |
| Daina | Įdėk `song.mp3` į šį aplanką | Nieko |

`kadrai.py` tik paleidžia kūrimą, o `laikai.py` ir `vidus/` laikus apskaičiuoja patys, tad jų keisti nereikia. Balso įrašai – aplanke `balsas/`.

**Svarbu:** vaizdas prisitaiko prie balso ilgio, todėl pakeitus tekstą gali pasikeisti visi kadrai ir įrašo trukmė. Pirma sutvarkyk tekstą, tik tada kurk galutinį. Sakinio ilgį išlaikyk panašų: ekrano veiksmai susieti su konkrečiais žodžiais.

## Peržiūra ir galutinis įrašas

```bash
cd 2-perskeltas-miestas
python kadrai.py t 5 60 136        # bandomieji kadrai (scenos taktai, 0–143) aplanke test/
cd ..
python kodas/galutinis.py 2-perskeltas-miestas
```

Rezultatas: `2-perskeltas-miestas/GALUTINIS-perskeltas-miestas.mp4`. Mažos kokybės peržiūra ir laikas aprašyti [../README.md](../README.md#galutinis-įrašas).
