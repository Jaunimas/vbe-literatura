# Savi konspektai

Čia dedame tik savo pačių parašytus konspektus. zmoniskai.lt konspektų tekstų nekopijuojame, neperfrazuojame ir rašydami jų neatidarome.

## Taisyklės

1. Jei kūrinio tekstas laisvas, konspektą rašyk iš paties teksto (`tekstai/`).
2. Jei tekstas saugomas, remkis patikimais šaltiniais ir juos nurodyk. Saugomo teksto necituok, nebent trumpai ir su nuoroda.
3. Ko nepavyko patikrinti pagal tekstą, surašyk skyriuje „Nepatikrinta“. Neatspėk.
4. Jei patikimo šaltinio nėra, konspekto nerašyk: pakanka nuorodos `data/prieiga.json`.
5. Prieš commit: `python3 scripts/build.py && python3 scripts/check.py`. `build.py` pats įrašo konspektą į katalogą, `check.py` tikrina antraštę ir šaltinius.

## Šablonas

```markdown
---
autorius: "kaip data/*.json"
kurinys: "kaip data/*.json"
pagrindas: tekstas        # arba: šaltiniai
parengta: 2026-12-31
---

# Autorius. „Kūrinys“

## Trumpai
## Kontekstas
## Siužetas (arba Sandara)
## Veikėjai (arba Lyrinis subjektas)
## Temos ir problemos
## Raiška
## Rašiniui
## Nepatikrinta
## Šaltiniai
```
