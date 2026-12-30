#!/usr/bin/env python3
"""Patikra prieš kiekvieną commit: ar kiekvieną tekstą tikrai galima platinti ir ar jis švarus.

Paleidimas:  python3 scripts/check.py     (išeina su klaida, jei kas negerai)
"""
import datetime
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
METAI = datetime.date.today().year
KLAIDOS = []


def frontmatter(txt):
    m = re.match(r"---\n(.*?)\n---\n", txt, re.S)
    if not m:
        return None, txt
    d = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith((" ", "-")):
            k, v = line.split(":", 1)
            d[k.strip()] = v.strip().strip("\"'")
    return d, txt[m.end():]


def sk(v):
    m = re.search(r"\d{4}", str(v or ""))
    return int(m.group()) if m else None


for p in sorted((ROOT / "tekstai").rglob("*.md")):
    if p.name == "README.md":
        continue
    rel = p.relative_to(ROOT)
    fm, body = frontmatter(p.read_text(encoding="utf-8"))
    if fm is None:
        KLAIDOS.append(f"{rel}: nėra YAML antraštės")
        continue
    for k in ("autorius", "kurinys", "mires", "saltinis"):
        if k not in fm:
            KLAIDOS.append(f"{rel}: trūksta lauko „{k}“")
    mires, leid = sk(fm.get("mires")), sk(fm.get("pirmas_leidimas"))
    if not mires or mires + 70 >= METAI:
        KLAIDOS.append(f"{rel}: autorius Lietuvoje dar saugomas (mirė {mires})")
    # JAV: laisva, jei išleista daugiau nei prieš 95 metus arba autorius mirė iki 1945 m. imtinai
    # (tada 1996-01-01 kūrinys Lietuvoje jau buvo laisvas ir JAV apsauga neatkurta).
    # Išimtis: pirmą kartą 1978–2002 m. išleisti kūriniai JAV saugomi iki 2047 m. pabaigos.
    elif leid and 1978 <= leid <= 2002 and METAI <= 2047:
        KLAIDOS.append(f"{rel}: pirmą kartą išleista {leid} m., JAV saugoma iki 2047 m. pabaigos")
    elif mires > 1945 and not (leid and leid + 95 < METAI):
        KLAIDOS.append(f"{rel}: neįrodyta, kad laisva JAV (mirė {mires}, pirmas leidimas {leid})")
    if len(body.split()) < 30:
        KLAIDOS.append(f"{rel}: įtartinai trumpas tekstas")
    for bad in ("{{", "[[", "<ref", "Kategorija:", "</poem>", "<poem", "�"):
        if bad in body:
            KLAIDOS.append(f"{rel}: liko žymėjimo „{bad}“")

# Savi konspektai: privaloma antraštė, šaltiniai ir jokio zmoniskai.lt.
ZINOMI = {(r["autorius"], r["kurinys"]) for f in ("lietuviu_autoriai", "pasaulio_autoriai")
          for r in json.loads((ROOT / "data" / f"{f}.json").read_text(encoding="utf-8"))}
for p in sorted((ROOT / "konspektai").glob("*.md")):
    if p.name == "README.md":
        continue
    rel, txt = p.relative_to(ROOT), p.read_text(encoding="utf-8")
    fm, body = frontmatter(txt)
    if fm is None:
        KLAIDOS.append(f"{rel}: nėra YAML antraštės")
        continue
    if (fm.get("autorius"), fm.get("kurinys")) not in ZINOMI:
        KLAIDOS.append(f"{rel}: tokio autoriaus ir kūrinio poros nėra data/*.json")
    if fm.get("pagrindas") not in ("tekstas", "šaltiniai"):
        KLAIDOS.append(f"{rel}: „pagrindas“ turi būti „tekstas“ arba „šaltiniai“")
    if "zmoniskai" in txt.lower():
        KLAIDOS.append(f"{rel}: konspekte minimas zmoniskai.lt")
    if "## Šaltiniai" not in body or "](" not in body.split("## Šaltiniai")[-1]:
        KLAIDOS.append(f"{rel}: nėra šaltinių su nuorodomis")

for p in sorted((ROOT / "data").glob("*.json")):
    try:
        json.loads(p.read_text(encoding="utf-8"))
    except ValueError as e:
        KLAIDOS.append(f"{p.relative_to(ROOT)}: blogas JSON ({e})")

for t in json.loads((ROOT / "data" / "tekstai.json").read_text(encoding="utf-8")):
    if t.get("file") and not (ROOT / t["file"]).exists():
        KLAIDOS.append(f"data/tekstai.json: nėra failo {t['file']}")

print("\n".join(KLAIDOS) or "Viskas gerai.")
sys.exit(bool(KLAIDOS))
