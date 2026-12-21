# LEHUnterricht.github.io

Portal für veröffentlichte Unterrichtsmaterialien: https://lehunterricht.github.io/

## Aufbau
- `index.html` – Portal (Kacheln, Filter nach Fach, Suche, Archiv, QR-Code je Projekt)
- `projekte.json` – Übersichtsdatei, aus der das Portal entsteht
- `<id>/index.html` – ein Ordner pro Projekt, Adresse `https://lehunterricht.github.io/<id>/`
- `qr/<id>.png` – QR-Code mit Titel, druck- und beamertauglich
- `tools/veroeffentlichen.py` – Projekt anlegen oder aktualisieren, QR-Codes erzeugen

Ältere Materialien liegen weiter in `LEHUnterricht/LEHGeschichte` und sind hier nur verlinkt. Deren Links bleiben unverändert.

## Veröffentlichen
```
pip install qrcode pillow
python3 tools/veroeffentlichen.py <id> <datei.html> --titel "…" --fach Sport --art Test
python3 tools/veroeffentlichen.py <id> --status archiviert   # aus dem Portal ausblenden, Link bleibt
```
Eine neue Version mit derselben `<id>` behält Link und QR-Code.

Hinweis: Das Repository ist öffentlich. Alles hier, auch der Quelltext von Tests, ist einsehbar. Keine Schülerdaten ablegen.
