# -*- coding: utf-8 -*-
"""Genereaza figurile pentru articlu: schema fluxului + 3 grafice din date.
Ruleaza cu: & "C:\\Program Files\\Orange\\python.exe" gen_figuri.py
"""
import json
import sys
from pathlib import Path

import numpy as np

BASE = Path(__file__).resolve().parent
FIG = BASE / "figuri"
FIG.mkdir(exist_ok=True)
sys.path.insert(0, r"C:\Program Files\Orange\Lib\site-packages")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

from Orange.data import Table


def schema_flux():
    fig, ax = plt.subplots(figsize=(11, 4.2))
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 4.2)
    ax.axis("off")

    def box(x, y, w, h, text, fc="#dbe9f6"):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05",
                                    fc=fc, ec="#2c5f8a", lw=1.2))
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
                fontsize=8.5)

    def arrow(x1, y1, x2, y2):
        ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2),
                                     arrowstyle="-|>", mutation_scale=14,
                                     color="#444", lw=1.4))

    y1, y2 = 2.6, 0.7
    box(0.1, y1, 1.5, 0.9, "File\nabsente_scoala.csv")
    box(2.0, y1, 1.5, 0.9, "Select Columns\ntinta: risc_purtare")
    box(3.9, y1, 1.4, 0.9, "Impute\n+ Continuize\n+ Normalize")
    box(5.7, y1, 1.6, 0.9, "Test & Score\n5-fold CV", fc="#fde9c8")
    box(7.8, y1, 1.5, 0.9, "Confusion\nMatrix", fc="#e2f0d9")

    for x1, x2 in [(1.6, 2.0), (3.5, 3.9), (5.3, 5.7), (7.3, 7.8)]:
        arrow(x1, y1 + 0.45, x2, y1 + 0.45)

    models = ["Logistic\nRegression", "kNN\n(k=5)", "Random\nForest", "MLP\n64-32"]
    for i, m in enumerate(models):
        x = 5.9 + i * 0.75
        box(x, y2, 0.65, 0.8, m, fc="#f3e2f7")
        arrow(x + 0.32, y1, x + 0.32, y2 + 0.8)
        arrow(x + 0.32, y2 + 0.4, 6.5, y2 + 0.4)
    arrow(6.5, y2 + 0.4, 6.5, y1)

    ax.set_title("Fluxul de lucru Orange — analiza absențelor școlare",
                 fontsize=11)
    fig.tight_layout()
    fig.savefig(FIG / "flux.png", dpi=150)
    plt.close(fig)
    print("flux.png")


def figuri_date():
    t = Table(str(BASE / "date" / "absente_scoala.csv"))
    cls = t.domain.class_var
    y = t.Y.astype(int)
    nemot = t.get_column_view("absente_nemotivate")[0]

    # fig1: distributia absente nemotivate pe clasa tintă
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.boxplot([nemot[y == 0], nemot[y == 1]],
               tick_labels=[cls.values[0], cls.values[1]])
    ax.set_ylabel("Absențe nemotivate (pe an)")
    ax.set_title("Absențe nemotivate în funcție de riscul la purtare")
    fig.tight_layout()
    fig.savefig(FIG / "fig1_distributie.png", dpi=150)
    plt.close(fig)

    # fig2: confuzie cel mai bun model
    M = json.load(open(BASE / "metrici.json", encoding="utf-8"))
    best = max(M, key=lambda k: M[k]["ca"])
    cm = np.array(M[best]["cm"])
    fig, ax = plt.subplots(figsize=(5, 4))
    im = ax.imshow(cm, cmap="Blues")
    ax.set_xticks([0, 1], [cls.values[0], cls.values[1]])
    ax.set_yticks([0, 1], [cls.values[0], cls.values[1]])
    ax.set_xlabel("Predis")
    ax.set_ylabel("Real")
    ax.set_title(f"Matricea de confuzie — {best}")
    for i in range(2):
        for j in range(2):
            ax.text(j, i, cm[i, j], ha="center", va="center", fontsize=12)
    fig.colorbar(im)
    fig.tight_layout()
    fig.savefig(FIG / "fig2_confuzie.png", dpi=150)
    plt.close(fig)
    print("fig1, fig2")

    # fig3: importanta trasaturilor — RandomForest antrenat pe tot setul
    from Orange.classification import RandomForestLearner
    model = RandomForestLearner(n_estimators=300, random_state=42)(t)
    est = getattr(model, "skl_model", model)
    fi = getattr(est, "feature_importances_", None)
    if fi is not None:
        names = [a.name for a in model.domain.attributes]
        order = np.argsort(fi)[::-1][:10]
        fig, ax = plt.subplots(figsize=(8, 4))
        ax.barh([names[i] for i in order][::-1], fi[order][::-1], color="#4C78A8")
        ax.set_title("Importanța trăsăturilor (Random Forest)")
        fig.tight_layout()
        fig.savefig(FIG / "fig3_importanta.png", dpi=150)
        plt.close(fig)
        print("fig3")
    else:
        print("fig3: feature_importances indisponibil")


