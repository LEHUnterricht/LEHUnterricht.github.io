#!/usr/bin/env python3
"""Veröffentlicht eine HTML-Datei im Portal und erzeugt die QR-Codes.

Beispiele:
  # neues Projekt oder neue Version (Link und QR-Code bleiben gleich)
  python3 tools/veroeffentlichen.py sportkurswahl Datei.html \
      --titel "Sek II Sportkurswahlen" --fach Sport --art Infoseite

  # Projekt im Portal ins Archiv verschieben (Seite bleibt erreichbar)
  python3 tools/veroeffentlichen.py sportkurswahl --status archiviert

  # nur alle QR-Codes neu erzeugen
  python3 tools/veroeffentlichen.py --nur-qr

Benötigt: pip install qrcode pillow
"""
import argparse
import datetime
import json
import re
import shutil
from pathlib import Path

import qrcode
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
DATEN = ROOT / "projekte.json"
QR_DIR = ROOT / "qr"
RESERVIERT = {"qr", "tools", "assets"}


def laden():
    return json.loads(DATEN.read_text(encoding="utf-8"))


def speichern(daten):
    DATEN.write_text(json.dumps(daten, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def schrift(groesse):
    for name in ("DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                 "Arial Bold.ttf", "arialbd.ttf"):
        try:
            return ImageFont.truetype(name, groesse)
        except OSError:
            continue
    return ImageFont.load_default()


def qr_png(projekt):
    """QR-Code mit Titel darunter, druck- und beamertauglich (ca. 1000 px breit)."""
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=24, border=4)
    qr.add_data(projekt["url"])
    qr.make(fit=True)
    code = qr.make_image(fill_color="black", back_color="white").convert("RGB")
    breite = code.width
    titel = projekt["titel"]
    f = schrift(46)
    zeilen, zeile = [], ""
    for wort in titel.split():
        probe = (zeile + " " + wort).strip()
        if f.getlength(probe) > breite - 80 and zeile:
            zeilen.append(zeile)
            zeile = wort
        else:
            zeile = probe
    zeilen.append(zeile)
    hoehe_text = 60 * len(zeilen) + 40
    bild = Image.new("RGB", (breite, code.height + hoehe_text), "white")
    bild.paste(code, (0, 0))
    d = ImageDraw.Draw(bild)
    y = code.height - 30
    for z in zeilen:
        d.text(((breite - f.getlength(z)) / 2, y), z, font=f, fill="black")
        y += 60
    QR_DIR.mkdir(exist_ok=True)
    bild.save(QR_DIR / f"{projekt['id']}.png")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("id", nargs="?", help="Kurzname = Ordner und Adresse, z. B. sportkurswahl")
    p.add_argument("datei", nargs="?", help="HTML-Datei, die veröffentlicht wird")
    p.add_argument("--titel")
    p.add_argument("--untertitel")
    p.add_argument("--fach")
    p.add_argument("--art", help="z. B. Test, Selbstlerneinheit, Infoseite")
    p.add_argument("--status", choices=["aktiv", "archiviert"])
    p.add_argument("--nur-qr", action="store_true")
    a = p.parse_args()
    daten = laden()

    if not a.nur_qr:
        if not a.id or not re.fullmatch(r"[a-z0-9][a-z0-9-]*", a.id) or a.id in RESERVIERT:
            p.error("id: nur Kleinbuchstaben, Ziffern und Bindestriche, nicht qr/tools/assets")
        eintrag = next((e for e in daten["projekte"] if e["id"] == a.id), None)
        if eintrag is None:
            if not (a.datei and a.titel and a.fach):
                p.error("neues Projekt braucht datei, --titel und --fach")
            eintrag = {"id": a.id, "status": "aktiv"}
            daten["projekte"].append(eintrag)
        if a.datei:
            ziel = ROOT / a.id
            ziel.mkdir(exist_ok=True)
            shutil.copyfile(a.datei, ziel / "index.html")
            eintrag["url"] = f"{daten['basis']}/{a.id}/"
            eintrag["datum"] = datetime.date.today().isoformat()
        for feld in ("titel", "untertitel", "fach", "art", "status"):
            wert = getattr(a, feld)
            if wert is not None:
                eintrag[feld] = wert
        speichern(daten)

    for e in daten["projekte"]:
        qr_png(e)
    print(f"{len(daten['projekte'])} Projekte, QR-Codes in {QR_DIR.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
