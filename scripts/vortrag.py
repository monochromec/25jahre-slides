#!/usr/bin/env python3
"""Stellt aus einer Vortragsdatei (vortraege/*.yaml) eine Präsentation zusammen.

Aufruf:
    scripts/vortrag.py vortraege/beispiel-20min.yaml            # baut ODP + PDF nach build/
    scripts/vortrag.py vortraege/beispiel-20min.yaml --nur-md   # nur das Markdown erzeugen
    scripts/vortrag.py vortraege/beispiel-20min.yaml --zeit     # nur die Sprechzeit anzeigen
    scripts/vortrag.py vortraege/beispiel-20min.yaml --en       # englische Module (folien.en.md)

Benötigt: Python 3 mit PyYAML, pandoc, LibreOffice (soffice).

Format der Vortragsdatei: siehe vortraege/README.md
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

import yaml

import logo as logo_mod

ROOT = Path(__file__).resolve().parent.parent
MODULE_DIR = ROOT / "module"
TEMPLATE_DIR = ROOT / "template"
STANDARD_LAYOUT = "freifunk"
COMMUNITY_PLATZHALTER = "{{COMMUNITY}}"

FRONT_MATTER = re.compile(r"\A---\n.*?\n---\n", re.S)
COMMENT = re.compile(r"<!--.*?-->", re.S)
SLIDE_HEADING = re.compile(r"^## ", re.M)
KURZ = re.compile(r"^## .*\{[^}]*\.kurz[^}]*\}", re.M)
# "Ca. 90 Sekunden", "ca. 2 Minuten", "Ca. 1,5 Minuten", "Ca. eine Minute"
# "Approx. 90 seconds", "approx. 2 minutes", "Approx. 1.5 minutes", "Approx. one minute"
DAUER = re.compile(
    r"\b(?:ca|approx)\.\s*(\d+(?:[.,]\d+)?|eine|einer|zwei|drei|vier|fünf|a|one|two|three|four|five)"
    r"\s+(Sekunden|Minuten?|seconds?|minutes?)\b",
    re.I,
)
ZAHLWORT = {"eine": 1, "einer": 1, "zwei": 2, "drei": 3, "vier": 4, "fünf": 5,
            "a": 1, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5}

# Dateiname der Module und Texte der Schlussfolie je Sprache
SPRACHEN = {
    "de": {"datei": "folien.md", "dank": "Vielen Dank!",
           "nachweis": "Folien: 25 Jahre Freifunk – gemeinsames Slidedeck, CC BY-SA 4.0"},
    "en": {"datei": "folien.en.md", "dank": "Thank you!",
           "nachweis": "Slides: 25 Years of Freifunk – shared slide deck, CC BY-SA 4.0"},
}


def fehler(text):
    print(f"Fehler: {text}", file=sys.stderr)
    sys.exit(1)


def lade_vortrag(pfad):
    daten = yaml.safe_load(Path(pfad).read_text(encoding="utf-8")) or {}
    for feld in ("titel", "module"):
        if not daten.get(feld):
            fehler(f"'{feld}' fehlt in {pfad}")
    fassung = daten.get("fassung", "lang")
    if fassung not in ("lang", "kurz"):
        fehler(f"'fassung' muss 'lang' oder 'kurz' sein, nicht '{fassung}'")
    daten["fassung"] = fassung
    layout = daten.get("layout", STANDARD_LAYOUT)
    if not (TEMPLATE_DIR / layout / "reference.pptx").exists():
        verfuegbar = ", ".join(sorted(p.name for p in TEMPLATE_DIR.iterdir() if p.is_dir()))
        fehler(f"Layout '{layout}' gibt es nicht. Verfügbar: {verfuegbar}")
    daten["layout"] = layout
    return daten


def vorlage(layout, community, ziel):
    """Kopiert die Layout-Vorlage und setzt den Community-Namen ein."""
    quelle = TEMPLATE_DIR / layout / "reference.pptx"
    name = escape(community or "Freifunk")
    with zipfile.ZipFile(quelle) as zin, zipfile.ZipFile(ziel, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            daten = zin.read(item.filename)
            if item.filename.endswith(".xml"):
                daten = daten.replace(COMMUNITY_PLATZHALTER.encode(), name.encode("utf-8"))
            zout.writestr(item, daten)
    return ziel


def folien_eines_moduls(name, dateiname="folien.md"):
    """Liefert die Folien eines Moduls als Liste von Markdown-Blöcken."""
    datei = MODULE_DIR / name / dateiname
    if not datei.exists():
        fehler(f"Modul '{name}' gibt es nicht ({datei.relative_to(ROOT)})")
    text = datei.read_text(encoding="utf-8")
    text = FRONT_MATTER.sub("", text)
    text = COMMENT.sub("", text)
    # Bildpfade relativ zum Repo machen, damit pandoc sie vom Repo-Wurzelverzeichnis aus findet
    text = re.sub(r"\]\((media/)", rf"](module/{name}/\1", text)
    starts = [m.start() for m in SLIDE_HEADING.finditer(text)]
    return [text[a:b].strip() + "\n" for a, b in zip(starts, starts[1:] + [len(text)])]


def dauer_in_sekunden(folie):
    m = DAUER.search(folie)
    if not m:
        return None
    wert = m.group(1).lower()
    zahl = ZAHLWORT.get(wert) or float(wert.replace(",", "."))
    return zahl * (1 if m.group(2).lower().startswith("se") else 60)


def titel_der_folie(folie):
    zeile = folie.splitlines()[0][3:]
    return re.sub(r"\s*\{[^}]*\}\s*$", "", zeile).strip()


def zeit(sekunden):
    m, s = divmod(int(round(sekunden)), 60)
    return f"{m}:{s:02d} min"


def stelle_zusammen(vortrag, englisch=False):
    """Gibt (markdown, zeitbericht) zurück."""
    sprache = SPRACHEN["en" if englisch else "de"]
    teile, bericht, gesamt = [], [], 0.0
    ohne_zeit = []
    for name in vortrag["module"]:
        folien = folien_eines_moduls(name, sprache["datei"])
        if vortrag["fassung"] == "kurz":
            folien = [f for f in folien if KURZ.match(f)]
        if not folien:
            print(f"Hinweis: Modul '{name}' hat keine Folien für die Fassung '{vortrag['fassung']}'",
                  file=sys.stderr)
            continue
        if any("TODO" in f for f in folien):
            print(f"Hinweis: Modul '{name}' enthält noch TODOs", file=sys.stderr)
        summe = 0.0
        for f in folien:
            d = dauer_in_sekunden(f)
            if d is None:
                ohne_zeit.append(f"{name}: {titel_der_folie(f)}")
            else:
                summe += d
        gesamt += summe
        bericht.append(f"  {name:<34} {len(folien):>2} Folien  {zeit(summe):>10}")
        teile.extend(folien)

    kontakt = vortrag.get("kontakt", "freifunk.net")
    teile.append(
        f"## {sprache['dank']}\n\n"
        f"{kontakt}\n\n"
        f"{sprache['nachweis']}\n"
    )

    meta = {"title": vortrag["titel"],
            "lang": "en" if englisch else vortrag.get("sprache", "de")}
    if vortrag.get("untertitel"):
        meta["subtitle"] = vortrag["untertitel"]
    if vortrag.get("vortragende"):
        meta["author"] = vortrag["vortragende"]
    if vortrag.get("datum"):
        meta["date"] = str(vortrag["datum"])
    kopf = "---\n" + yaml.safe_dump(meta, allow_unicode=True, sort_keys=False) + "---\n\n"

    bericht.append(f"  {'Gesamt (ohne Titel/Schluss)':<34} {'':>9}  {zeit(gesamt):>10}")
    if ohne_zeit:
        bericht.append("  Ohne Zeitangabe in den Notizen:")
        bericht.extend(f"    - {x}" for x in ohne_zeit)
    return kopf + "\n".join(teile), "\n".join(bericht)


def baue(markdown, ziel_name, layout=STANDARD_LAYOUT, community=None, logo=None):
    for prog in ("pandoc", "soffice"):
        if not shutil.which(prog):
            fehler(f"'{prog}' ist nicht installiert")
    out = ROOT / "build"
    out.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        ref = vorlage(layout, community, Path(tmp) / "reference.pptx")
        if logo:
            logo_mod.setze_logo(ref, *logo, platte=(layout != "einfach"))
        md = Path(tmp) / f"{ziel_name}.md"
        pptx = Path(tmp) / f"{ziel_name}.pptx"
        md.write_text(markdown, encoding="utf-8")
        cmd = ["pandoc", str(md), "-o", str(pptx), "--reference-doc", str(ref)]
        subprocess.run(cmd, cwd=ROOT, check=True)
        for fmt in ("odp", "pdf"):
            subprocess.run(
                ["soffice", "--headless", "--convert-to", fmt, "--outdir", str(out), str(pptx)],
                check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
    return out / f"{ziel_name}.odp", out / f"{ziel_name}.pdf"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("vortrag", help="Pfad zur Vortragsdatei (YAML)")
    p.add_argument("--nur-md", action="store_true", help="nur das zusammengesetzte Markdown nach build/ schreiben")
    p.add_argument("--zeit", action="store_true", help="nur die geschätzte Sprechzeit anzeigen")
    p.add_argument("--en", action="store_true",
                   help="englische Module (folien.en.md) statt der deutschen verwenden")
    args = p.parse_args()

    vortrag = lade_vortrag(args.vortrag)
    logo = None
    if vortrag.get("logo") and not args.zeit:
        try:
            logo = logo_mod.lade_logo(str(vortrag["logo"]).strip())
        except logo_mod.LogoFehler as e:
            fehler(str(e))
    # Eigener Name für die englische Fassung, damit die deutsche nicht überschrieben wird
    name = Path(args.vortrag).stem + ("-en" if args.en else "")
    markdown, bericht = stelle_zusammen(vortrag, args.en)

    print(f"{vortrag['titel']} ({vortrag['fassung']}fassung, Layout {vortrag['layout']})")
    print(bericht)
    if args.zeit:
        return
    if args.nur_md:
        (ROOT / "build").mkdir(exist_ok=True)
        ziel = ROOT / "build" / f"{name}.md"
        ziel.write_text(markdown, encoding="utf-8")
        print(f"Geschrieben: {ziel.relative_to(ROOT)}")
        return
    odp, pdf = baue(markdown, name, vortrag["layout"], vortrag.get("community"), logo)
    print(f"Fertig: {odp.relative_to(ROOT)}, {pdf.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
