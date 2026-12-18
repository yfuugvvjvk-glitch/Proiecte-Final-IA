# PROIECT FINAL AI — Predicția Bolilor de Inimă
## Petrescu Cristian | Informatică An III | Universitatea Danubius | 2025–2026

---

## 📁 FIȘIERELE DIN ACEST FOLDER

| Fișier | Ce este | Ce faci cu el |
|--------|---------|----------------|
| `Articol_Petrescu_Cristian.docx` | Articolul complet (7 secțiuni, tabele, bibliografie) | Deschizi în Word, printezi sau salvezi ca PDF |
| `Prezentare_Petrescu_Cristian.pptx` | Prezentarea cu 7 slide-uri | Deschizi în PowerPoint pentru susținere |
| `predicție_boli_inima.ows` | Fluxul de lucru Orange | Deschizi în Orange Data Mining |
| `heart.tab` | Setul de date (232 pacienți) | Folosit automat de Orange |

---

## 🍊 CUM DESCHIZI ȘI FOLOSEȘTI ORANGE

### Pasul 1 — Deschide Orange
Caută Orange Data Mining în Start și deschide-l.

### Pasul 2 — Deschide fluxul
File → Open → navighează la acest folder → deschide `predicție_boli_inima.ows`

### Pasul 3 — Verifică datele
Dublu-click pe nodul **heart.csv** din canvas:
- Dacă nu arată 232 instances: apasă butonul cu dosarul → alege `heart.tab` din acest folder
- Trebuie să scrie: `232 instances, 13 features, Classification`

### Pasul 4 — Setează variabila țintă (dacă e nevoie)
Scroll jos în lista de coloane → găsești `target` → click pe celula Role → alege **target** → Apply

### Pasul 5 — Rulează evaluarea
Dublu-click pe **Test and Score** → selectează **Cross validation** → 10 folds → Stratified bifat
→ Aștepți ~10 secunde → apare tabelul cu rezultate

### Pasul 6 — Fă screenshot-urile
- **Test and Score** → tabelul cu AUC, CA, F1
- **Confusion Matrix** → matricea de confuzie
- **ROC Analysis** → curba ROC
- **Rank** → importanța variabilelor

---

## 📊 REZULTATELE REALE (obținute din Orange)

| Model | AUC | Acuratețe | F1 | MCC |
|-------|-----|-----------|-----|-----|
| Random Forest | 0.994 | 95.3% | 0.953 | 0.930 |
| **Logistic Regression ★** | **0.998** | **96.7%** | **0.967** | **0.950** |

**Câștigător: Logistic Regression** — dataset mic (232 obs.), echilibrat, relații liniare.

---

## ❓ CE CALCULEAZĂ FIECARE COMPONENTĂ ORANGE

| Componentă Orange | Ce face |
|-------------------|---------|
| **File** | Încarcă fișierul cu date (heart.tab) |
| **Impute** | Înlocuiește valorile lipsă cu media/frecvența cea mai comună |
| **Random Forest** | Antrenează modelul cu 100 de arbori de decizie |
| **Logistic Regression** | Antrenează modelul liniar de clasificare |
| **Test and Score** | Evaluează ambele modele cu 10-fold CV și calculează AUC, CA, F1 |
| **Confusion Matrix** | Arată câți pacienți au fost clasificați corect/greșit |
| **ROC Analysis** | Grafic care arată cât de bine separă modelul clasele |
| **Rank** | Arată care variabile contribuie cel mai mult la predicție |

---

## 📖 EXPLICAȚIA METRICILOR

- **AUC** (Area Under Curve) — cât de bine separă modelul bolnavii de sănătoși. 1.0 = perfect.
- **CA** (Classification Accuracy) — ce % din pacienți sunt clasificați corect.
- **F1-Score** — echilibrul dintre a nu rata bolnavi și a nu genera alarme false.
- **Precizie** — din cei prezisi bolnavi, câți chiar sunt bolnavi.
- **Recall** — din toți bolnavii reali, câți au fost detectați (cel mai important în medicină!).
- **MCC** — coeficient Matthews, robust la clase dezechilibrate.

---

## 🔄 10-FOLD CROSS-VALIDATION — CE ÎNSEAMNĂ

Datele (232 pacienți) sunt împărțite în 10 grupuri egale de ~23 pacienți.
La fiecare rundă: 9 grupuri = antrenament, 1 grup = test.
Procesul se repetă de 10 ori → fiecare pacient e testat o dată.
Rezultatul final = media celor 10 runde → estimare corectă, fără overfitting.

---

## 📋 CE PREDAI

1. `Articol_Petrescu_Cristian.docx` — articolul (max 10 pagini)
2. `Prezentare_Petrescu_Cristian.pptx` — prezentarea PPT
3. `predicție_boli_inima.ows` — fluxul Orange
4. `heart.tab` — setul de date

---

*Universitatea Danubius | Informatică An III | 2025–2026*
