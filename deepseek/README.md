# DeepSeek VBE rašiniams: rašytojas ir griežtas vertintojas (v4)

Dvi instrukcijos dviem atskiriems pokalbiams. A ir B kursui tinka tie patys failai: kursą nurodo laukas `KURSAS`.

| Failas | Ką daro |
|---|---|
| [rasytojas.txt](rasytojas.txt) | Parašo rašinį ir taiso jį pagal ataskaitą |
| [vertintojas.txt](vertintojas.txt) | Vertina pagal NŠA kriterijus, kiekvieną klaidą įrodo citata, teksto neperrašo. Tinka ir paties mokinio rašiniui |

Skirta mokytis ir DI įrankiams lyginti. DI parašytą rašinį pateikti kaip savo – nesavarankiškas darbas.

## Kaip naudoti

1. **Naujas pokalbis.** Prisek `rasytojas.txt`, įjunk paiešką ir „DeepThink“, jei tokius jungiklius matai. Išsiųsk rašytojo žinutę.
2. **Suskaičiuok žodžius** „Word“ arba „Google Docs“ programoje. Modelio skaičiumi nepasikliauk.
3. **Kitas naujas pokalbis.** Prisek `vertintojas.txt`, išsiųsk vertintojo žinutę. Rašytojo pokalbio čia nekelk.
4. **Grįžk į rašytojo pokalbį** ir įklijuok ataskaitą. Ji prasideda žodžiais „VERTINTOJO ATASKAITA“.
5. **Pataisytą rašinį vertink vėl naujame pokalbyje.** Baik, kai vertintojas rašo BAIGTI, kai balas nebekyla arba po trijų ratų. Pasilik geriausią versiją, nebūtinai paskutinę.
6. **Prieš galutinį sprendimą vertink du kartus** dviejuose naujuose pokalbiuose. Sudėk abiejų rastas klaidas, balu laikyk žemesnįjį: vienas vertinimas kartais praleidžia tai, ką randa kitas.
7. **Pats patikrink citatas ir faktus**, kurie pažymėti „nepatikrinta“.

### Žinutė rašytojui

```
KURSAS: A
TIPAS: probleminis klausimas
UŽDUOTIS: (tiksli formuluotė)
NUKREIPIAMIEJI KLAUSIMAI: (tik B kursui)
TEKSTAS: (visas užduotyje pateiktas tekstas su autoriumi ir pavadinimu)
KŪRINIAI: (kuo remtis)
ŠALTINIAI: (nuorodos į tų kūrinių tekstus)

Atsakyk trimis skyriais: SUPRATAU, RAŠINYS (4 pastraipos be antraščių), KONTROLĖ.
```

`KŪRINIAI` ir `ŠALTINIAI` neprivalomi, bet be jų modelis epizodus ima iš atminties ir gali juos išgalvoti. Saugiausia nurodyti kūrinį iš [tekstai/](../tekstai/) ir jo nuorodą arba prisegti patį failą.

### Žinutė vertintojui

```
KURSAS: A
TIPAS: probleminis klausimas
UŽDUOTIS:
NUKREIPIAMIEJI KLAUSIMAI: (tik B kursui)
TEKSTAS:
ŽODŽIŲ SKAIČIUS: (iš „Word“)
PROJEKTO TAISYKLĖS: TAIP (mokinio rašiniui šią eilutę ištrink)
RAŠINYS:

Pirma užpildyk visas PATIKROS lenteles, tik tada skirk balus.
```

`TIPAS` – `interpretavimas` arba `probleminis klausimas`. Užduočių sąrašas – [zinios/](../zinios/), laisvi kūrinių tekstai laukui `ŠALTINIAI` – [tekstai/](../tekstai/), kitų kūrinių teisėtos nuorodos – [KATALOGAS.md](../KATALOGAS.md).

### Per API

- `rasytojas.txt` arba `vertintojas.txt` – `system` žinutė, užduotis – `user`.
- Mąstymas įjungtas pagal nutylėjimą. Sunkiam darbui nurodyk `reasoning_effort: "max"`. `temperature` mąstymo režime neveikia.
- Kiekvienam vertinimui – naujas `messages` sąrašas, be rašytojo pokalbio.

## Kas pakeista, palyginti su v3

