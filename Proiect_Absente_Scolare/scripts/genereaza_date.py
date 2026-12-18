"""Generează datele demonstrative și fișierul XLSX editabil pentru proiectul
„Analiza absențelor școlare și a riscului de scădere a purtării”.

Regula implementată (Statutul Elevului, art. 28, Ordin 5.707/2024):
- la fiecare 20 de absențe nemotivate pe an școlar, sau
- la 20% absențe nemotivate la o disciplină,
se scade câte un punct / treaptă de calificativ.
"""
import csv
import os
import random
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "date"
DATA.mkdir(parents=True, exist_ok=True)

RAW_COLS = [
    "id_elev", "clasa", "nivel", "nr_elevi_clasa", "nr_clase_scoala",
    "nr_elevi_scoala", "scutiri", "cereri_parinti", "absente_motivate",
    "absente_nemotivate", "ore_planificate", "absente_nemotivate_disciplina",
    "ore_disciplina", "purtare_initiala",
]
DERIVED_COLS = [
    "rata_nemotivate_total", "rata_nemotivate_disciplina",
    "puncte_scadere", "nota_purtare", "risc_purtare",
]
ALL_COLS = RAW_COLS + DERIVED_COLS


def calculeaza(r):
    ore = max(int(r["ore_planificate"]), 1)
    ore_disc = max(int(r["ore_disciplina"]), 1)
    nem = max(int(r["absente_nemotivate"]), 0)
    nem_disc = max(int(r["absente_nemotivate_disciplina"]), 0)
    r["rata_nemotivate_total"] = round(nem / ore, 4)
    r["rata_nemotivate_disciplina"] = round(nem_disc / ore_disc, 4)

    # Prag legal: 20 absențe pe an OR 20% la disciplină.
    puncte_an = nem // 20
    puncte_disc = 1 if r["rata_nemotivate_disciplina"] >= 0.20 else 0
    r["puncte_scadere"] = max(puncte_an, puncte_disc)

    initial = float(r["purtare_initiala"])
    r["nota_purtare"] = round(max(1.0, initial - r["puncte_scadere"]), 2)
    r["risc_purtare"] = "Da" if r["puncte_scadere"] >= 1 else "Nu"
    return r


def date_demo():
    random.seed(20261218)
    clase = ["5A", "5B", "6A", "6B", "7A", "7B", "8A", "8B", "9A", "9B", "10A", "10B"]
    nivel_clasa = {}
    for c in clase:
        n = int(c[0])
        nivel_clasa[c] = "primar" if n <= 4 else ("gimnazial" if n <= 8 else "liceal")
    nr_elevi_scoala = sum(30 for _ in clase)
    rows = []
    idx = 1
    for clasa in clase:
        nr_clasa = random.randint(28, 32)
        for j in range(30):
            scenariu_risc = random.random() < 0.42
            nem = random.randint(22, 48) if scenariu_risc else random.randint(0, 19)
            ore = 720
            ore_disc = 72
            nem_disc = min(nem, int(round(nem * random.uniform(0.10, 0.30))))
            r = {
                "id_elev": f"E{idx:04d}",
                "clasa": clasa,
                "nivel": nivel_clasa[clasa],
                "nr_elevi_clasa": nr_clasa,
                "nr_clase_scoala": len(clase),
                "nr_elevi_scoala": nr_elevi_scoala,
                "scutiri": random.randint(0, 6),
                "cereri_parinti": random.randint(0, 8),
                "absente_motivate": random.randint(0, 24),
                "absente_nemotivate": nem,
                "ore_planificate": ore,
                "absente_nemotivate_disciplina": nem_disc,
                "ore_disciplina": ore_disc,
                "purtare_initiala": 10,
            }
            rows.append(calculeaza(r))
            idx += 1
    return rows


