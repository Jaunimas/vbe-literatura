#!/usr/bin/env python3
"""Iš data/*.json sugeneruoja KATALOGAS.md, data/katalogas.csv ir tekstai/README.md.

Paleidimas:  python3 scripts/build.py
Teisinis statusas skaičiuojamas pagal šiandienos datą, todėl sausio 1 d. pakanka
paleisti iš naujo: nauji laisvi autoriai persikelia patys.
"""
import csv
import datetime
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
METAI = datetime.date.today().year


def load(name):
    p = DATA / name
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else []


def raktas(r):
    return norm(r["autorius"]), norm(r["kurinys"])


def teises(mires, gimes=None):
    """LR ATGTĮ 34 str.: autoriaus gyvenimas + 70 metų, skaičiuojant nuo kitų metų sausio 1 d."""
    if mires is None:
        return "saugomas" if gimes and gimes > 1900 else "neaišku"
    return "laisvas" if mires + 70 < METAI else "saugomas"


def laisvas_nuo(mires):
    return mires + 71 if mires else None


def esc(s):
    return str(s if s is not None else "").replace("|", "\\|").replace("\n", " ").strip()


def norm(s):
    return "".join(c for c in str(s or "").lower() if c.isalnum())


def savi_konspektai():
    """konspektai/*.md antraštės: {(autorius, kūrinys): kelias}."""
    out = {}
    for p in sorted((ROOT / "konspektai").glob("*.md")):
        if p.name == "README.md":
            continue
        fm = p.read_text(encoding="utf-8").split("---")[1]
        d = dict(l.split(":", 1) for l in fm.splitlines() if ":" in l and l[0].isalpha())
        d = {k: v.strip().strip('"') for k, v in d.items()}
        out[(norm(d["autorius"]), norm(d["kurinys"]))] = f"konspektai/{p.name}"
    return out