def figuri_extra():
    t = Table(str(BASE / "date" / "absente_scoala.csv"))
    cls = t.domain.class_var
    y = t.Y.astype(int)
    stats = {}

    def col(name):
        return np.asarray(t.get_column(name))

    # statistici descriptive pentru text
    stats["n"] = len(t)
    stats["da"] = int((y == 1).sum())
    stats["nu"] = int((y == 0).sum())
    for nume in ["absente_motivate", "absente_nemotivate",
                 "absente_nemotivate_disciplina", "scutiri", "cereri_parinti",
                 "nota_purtare", "rata_nemotivate_total",
                 "rata_nemotivate_disciplina", "ore_planificate"]:
        v = col(nume)
        stats[nume] = {"medie": round(float(np.mean(v)), 2),
                       "median": round(float(np.median(v)), 2),
                       "min": float(np.min(v)), "max": float(np.max(v))}
    # medii pe clasa tinta
    for i, v in enumerate(cls.values):
        mask = y == i
        stats[f"{v}_n"] = int(mask.sum())
        stats[f"{v}_nemot"] = round(float(np.mean(col("absente_nemotivate")[mask])), 1)
        stats[f"{v}_mot"] = round(float(np.mean(col("absente_motivate")[mask])), 1)
        stats[f"{v}_purtare"] = round(float(np.mean(col("nota_purtare")[mask])), 2)
    # prag legal: cate elevi au >=20 abs nemotivate
    stats["peste_20"] = int((col("absente_nemotivate") >= 20).sum())
    stats["peste_20_si_Da"] = int(((col("absente_nemotivate") >= 20) & (y == 1)).sum())
    stats["sub_20_si_Da"] = int(((col("absente_nemotivate") < 20) & (y == 1)).sum())
    # pe nivel invatamant
    nivel = np.array([v.name for v in t.domain["nivel"].compute_value(t)]
                     if False else [str(x) for x in t.get_column("nivel")])
    # get_column intoarce valori numerice pt discrete -> folosim repr
    import Orange.data
    vals = t.get_column_view("nivel")[0]
    niv_names = list(t.domain["nivel"].values)
    niv_lab = np.array([niv_names[int(i)] for i in vals])
    for nv in set(niv_lab):
        mask = niv_lab == nv
        stats[f"nivel_{nv}"] = {
            "n": int(mask.sum()),
            "da_pct": round(float((y[mask] == 1).mean() * 100), 1),
            "nemot_medie": round(float(np.mean(col("absente_nemotivate")[mask])), 1),
        }
    (BASE / "stats.json").write_text(
        json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")
    print("stats.json")

    # fig4: pondere Da/Nu
    fig, ax = plt.subplots(figsize=(5, 4))
    counts = [int((y == 0).sum()), int((y == 1).sum())]
    ax.pie(counts, labels=[f"{cls.values[0]} ({counts[0]})",
                           f"{cls.values[1]} ({counts[1]})"],
           autopct="%.1f%%", colors=["#7fb3d5", "#e07b54"], startangle=90)
    ax.set_title("Distribuția țintei risc_purtare")
    fig.tight_layout()
    fig.savefig(FIG / "fig4_pondere.png", dpi=150)
    plt.close(fig)

    # fig5: nota la purtare pe clase
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.hist(col("nota_purtare")[y == 0], bins=range(1, 12), alpha=0.65,
            label=cls.values[0], color="#7fb3d5")
    ax.hist(col("nota_purtare")[y == 1], bins=range(1, 12), alpha=0.65,
            label=cls.values[1], color="#e07b54")
    ax.set_xlabel("Nota la purtare")
    ax.set_ylabel("Număr de elevi")
    ax.set_title("Nota la purtare în funcție de risc")
    ax.legend()
    fig.tight_layout()
    fig.savefig(FIG / "fig5_purtare.png", dpi=150)
    plt.close(fig)

    # fig6: medii absente nemotivate pe nivel
    nivele = sorted(set(niv_lab))
    means = [float(np.mean(col("absente_nemotivate")[niv_lab == nv])) for nv in nivele]
    das = [float((y[niv_lab == nv] == 1).mean() * 100) for nv in nivele]
    fig, ax1 = plt.subplots(figsize=(6.5, 4))
    ax1.bar(nivele, means, color="#4C78A8", alpha=0.8)
    ax1.set_ylabel("Absențe nemotivate (medie)", color="#4C78A8")
    ax2 = ax1.twinx()
    ax2.plot(nivele, das, "o-", color="#e07b54", lw=2)
    ax2.set_ylabel("% cu risc Da", color="#e07b54")
    ax1.set_title("Absențe nemotivate și risc pe nivel de învățământ")
    fig.tight_layout()
    fig.savefig(FIG / "fig6_nivel.png", dpi=150)
    plt.close(fig)

    # fig7: scatter absențe motivate vs nemotivate, colorat pe clasa
    fig, ax = plt.subplots(figsize=(6.5, 4.5))
    colors = ["#e07b54" if yy == 1 else "#7fb3d5" for yy in y]
    ax.scatter(col("absente_motivate"), col("absente_nemotivate"),
               c=colors, s=14, alpha=0.55)
    ax.axvline(20, color="#333", ls="--", lw=1, alpha=0.6)
    ax.set_xlabel("Absențe motivate")
    ax.set_ylabel("Absențe nemotivate")
    ax.set_title("Absențe motivate vs nemotivate (portocaliu = risc Da)")
    fig.tight_layout()
    fig.savefig(FIG / "fig7_scatter.png", dpi=150)
    plt.close(fig)
    print("fig4-fig7")


if __name__ == "__main__":
    schema_flux()
    figuri_date()
    figuri_extra()
