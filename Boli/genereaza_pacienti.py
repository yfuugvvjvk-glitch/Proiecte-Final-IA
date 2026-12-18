# ================================================================
# GENEREAZĂ PACIENȚI PENTRU PROIECT
# ================================================================
# MODIFICĂ DOAR ACESTE 3 VALORI:

TOTAL_PACIENTI = 303        # câți pacienți vrei total (ex: 300, 500, 800)
PACIENTI_BOLNAVI = 160      # câți dintre ei să fie bolnavi cardiac
PACIENTI_SANATOSI = 143     # câți să fie sănătoși (trebuie să fie TOTAL - BOLNAVI)

# ================================================================
# NU MODIFICA NIMIC DE AICI ÎN JOS
# ================================================================

# ── CE ÎNSEAMNĂ FIECARE COLOANĂ ──────────────────────────────
#
#  age      = Vârsta pacientului în ani
#             Valori normale: 29 - 77
#             La bolnavi: de obicei mai mare (medie ~56)
#             La sănătoși: de obicei mai mică (medie ~52)
#
#  sex      = Sexul pacientului
#             1 = bărbat   |   0 = femeie
#             Bărbații sunt mai predispuși la boli cardiace
#
#  cp       = Tipul durerii toracice (chest pain)
#             0 = asimptomatică (fără durere) ← paradoxal cel mai periculos!
#             1 = durere atipică
#             2 = durere neangioasă
#             3 = angină tipică
#
#  trestbps = Tensiunea arterială de repaus (blood pressure)
#             Unitate: mmHg
#             Normal: ~120 mmHg
#             La bolnavi: de obicei mai mare (~135-145)
#
#  chol     = Colesterol seric (cholesterol)
#             Unitate: mg/dl
#             Normal: sub 200 mg/dl
#             La bolnavi: de obicei mai mare (~250-280)
#
#  fbs      = Glicemia à jeun (fasting blood sugar)
#             1 = glucoza > 120 mg/dl (semn de diabet)
#             0 = glucoza normală
#
#  restecg  = Electrocardiogramă de repaus (ECG)
#             0 = normal
#             1 = anomalie a undei ST-T
#             2 = hipertrofie ventriculară stângă
#
#  thalach  = Frecvența cardiacă maximă la efort (max heart rate)
#             Unitate: bătăi pe minut
#             La sănătoși: mai mare (~158-170 bpm)
#             La bolnavi: mai mică (~130-145 bpm)
#             Formulă: 220 - vârstă = maxim teoretic
#
#  exang    = Angină indusă de efort (exercise angina)
#             1 = da (durere toracică la efort = semn rău)
#             0 = nu
#
#  oldpeak  = Depresia segmentului ST pe ECG față de repaus
#             Valori: 0.0 - 6.0
#             Mai mare = mai grav
#             La sănătoși: aproape de 0
#             La bolnavi: de obicei > 1.0
#
#  slope    = Panta segmentului ST la efort
#             0 = descrescătoare (semn rău)
#             1 = plată
#             2 = crescătoare (semn bun)
#
#  ca       = Numărul de vase majore vizibile la fluoroscopie
#             Valori: 0, 1, 2, 3
#             Mai multe vase afectate = mai grav
#             La sănătoși: de obicei 0
#             La bolnavi: de obicei 1-3
#
#  thal     = Tipul defectului talasemic (thallium stress test)
#             1 = normal
#             2 = defect fix (zonă moartă permanentă)
#             3 = defect reversibil (zonă cu flux redus la efort)
#
#  target   = VARIABILA ȚINTĂ (ce prezice modelul)
#             0 = sănătos (fără boală cardiacă)
#             1 = bolnav cardiac
# ─────────────────────────────────────────────────────────────

import random
random.seed(42)  # pentru reproductibilitate

def pacient_bolnav():
    """Generează un pacient cu boală cardiacă — valori tipice pentru bolnavi"""
    varsta = random.randint(45, 77)
    return [
        varsta,                                    # age: vârstă mai mare
        random.choices([1, 0], weights=[70, 30])[0], # sex: mai mulți bărbați
        random.choices([0, 1, 2, 3], weights=[55, 20, 15, 10])[0],  # cp: mai ales asimptomatică
        random.randint(125, 175),                  # trestbps: tensiune mai mare
        random.randint(200, 320),                  # chol: colesterol mai mare
        random.choices([0, 1], weights=[75, 25])[0], # fbs: unii cu diabet
        random.choices([0, 1, 2], weights=[45, 40, 15])[0], # restecg: anomalii ECG
        random.randint(100, 155),                  # thalach: frecvență cardiacă mai mică
        random.choices([0, 1], weights=[45, 55])[0], # exang: mai des angină la efort
        round(random.uniform(0.5, 5.0), 1),        # oldpeak: depresie ST mai mare
        random.choices([0, 1, 2], weights=[40, 35, 25])[0], # slope: mai des descrescătoare
        random.choices([0, 1, 2, 3], weights=[25, 35, 25, 15])[0], # ca: mai multe vase afectate
        random.choices([1, 2, 3], weights=[20, 35, 45])[0], # thal: mai des defect
        1  # target = BOLNAV
    ]