def main():
    lt, pas = load("lietuviu_autoriai.json"), load("pasaulio_autoriai.json")
    papild, prieiga, tekstai = load("papildomi_9_10.json"), load("prieiga.json"), load("tekstai.json")
    konsp = {(norm(x["autorius"]), norm(x["kurinys"])): x["nuorodos"] for x in load("konspektai.json")}
    savi = savi_konspektai()

    def nuorodos(r):
        out, seen = [], set()
        kurinys = r["kurinys"].removesuffix(" (ištrauka)")
        for t in tekstai:
            if t.get("file") and norm(t["autorius"]) == norm(r["autorius"]) and (
                norm(t["kurinys"]) == norm(kurinys) or kurinys in t.get("atitinka", [])
            ):
                out.append(f"[tekstas čia]({t['file']})")
        for a in prieiga:
            if a["url"] in seen:
                continue
            if norm(a["autorius"]) == norm(r["autorius"]) and norm(a["kurinys"]) == norm(r["kurinys"]):
                seen.add(a["url"])
                out.append(f"[{esc(a['saltinis'])}{' (įrašas)' if 'įrašas' in a.get('tipas', '') else ''}]({a['url']})")
        for k, v in (("originalo_nuoroda", "originalas"), ("angliskai_nuoroda", "angliškai")):
            if r.get(k):
                out.append(f"[{v}]({r[k]})")
        return out

    rows = []
    for r in lt + pas:
        r = dict(r)
        r["teises"] = teises(r.get("mires"), r.get("gimes"))
        r["laisvas_nuo"] = laisvas_nuo(r.get("mires"))
        r["nuorodos"] = nuorodos(r)
        r["pasaulio"] = r in pas or "autorius_orig" in r
        rows.append(r)

    md = ["# Katalogas", "",
          f"Sugeneruota {datetime.date.today().isoformat()} iš `data/`. Ranka netaisyti: keisk JSON ir paleisk `python3 scripts/build.py`.", "",
          "**Kursas**: B – bendrasis, A – išplėstinis. **Teisės** nurodo statusą Lietuvoje. Vertimas saugomas atskirai (vertėjo gyvenimas + 70 metų).", "", "**Nuorodos**: ibiblioteka.lt reikia skaitytojo pažymėjimo; „biblioteka“ reiškia, kad teisėto atviro šaltinio internete nerasta. **Konspektas**: „mūsų“ – savas konspektas aplanke [konspektai/](konspektai/); numeriai veda į zmoniskai.lt (komercinė svetainė: trumpa dalis atvira, išsami – su nemokama paskyra).", ""]
    for klase in ("III", "IV"):
        md += [f"## {klase} gimnazijos klasė", ""]
        epochos = []
        for r in rows:
            if r["klase"] == klase and r["epocha"] not in epochos:
                epochos.append(r["epocha"])
        for e in epochos:
            md += [f"### {e}", "", "| Autorius | Kūrinys | Kursas | Statusas | Teisės | Kur skaityti | Apie autorių |", "|---|---|---|---|---|---|---|"]
            for r in rows:
                if r["klase"] != klase or r["epocha"] != e:
                    continue
                t = r["teises"]
                if t == "laisvas" and r.get("autorius_orig"):
                    t = "originalas ir bent vienas vertimas laisvi" if r.get("vertimas_laisvas") else "originalas laisvas, vertimas – atskirai"
                if t == "saugomas" and r["laisvas_nuo"]:
                    t += f" iki {r['laisvas_nuo'] - 1} m. pabaigos"
                md.append("| " + " | ".join([
                    esc(r["autorius"]), esc(r["kurinys"]), esc(r["kursas"]), esc(r["statusas"]), t,
                    " · ".join(r["nuorodos"]) or "biblioteka",
                    " · ".join(([f"[**mūsų**]({savi[raktas(r)]})"] if raktas(r) in savi else []) + [
                        f"[{i}]({u})" for i, u in enumerate(konsp.get(raktas(r), []), 1)]) or "–"]) + " |")
            md.append("")
    if papild:
        md += ["## Papildomai: 9–10 klasių skaitiniai", "",
               "Šių kūrinių VBE sąraše nėra, bet juos galima naudoti kaip kultūrinę patirtį probleminio klausimo rašinyje.", "",
               "| Klasė | Autorius | Kūrinys | Teisės | Kur skaityti ar klausyti |", "|---|---|---|---|---|"]
        for r in papild:
            t = r["teises"] if r.get("mires") is None else teises(r["mires"], r.get("gimes"))
            md.append(f"| {esc(r['klase'])} | {esc(r['autorius'])} | {esc(r['kurinys'])} | {t} | {' · '.join(nuorodos(r)) or '–'} |")
        md.append("")
    (ROOT / "KATALOGAS.md").write_text("\n".join(md), encoding="utf-8")

    cols = ["klase", "kursas", "statusas", "epocha", "autorius", "autorius_orig", "kurinys", "kurinys_orig",
            "gimes", "mires", "teises", "laisvas_nuo", "pirmas_leidimas", "mires_saltinis", "pastaba"]
    with open(DATA / "katalogas.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

    tx = ["# Tekstai", "", "Pilni tekstai, kuriuos teisėta platinti ir Lietuvoje, ir JAV (ten stovi GitHub serveriai).", "",
          "| Autorius | Kūrinys | Failas | Žodžių | Šaltinis | Pastaba |", "|---|---|---|---|---|---|"]
    for t in tekstai:
        if t.get("file"):
            rel = t["file"].replace("tekstai/", "", 1)
            dar = f" ir dar {len(t['saltiniai']) - 1}" if len(t["saltiniai"]) > 1 else ""
            tx.append(f"| {esc(t['autorius'])} | {esc(t['kurinys'])} | [{rel}]({rel}) | {t.get('zodziu', '')} | [Vikišaltiniai]({t['saltiniai'][0]}){dar} | {esc(t.get('pastaba'))} |")
    (ROOT / "tekstai").mkdir(exist_ok=True)
    (ROOT / "tekstai" / "README.md").write_text("\n".join(tx) + "\n", encoding="utf-8")

    n = lambda s: sum(r["teises"] == s for r in rows)
    print(f"III–IV kl.: {len(rows)} įrašų | laisvi {n('laisvas')} | saugomi {n('saugomas')} | neaišku {n('neaišku')} | "
          f"be nuorodos {sum(not r['nuorodos'] for r in rows)} | 9–10 kl.: {len(papild)} | tekstų: {sum(bool(t.get('file')) for t in tekstai)}")


if __name__ == "__main__":
    main()
