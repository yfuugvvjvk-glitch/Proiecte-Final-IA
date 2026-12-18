"""Citește DATE_UTILIZATOR.xlsx și rescrie CSV-ul folosit de Orange."""
import sys
from pathlib import Path

from openpyxl import load_workbook

sys.path.insert(0, str(Path(__file__).resolve().parent))
from genereaza_date import RAW_COLS, ALL_COLS, calculeaza, scrie_csv  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
XLSX = ROOT / "date" / "date_de_introdus.xlsx"
CSV = ROOT / "date" / "absente_scoala.csv"

wb = load_workbook(XLSX, data_only=True)
ws = wb["Date elevation"]
header = [c.value for c in ws[1]]
if header != RAW_COLS:
    raise SystemExit(f"Eroare: antetele din Excel nu corespund. Așteptat: {RAW_COLS}")

rows = []
for values in ws.iter_rows(min_row=2, values_only=True):
    if values[0] in (None, ""):
        continue
    r = dict(zip(RAW_COLS, values))
    for k in RAW_COLS:
        if k in ("id_elev", "clasa", "nivel"):
            r[k] = str(r[k]).strip()
        elif r[k] is None:
            r[k] = 0
    rows.append(calculeaza(r))

if not rows:
    raise SystemExit("Eroare: nu există rânduri de elevi în fișierul Excel.")

scrie_csv(rows, CSV)
da = sum(1 for r in rows if r["risc_purtare"] == "Da")
print(f"Actualizat: {len(rows)} elevi -> {CSV.name}")
print(f"Cu risc de scădere: {da}; fără risc: {len(rows)-da}")