def pacient_sanatos():
    """Generează un pacient sănătos — valori tipice pentru sănătoși"""
    varsta = random.randint(29, 65)
    return [
        varsta,                                    # age: vârstă mai mică
        random.choices([1, 0], weights=[60, 40])[0], # sex
        random.choices([0, 1, 2, 3], weights=[20, 25, 35, 20])[0], # cp: mai variat
        random.randint(100, 145),                  # trestbps: tensiune normală
        random.randint(150, 280),                  # chol: colesterol normal/ușor crescut
        random.choices([0, 1], weights=[90, 10])[0], # fbs: rar diabet
        random.choices([0, 1, 2], weights=[60, 30, 10])[0], # restecg: mai normal
        random.randint(140, 195),                  # thalach: frecvență cardiacă mai mare
        random.choices([0, 1], weights=[80, 20])[0], # exang: rar angină la efort
        round(random.uniform(0.0, 2.0), 1),        # oldpeak: depresie ST mică
        random.choices([0, 1, 2], weights=[20, 25, 55])[0], # slope: mai des crescătoare
        random.choices([0, 1, 2, 3], weights=[60, 25, 10, 5])[0], # ca: mai puține vase afectate
        random.choices([1, 2, 3], weights=[55, 25, 20])[0], # thal: mai des normal
        0  # target = SĂNĂTOS
    ]

# Verificare că totalul e corect
assert PACIENTI_BOLNAVI + PACIENTI_SANATOSI == TOTAL_PACIENTI, \
    f"EROARE: {PACIENTI_BOLNAVI} + {PACIENTI_SANATOSI} = {PACIENTI_BOLNAVI+PACIENTI_SANATOSI}, nu {TOTAL_PACIENTI}!"

# Generează pacienții
date = []
for _ in range(PACIENTI_BOLNAVI):
    date.append(pacient_bolnav())
for _ in range(PACIENTI_SANATOSI):
    date.append(pacient_sanatos())

# Amestecă aleatoriu
random.shuffle(date)

# Coloane
cols = ["age","sex","cp","trestbps","chol","fbs","restecg",
        "thalach","exang","oldpeak","slope","ca","thal","target"]

# Tipuri pentru Orange
tipuri = ["continuous","discrete","discrete","continuous","continuous",
          "discrete","discrete","continuous","discrete","continuous",
          "discrete","continuous","discrete","discrete"]

# Roluri pentru Orange
roluri = ["","","","","","","","","","","","","","class"]

# Salvare .tab (format nativ Orange)
out_tab = r"C:\Users\tatar\OneDrive\Desktop\Ai\heart.tab"
with open(out_tab, "w", encoding="utf-8") as f:
    f.write("\t".join(cols) + "\n")
    f.write("\t".join(tipuri) + "\n")
    f.write("\t".join(roluri) + "\n")
    for row in date:
        f.write("\t".join(str(v) for v in row) + "\n")

# Salvare .csv (pentru referință)
out_csv = r"C:\Users\tatar\OneDrive\Desktop\Ai\heart_nou.csv"
with open(out_csv, "w", encoding="utf-8") as f:
    f.write(",".join(cols) + "\n")
    for row in date:
        f.write(",".join(str(v) for v in row) + "\n")

print("=" * 50)
print("FIȘIERE GENERATE CU SUCCES!")
print("=" * 50)
print(f"  Total pacienți:   {TOTAL_PACIENTI}")
print(f"  Bolnavi (1):      {PACIENTI_BOLNAVI} ({PACIENTI_BOLNAVI/TOTAL_PACIENTI*100:.1f}%)")
print(f"  Sănătoși (0):     {PACIENTI_SANATOSI} ({PACIENTI_SANATOSI/TOTAL_PACIENTI*100:.1f}%)")
print()
print(f"  Fișier Orange:    heart.tab")
print(f"  Fișier CSV:       heart_nou.csv")
print()
print("ACUM ÎN ORANGE:")
print("  1. Dublu-click pe nodul heart.tab")
print("  2. Apasă Reload (sau Browse → alege heart.tab)")
print("  3. Test and Score recalculează automat!")
print("=" * 50)
