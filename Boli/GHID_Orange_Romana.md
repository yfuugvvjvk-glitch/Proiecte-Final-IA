# 🍊 Ghid Orange Data Mining — în Română
## Petrescu Cristian | Informatică An III | Danubius

---

## 🔴 CE FACE ORANGE PE SCURT

Orange este un program care **învață din date** și **face predicții**.

În cazul nostru:
- **Date de intrare** = informații clinice despre 232 pacienți (vârstă, tensiune, colesterol etc.)
- **Ce prezice** = dacă pacientul este **bolnav cardiac (1)** sau **sănătos (0)**
- **Cum învață** = vede 232 de pacienți cu diagnosticul deja știut, și învață tiparul

---

## 📦 CE ESTE FIECARE NEMIȘ (WIDGET) DIN CANVAS

### 🗂️ heart.tab (File)
**Ce face:** Încarcă fișierul cu datele pacienților.
**Datele tale:** 232 rânduri = 232 pacienți. 14 coloane = 14 informații despre fiecare.

**Cum modifici datele:**
- Dublu-click pe nod → apasă butonul cu dosarul → alege alt fișier
- Poți folosi orice fișier .csv sau .tab cu date similare

---

### 🩹 Impute
**Ce face:** Tratează valorile lipsă din date.
**Exemplu:** Dacă un pacient nu are măsurată tensiunea, Impute pune automat valoarea medie.
**Setarea noastră:** Average/Most frequent
**Cum modifici:** Dublu-click → alege metoda → Apply Automatically bifat

---

### 🌲 Random Forest
**Ce face:** Construiește 100 de arbori de decizie și îi lasă să "voteze" diagnosticul.
**Analogie:** 100 de medici analizează independent același pacient → diagnosticul = ce au zis cei mai mulți.
**Setările noastre:** 100 arbori, seed=42 (reproductibil)
**Cum modifici:** Dublu-click → schimbi numărul de arbori → Apply Automatically

---

### 📈 Logistic Regression
**Ce face:** Calculează un "scor de risc" pentru fiecare pacient. Dacă scorul > 50% → bolnav.
**De ce câștigă:** Dataset mic (232) și echilibrat (50/50) → exact unde LR excelează.
**Cum modifici:** Dublu-click → schimbi C → Apply

---

### ⚗️ Test and Score
**Ce face:** Evaluează cele două modele cu 10-fold cross-validation.

**Ce înseamnă 10-fold cross-validation:**
1. Împarte cei 232 pacienți în 10 grupuri de ~23
2. La fiecare rundă: 9 grupuri = antrenament, 1 grup = test
3. Repetă de 10 ori → fiecare pacient e testat o dată
4. Rezultat = media celor 10 runde → estimare corectă

**Cum modifici:** Dublu-click → Cross validation → 10 folds → Stratified bifat

---

### 🔢 Confusion Matrix (Matricea de Confuzie)
**Ce înseamnă:**
- ✅ TN = Sănătos prezis corect ca sănătos
- ✅ TP = Bolnav prezis corect ca bolnav
- ❌ FP = Sănătos prezis greșit ca bolnav (alarmă falsă)
- ❌ FN = Bolnav prezis greșit ca sănătos ← CEL MAI PERICULOS în medicină!

**Cum modifici:** Dublu-click → selectezi modelul din dropdown

---

### 📉 ROC Analysis
**Ce face:** Grafic care arată cât de bine separă modelul bolnavii de sănătoși.
**AUC:** 1.0 = perfect, 0.5 = aleator. Noi: LR=0.998, RF=0.994 → ambele aproape perfecte!

---

### 📊 Rank (Importanța Variabilelor)
**Rezultatele noastre (ordine importanță):**
1. cp = tipul durerii toracice (cel mai important!)
2. thalach = frecvența cardiacă maximă
3. ca = numărul de vase colorate
4. oldpeak = depresia ST pe ECG
5. thal = tipul defectului talasemic

---

## 📊 CE ÎNSEAMNĂ FIECARE NUMĂR DIN TEST AND SCORE

| Coloană | Ce înseamnă |
|---------|-------------|
| AUC | Cât de bine separă modelul clasele. 0.998 = aproape perfect |
| CA | % predicții corecte. 0.967 = 96.7% pacienți clasificați corect |
| F1 | Echilibrul dintre detectarea bolnavilor și evitarea alarmelor false |
| Prec | Din cei prezisi bolnavi, câți chiar sunt bolnavi |
| Recall | Din toți bolnavii reali, câți au fost detectați. CRITIC în medicină! |
| MCC | Metrică robustă. 0.950 = excelent |

---

## 📋 REZULTATELE FINALE

| Model | AUC | Acuratețe | F1 | Concluzie |
|-------|-----|-----------|-----|-----------|
| Random Forest | 0.994 | 95.3% | 0.953 | Excelent |
| **Logistic Regression** | **0.998** | **96.7%** | **0.967** | **Câștigător ★** |

---

## 🔄 CUM SCHIMBI DATELE

1. Pregătești un fișier .csv cu aceleași coloane (age, sex, cp, ... target)
2. Dublu-click pe nodul heart.tab din canvas
3. Apasă butonul cu dosarul → alegi noul fișier
4. Verifici că "target" are Role = target
5. Test and Score recalculează automat

---

## ❓ ÎNTREBĂRI FRECVENTE

**Q: Cum știu că modelul a terminat?**
A: Nodul Test and Score nu mai scrie "Running X%" și tabelul se umple cu valori.

**Q: Orange îmi dă eroare la .ows?**
A: Apasă OK → construiești manual: File → Impute → Test and Score, cu RF și LR conectați.

**Q: Pot schimba numărul de arbori la RF?**
A: Da, dublu-click pe Random Forest → Number of trees → schimbi → Apply Automatically.

---
*Petrescu Cristian | Informatică An III | Universitatea Danubius | 2026–2027*
