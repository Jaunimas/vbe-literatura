# Claude skill: VBE literatūra

Pagalbininkas lietuvių kalbos ir literatūros VBE, A ir B kursui. Ką moka:

- **Įvertinti tavo rašinį** pagal 2026 m. NŠA kriterijus: balas iš 70, kiekviena klaida su citata ir ką taisyti pirmiausia.
- **Parašyti pavyzdinį rašinį**: teksto interpretavimą arba probleminį klausimą.
- **Patarti, kaip rašyti gerai**: planas, pastraipa, tikrinimo eilė, ko vengti ir kodėl. Prie patarimo nurodyta, ar tai NŠA reikalavimas, ar mokytojo nuomonė.
- **Patikrinti citatas** žodis po žodžio ir suskaičiuoti žodžius.
- **Rasti kūrinį**: ar privalomas, kur teisėtai skaityti, konspektas, visas tekstas, jei jis laisvas.

Atsisiųsti: **[vbe-literatura.zip](vbe-literatura.zip)** (atsidaręs spausk „Download raw file“).

## Įdiegti Claude programėlėje ar svetainėje

1. **Settings → Capabilities**: įjunk „Code execution and file creation“ (naujame lange – „Create and edit files“).
2. Šone spausk **Plugins** (arba atidaryk [claude.ai/plugins](https://claude.ai/plugins)), tada **Add → Upload plugin**.
3. Įkelk `vbe-literatura.zip`. Neišpakuok. Tinka ir nemokama paskyra.

Jei šone dar matai **Customize**: Customize → Skills → + → Create skill → Upload a skill.

[Oficiali instrukcija](https://support.claude.com/en/articles/12512180-use-skills-in-claude). Įmonės ar mokyklos paskyroje įkėlimą gali būti išjungęs administratorius.

## Įdiegti Claude Code

Išpakuok ZIP į `~/.claude/skills/`, kad būtų `~/.claude/skills/vbe-literatura/SKILL.md`. Reikia Python 3.

## Kaip naudoti

Rašyk paprastai, prie užduoties nurodydamas A arba B:

> Įvertink mano rašinį. B kursas, interpretavimas. Užduotis: … Tekstas: … Rašinys: …

> Parašyk pavyzdinį rašinį. A kursas, probleminis klausimas „…“. Tekstas: …

> Kas privaloma B kursui?

Balas yra įvertis, ne NŠA sprendimas. DI parašytą rašinį pateikti kaip savo – nesavarankiškas darbas.

## Kaip išbandyta

2026-12-30 ir 31, su Claude Opus 5.6. Bandymų mažai, tai patikra, ne statistika.

| Bandymas | Rezultatas |
|---|---|
| A rašinys su 9 tyčia įterptomis klaidomis | Rado visas 9 |
| NŠA paskelbtas A pavyzdys, turinys ekspertų įvertintas 15 iš 16 | Skyrė 14 |
| NŠA paskelbtas A pavyzdys, 12–14 iš 16 | Pirma skyrė 9; pataisius taisykles – 14. Taisyta pagal tą patį rašinį, todėl tai ne nepriklausomas patvirtinimas |
| B interpretavimas, Maironio „Vakaras“ | 421 žodis, visos 6 citatos tikslios, kontekstas rastas tekstuose. Atskiras Claude vertintojas skyrė 70 iš 70 (ribos 65–70), todėl savo rašinius jis gali vertinti per gerai |

NŠA pavyzdžiai vertinti pagal 2024 m. kriterijus, kurių skalė kiek kitokia. Mokinių B kurso darbais nebandyta.

## Kaip atnaujinti

Skill surenkamas iš šios repozitorijos: kriterijai ir rašymo taisyklės iš [deepseek/](../deepseek/), katalogas iš [data/](../data/), [konspektai/](../konspektai/), [tekstai/](../tekstai/) ir [zinios/](../zinios/). Pakeitęs juos ar pridėjęs konspektą, paleisk:

```bash
python3 scripts/build_skill.py          # surenka vbe-literatura.zip
python3 scripts/build_skill.py --check  # tikrina, ar jis nepasenęs
```

Ranka taisoma tik [vbe-literatura/](vbe-literatura/). Kas iš kur paimta ir kam taikoma [LEGAL.md](../LEGAL.md) – [SALTINIAI.md](vbe-literatura/SALTINIAI.md).
