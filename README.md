# Proiecte Finale — Inteligență Artificială (Orange Data Mining)

Acest repository conține proiectele realizate pentru disciplina de Inteligență Artificială / Mineritul Datelor, ambele dezvoltate în **Orange Data Mining**.

## 📁 Structura

```
├── Boli/                        ← Proiectul VECHI
└── Proiect_Absente_Scolare/     ← Proiectul NOU
```

## 📖 Povestea proiectelor

Am început cu un proiect despre **predicția bolilor de inimă** (`Boli/`). Pe parcurs am decis să abordăm o problemă mai actuală și direct aplicabilă — **absenteismul școlar** — așa că am dezvoltat un al doilea proiect (`Proiect_Absente_Scolare/`), o abordare nouă, orientată pe o problemă reală din administrația școlară.

Ambele proiecte sunt complete și le-am păstrat împreună pentru a putea fi comparate.

---

## 🫀 Boli/ — Proiectul vechi

**Predicția bolilor de inimă** pe baza unor date medicale tabulare.

- Fluxul de lucru Orange: `predicție_boli_inima.ows`
- Articol, prezentare și discurs în format Word/PowerPoint
- Setul de date și scriptul de generare incluse

## 🏫 Proiect_Absente_Scolare/ — Proiectul nou

**Analiza absențelor școlare și predicția riscului de scădere a notei la purtare.**

- Ținta: `risc_purtare` (Da/Nu) — regulă legală: 20 absențe nemotivate/an sau 20% pe disciplină
- 360 elevi, 15 variabile (absențe, scutiri, cereri părinți, context clasă)
- 4 modele comparate (Regresie logistică, kNN, Random Forest, MLP) cu validare încrucișată 5-fold
- Date introduse manual prin `date_de_introdus.xlsx` → `actualizeaza_date.py` → `absente_scoala.csv`
- Fluxul Orange: `fluxuri_orange/ABSENTE_SCOLARE.ows`
- Articol, prezentare, discurs + figuri generate din date

## Autor

Petrescu Cristian — anul 3, Danubius, Informatică
