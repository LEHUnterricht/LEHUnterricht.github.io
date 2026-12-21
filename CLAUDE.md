# Arbeitsregeln für dieses Repository

Portal für Unterrichtsmaterialien von Andreas (GitHub LEHUnterricht). Ablauf "veröffentliche X als <id>":

1. `python3 tools/veroeffentlichen.py <id> <datei.html> --titel … --fach … --art …` (Abhängigkeiten: `pip install qrcode pillow`).
2. `<id>`: kurz, Kleinbuchstaben, Bindestriche; bei neuer Version dieselbe `<id>` verwenden, damit Link und QR-Code gleich bleiben.
3. Committen und direkt nach `main` pushen, ohne PR (Andreas' Entscheidung vom 21.12.2026). GitHub Pages ist nach ein bis zwei Minuten aktuell. Nur auf ausdrücklichen Auftrag veröffentlichen.
4. Andreas Link `https://lehunterricht.github.io/<id>/` und `qr/<id>.png` zurückgeben.

Regeln:
- Nichts in `LEHUnterricht/LEHGeschichte` verschieben oder löschen; dortige Links sind bei Schülern im Umlauf.
- Keine Schülerdaten, keine Kurslisten (Repository ist öffentlich).
- Portal-Design: keine Emojis, iPad/Safari zuerst, Touch-Ziele ≥ 44 px.