ANNOTATIONS = {
    "id_elev": "m#id_elev",
    "clasa": "D#clasa",
    "nivel": "D#nivel",
    "nr_elevi_clasa": "C#nr_elevi_clasa",
    "nr_clase_scoala": "C#nr_clase_scoala",
    "nr_elevi_scoala": "C#nr_elevi_scoala",
    "scutiri": "C#scutiri",
    "cereri_parinti": "C#cereri_parinti",
    "absente_motivate": "C#absente_motivate",
    "absente_nemotivate": "C#absente_nemotivate",
    "ore_planificate": "C#ore_planificate",
    "absente_nemotivate_disciplina": "C#absente_nemotivate_disciplina",
    "ore_disciplina": "C#ore_disciplina",
    "purtare_initiala": "C#purtare_initiala",
    "rata_nemotivate_total": "C#rata_nemotivate_total",
    "rata_nemotivate_disciplina": "C#rata_nemotivate_disciplina",
    "puncte_scadere": "m#puncte_scadere",
    "nota_purtare": "m#nota_purtare",
    "risc_purtare": "cD#risc_purtare",
}


def scrie_csv(rows, path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([ANNOTATIONS[c] for c in ALL_COLS])
        for r in rows:
            w.writerow([r[c] for c in ALL_COLS])


def scrie_xlsx(rows, path):
    wb = Workbook()
    ws = wb.active
    ws.title = "Date elevation"
    ws.append(RAW_COLS)
    for r in rows:
        ws.append([r[c] for c in RAW_COLS])

    header_fill = PatternFill("solid", fgColor="1F4E78")
    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF", name="Calibri", size=11)
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.freeze_panes = "A2"
    ws.row_dimensions[1].height = 30
    widths = [10, 9, 12, 16, 17, 18, 10, 16, 18, 20, 16, 28, 15, 17]
    for i, wdt in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = wdt

    dv = DataValidation(type="list", formula1='"primar,gimnazial,liceal"', allow_blank=False)
    ws.add_data_validation(dv)
    dv.add(f"C2:C{ws.max_row + 200}")

    instr = wb.create_sheet("Instrucțiuni și reguli")
    text = [
        ["PROIECT: Analiza absențelor școlare și a riscului de scădere a purtării"],
        [],
        ["1. Modifică doar valorile din foaia „Date elevation”. Nu schimba numele coloanelor."],
        ["2. După ce salvezi, rulează „ACTUALIZEAZA_DATE.bat”. Se recalculează automat:"],
        ["   rata absențelor, punctele scăzute, nota finală și eticheta „risc_purtare”."],
        ["3. Deschide „PORNESTE_PROIECTUL.exe” și apasă Apply în Test & Score."],
        [],
        ["REGULA LEGALĂ (Statutul Elevului, art. 28, Ordinul 5.707/2024):"],
        ["- La fiecare 20 de absențe nemotivate pe an școlar DIN TOTALUL ORELOR"],
        ["  sau la 20% absențe nemotivate la o disciplină/modul,"],
        ["  se scade câte un punct din media anuală la purtare (gimnazial/liceal)."],
        ["- În învățământul primar se scade treptat calificativul: Foarte bine → Bine → Suficient → Insuficient."],
        ["- NU este „30 de absențe”. Pragul este 20, respectiv 20%."],
        [],
        ["Observație: în acest model folosim echivalentul numeric al calificativului (10, 9, 8...),"],
        ["pentru a putea rula și regresia în bonusul Python."],
        [],
        ["Coloane calculate automat (nu le completa manual):"],
        ["rata_nemotivate_total, rata_nemotivate_disciplina, puncte_scadere, nota_purtare, risc_purtare"],
    ]
    for row in text:
        instr.append(row)
    instr.column_dimensions["A"].width = 115
    for row in instr.iter_rows():
        for cell in row:
            cell.font = Font(name="Calibri", size=11)
            cell.alignment = Alignment(wrap_text=True, vertical="top")

    wb.save(path)


if __name__ == "__main__":
    rows = date_demo()
    scrie_xlsx(rows, DATA / "date_de_introdus.xlsx")
    scrie_csv(rows, DATA / "absente_scoala.csv")
    da = sum(1 for r in rows if r["risc_purtare"] == "Da")
    print(f"Generat: {len(rows)} elevi, {da} cu risc de scădere, {len(rows)-da} fără risc.")
    print("Fișiere:", DATA / "date_de_introdus.xlsx", DATA / "absente_scoala.csv")
