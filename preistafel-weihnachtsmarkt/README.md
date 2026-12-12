# Preistafel „Winterzauber“

- `Preistafel_Winterzauber_A4.pdf` – Druckvorlage A4 (210 × 297 mm), randlos, Schriften eingebettet, Text als Vektor
- `Preistafel_Winterzauber_A4_300dpi.png` – Bilddatei 2480 × 3508 px (A4 @ 300 dpi)

## Preise oder Texte ändern

1. In `quelle/preistafel.html` den Text bzw. Preis anpassen.
2. Neu erzeugen (Node.js + Playwright): `node quelle/final.js preistafel-weihnachtsmarkt`
   – schreibt das PDF und `raw.png` (auf 2480 × 3508 px zuschneiden).

Schriften: Cormorant Garamond und Jost (SIL Open Font License, siehe `quelle/fonts`).
Farben: #1F3A2E (Hintergrund), #F4EDE0 (Text), #C9A45C (Akzent).