| v3 | v4 | Kodėl |
|---|---|---|
| Modelis pats skaičiuoja kiekvieno sakinio žodžius | Laikosi sakinių skaičiaus, žodžius skaičiuoja „Word“ | Bandyme modelis suklydo iki 26 žodžių, o skaičiavimas užėmė didžiąją mąstymo dalį |
| Rašytojas, mokytojas ir vertintojas viename atsakyme, 3–5 ratai „mąstymo etape“ | Vertintojas atskirame pokalbyje, rašytojas sau balų neskiria | Kai tas pats modelis rašo ir vertina bendrame kontekste, jo balai kyla, o žmonių vertinimas – ne ([Pan ir kt., 2024](https://arxiv.org/abs/2407.04549)) |
| Draudžiamos frazės, 4 pastraipos ir šaknies kartojimas atima taškų | Projekto taisyklės atskirtos ir balo nekeičia | NŠA kriterijuose jų nėra, todėl v3 balas buvo netikslus |
| Bent 5 pastabos kiekviename rate | Klaida tik su citata ir taisykle; abejotinos – atskirai | Privalomas skaičius skatina klaidas išgalvoti |
| Pasirenkamoji skyryba ir nesklandūs sakiniai neaptarti | Sąrašas NELAIKYTI KLAIDA | NŠA mokymuose tai nurodyta kaip dažna pačių vertintojų klaida |
| Tik ribos aukščiausiam kalbos balui | Visos A ir B lentelės, atimami taškai už apimtį | Be jų tikslaus balo nesuskaičiuosi |
| Kalba vertinama visame tekste | Iki 450 (A) arba 400 (B) žodžių | Taip nurodyta gairėse |
| Po citatos su „?“ ar „!“ taško nereikia | Tik kai cituojamas atskiras sakinys | Į sakinį įpintai citatai galioja kita taisyklė |
| B kursui „platesnis kontekstas“ netaikomas, tipai neatskirti | Interpretuojant kontekstas vertinamas ir B kursui (0–3), svarstant probleminį klausimą – ne | Taip pažymėta kriterijuose |
| Nuoroda į privalomų kūrinių sąrašą | Išimta | Kūriniai ir teisėtos nuorodos yra šios repozitorijos [kataloge](../KATALOGAS.md) |

Išliko: rašytojo ir griežto vertintojo idėja, 4 pastraipos, žodžių biudžetas, draudimas išgalvoti citatas.

## Kaip išbandyta

2026-12-30, „DeepSeek“ svetainė, 2026 m. užduotys: A – probleminis klausimas, B – interpretavimas. Po vieną bandymą kiekvienam atvejui, todėl tai patikra, ne statistika.

| Vertintojas | Pirmas v4 juodraštis | Antras juodraštis |
|---|---|---|
| Įterptos klaidos, kurias rado | 9 iš 10 | 10 iš 10 |
| Tas pats A rašinys | 67,4 | 62,1 |
| Tas pats B rašinys | 66,4 | 59,5 |

Juodraštis buvo per švelnus: nerado pakeistos citatos ir neatėmė taškų už nepatvirtintą epizodą. Antrasis rado, bet ne kiekvieną kartą.

Antrasis rašytojo juodraštis išbandytas tik su B užduotimi: jis pakeitė dviejų citatų formas ir vietoj konteksto nurodė tik parašymo vietą ir metus.

**Šios versijos failai po to dar taisyti ir „DeepSeek“ nebandyti.** Rašytojui pridėti citatų ir konteksto pavyzdžiai, vertintojui – balų riba dėl prieštaravimų ir dvi kalbos taisyklės. Neišbandyta ir tai, ar „DeepSeek“ atsidaro `ŠALTINIAI` nuorodas.

## Ko tikėtis

- Balas yra įvertis. 2026 m. NŠA mokymuose tą patį rašinį skirtingi vertintojai už turinį įvertino nuo 4 iki 16 balų, todėl ataskaitoje prašoma ribų.
- Lietuvių kalbos linksniai modeliams sunkūs: [2026 m. tyrime](https://aclanthology.org/2026.loreslm-1.32/) jie teisingą variantą atpažino 66–85 % atvejų. „DeepSeek“ tame tyrime nebuvo. Galutinį tekstą perskaityk pats.

## Šaltiniai

- [Bendrieji vertinimo kriterijai, 2026-05-18 įsakymas Nr. VK-470](https://www.nsa.smsm.lt/wp-content/uploads/2026/05/LKL-VBE-II-dalies-vertinimo-kriterijai-svetainei-1.pdf)
- [Vertinimo gairės 2026](https://www.nsa.smsm.lt/wp-content/uploads/2026/05/Vertinimo-gaires-2026.pdf) ir [jų priedas](https://www.nsa.smsm.lt/wp-content/uploads/2026/05/Gairiu_priedas-2026.pdf)
- [Vertintojų mokymų medžiaga, 2026 m.](https://www.nsa.smsm.lt/projektai/wp-content/uploads/2026/06/Lietuviu-k.-ir-literaturos-VBE-II-rastu-mokymu-III-d.-medziaga-viesinimui.pdf)
- [Įvertinti probleminio klausimo rašiniai su ekspertų komentarais, 2024 m.](https://www.nsa.smsm.lt/old/wp-content/uploads/2024/09/Aukstesniojo-lygio-probleminio-klausimo-darbu-pavyzdziai-ir-vertinimas-1.pdf) (senesni kriterijai; naudoti tik komentarai)
- [Kalbų VBE užduočių aprašas 2026–2027](https://www.nsa.smsm.lt/wp-content/uploads/2026/01/VBE_aprasas_Kalbos-2026-2027.pdf)
- „DeepSeek“: [mąstymo režimas](https://api-docs.deepseek.com/guides/thinking_mode/), [pakeitimų sąrašas](https://api-docs.deepseek.com/updates/)
