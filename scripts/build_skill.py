#!/usr/bin/env python3
"""Surenka Claude skill iš šios repozitorijos failų.

Ranka rašoma tik skill/vbe-literatura/. Visa kita – kriterijai, katalogas, konspektai, tekstai –
imama iš repozitorijos, todėl pakeitus juos pakanka paleisti šį skriptą.

    python3 scripts/build_skill.py          # sukuria skill/vbe-literatura.zip
    python3 scripts/build_skill.py --check  # tikrina, ar failas nepasenęs
"""
import pathlib
import re
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "skill/vbe-literatura"
OUT = ROOT / "skill/vbe-literatura.zip"
GH = "https://github.com/danassidlauskas2005-lang/vbe-literatura/blob/main/"
DATA = ("lietuviu_autoriai", "pasaulio_autoriai", "papildomi_9_10", "prieiga", "saltiniai", "tekstai")


def skyriai(failas, numeriai):
    """Paima nurodytus instrukcijų skyrius ir paverčia juos Markdown."""
    txt = (ROOT / failas).read_text(encoding="utf-8")
    dalys = re.split(r"^={20,}\n(\d+)\. (.+)\n={20,}\n", txt, flags=re.M)
    rasta = {int(dalys[i]): (dalys[i + 1], dalys[i + 2].strip()) for i in range(1, len(dalys), 3)}
    truksta = set(numeriai) - set(rasta)
    if truksta:
        sys.exit(f"{failas}: nėra skyrių {sorted(truksta)}")
    # lygiavimas tarpais (lentelės) Markdown'e išliktų tik kodo bloke
    def blokas(t):
        # DeepSeek žodžių suskaičiuoti negali, Claude tam turi skriptą
        t = re.sub(r"^Žodžių po vieną neskaičiuok:.*\n", "", t, flags=re.M)
        # turinio lygio rinkimas Claude'ui aprašytas vertinti.md: DeepSeek ribos jam per griežtos
        t = re.sub(r"^KAIP PASIRINKTI LYGĮ.*\n(?:- (?!Kontekstas interpretuojant).*\n)+", "KONTEKSTO RIBA (lygio rinkimas – `vertinti.md`)\n", t, flags=re.M)
        t = re.sub(r"^Jei „Word“ skaičius nenurodytas,.*\n?", "", t, flags=re.M)
        t = re.sub(r"(?:^(?!- |#).*\S {3,}\S.*\n?)+", lambda m: "```\n" + m.group().rstrip("\n") + "\n```\n", t + "\n", flags=re.M)
        return re.sub(r"```\n([AB] KURSAS)\n```\n", r"\1\n", t)
    return "\n".join(f"## {n}. {rasta[n][0]}\n\n{blokas(rasta[n][1])}" for n in numeriai)


def failai():
    f = {}
    for p in sorted(SRC.rglob("*")):
        if p.is_file() and "__pycache__" not in p.parts:
            f[p.relative_to(SRC).as_posix()] = p.read_bytes()

    def deti(kelias, txt):
        f[kelias] = txt.encode("utf-8")

    deti("references/kriterijai.md",
         "# Vertinimo kriterijai ir klaidų lentelės\n\nSugeneruota iš `deepseek/vertintojas.txt`. Eiga ir atsakymo forma – `vertinti.md`.\n\n"
         + skyriai("deepseek/vertintojas.txt", (3, 4, 5, 6, 7)))
    deti("references/rasytojo-taisykles.md",
         "# Rašytojo taisyklės\n\nSugeneruota iš `deepseek/rasytojas.txt`. Kas Claude'ui kitaip – `rasyti.md`; jis viršesnis.\n\n"
         + skyriai("deepseek/rasytojas.txt", (3, 5, 6, 7, 8)))
    zin = (ROOT / "zinios/README.md").read_text(encoding="utf-8")
    zin = zin.replace("](uzduotys/", f"]({GH}zinios/uzduotys/").replace("](../LEGAL.md)", "](../LEGAL.md)")
    deti("references/uzduotys.md", zin)
    for p in sorted((ROOT / "konspektai").glob("*.md")):
        if p.name != "README.md":
            f[f"references/konspektai/{p.name}"] = p.read_bytes()
    for d in DATA:
        f[f"data/{d}.json"] = (ROOT / f"data/{d}.json").read_bytes()
    for p in sorted((ROOT / "tekstai").rglob("*.md")):
        if p.name != "README.md":
            f[p.relative_to(ROOT).as_posix()] = p.read_bytes()
    f["LEGAL.md"] = (ROOT / "LEGAL.md").read_bytes()
    return f


def main():
    f = failai()
    for k, v in f.items():
        if b"zmoniskai" in v.lower():
            sys.exit(f"{k}: minimas zmoniskai.lt, į skill nededama")
    m = re.match(rb"---\nname: (.+)\ndescription: (.+)\n---\n", f["SKILL.md"])
    if not m or len(m.group(2).decode()) > 1024 or b"<" in m.group(2):
        sys.exit("SKILL.md: bloga antraštė arba aprašas ilgesnis nei 1024 ženklai")
    if "--check" in sys.argv:
        if not OUT.exists():
            sys.exit("Nėra skill/vbe-literatura.zip")
        with zipfile.ZipFile(OUT) as z:
            yra = {n.split("/", 1)[1]: z.read(n) for n in z.namelist()}
        if yra != f:
            sys.exit("Skill pasenęs: " + ", ".join(sorted(k for k in yra.keys() | f.keys() if yra.get(k) != f.get(k))))
        print("Skill atitinka repozitoriją.")
        return
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for k in sorted(f, key=lambda k: (k != "SKILL.md", k)):
            i = zipfile.ZipInfo("vbe-literatura/" + k, (2026, 1, 1, 0, 0, 0))
            i.compress_type = zipfile.ZIP_DEFLATED
            i.external_attr = 0o644 << 16
            z.writestr(i, f[k])
    print(f"{OUT.relative_to(ROOT)}: {len(f)} failai, {OUT.stat().st_size // 1024} KB, konspektų {sum('konspektai/' in k for k in f)}")


if __name__ == "__main__":
    main()
