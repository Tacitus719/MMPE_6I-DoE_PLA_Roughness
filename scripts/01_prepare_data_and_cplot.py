#!/usr/bin/env python3
"""
Etapa 1 (Úvod + Bod 1): Extrakcia čistých dát PLA+ (closed) z datasetu FDM 3D tlače,
kódovanie faktorov na <-1, +1> a vygenerovanie CPLOT-u (priemerné odozvy v bodoch 2^3).

Zdroj dát:
Aktepe, E., & Ergün, U. (2026). FDM 3D Printing Dataset: Printer Type, Materials,
Process Parameters, and Tensile, Hardness and Roughness Test Results.
Mendeley Data, V2, DOI: 10.17632/zd6td6svd6.2 (Micromachines, 2026).
"""

import os
import csv
import zipfile
import xml.etree.ElementTree as ET
from collections import defaultdict
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
XLSX_PATH = os.path.join(os.path.dirname(BASE_DIR), "Dataset", "3d printing parametres dataset.xlsx")
DATA_DIR = os.path.join(BASE_DIR, "data")
GRAF_DIR = os.path.join(BASE_DIR, "grafy")


def read_xlsx(path: str):
    ns = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    with zipfile.ZipFile(path) as zf:
        sst = [
            "".join(t.text or "" for t in si.findall(".//s:t", ns))
            for si in ET.fromstring(zf.read("xl/sharedStrings.xml")).findall("s:si", ns)
        ]
        rows = []
        for r in ET.fromstring(zf.read("xl/worksheets/sheet1.xml")).findall(".//s:sheetData/s:row", ns):
            rv = {}
            for c in r.findall("s:c", ns):
                col = 0
                for ch in "".join(ch for ch in c.attrib["r"] if ch.isalpha()):
                    col = col * 26 + (ord(ch) - ord("A") + 1)
                v_el = c.find("s:v", ns)
                if v_el is None:
                    val = None
                elif c.attrib.get("t") == "s":
                    val = sst[int(v_el.text)]
                else:
                    try:
                        val = float(v_el.text)
                    except ValueError:
                        val = v_el.text
                rv[col - 1] = val
            if rv:
                rows.append([rv.get(i) for i in range(max(rv) + 1)])
    return rows


def main():
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(GRAF_DIR, exist_ok=True)

    rows = read_xlsx(XLSX_PATH)[1:]
    pla_closed = [
        r for r in rows
        if str(r[1]).strip().lower() == "closed" and str(r[2]).strip() == "PLA+"
    ]

    records = []
    for r in pla_closed:
        lt, inf, spd = float(r[3]), float(r[4]), float(r[6])
        t1 = round((lt - 0.2) / 0.1, 4)
        t2 = round((inf - 50.0) / 30.0, 4)
        t3 = round((spd - 50.0) / 20.0, 4)
        records.append({
            "Sample_No": int(r[0]),
            "Infill_Pattern": str(r[5]).strip(),
            "x1_LT_mm": lt,
            "x2_Infill_pct": inf,
            "x3_Speed_mms": spd,
            "t1": t1,
            "t2": t2,
            "t3": t3,
            "y_Ra_um": float(r[7]),
        })

    fact = [x for x in records if abs(x["t1"]) == 1 and abs(x["t2"]) == 1 and abs(x["t3"]) == 1]
    cent = [x for x in records if x["t1"] == 0 and x["t2"] == 0 and x["t3"] == 0]
    ctrl = [
        x for x in records
        if not (abs(x["t1"]) == 1 and abs(x["t2"]) == 1 and abs(x["t3"]) == 1)
        and not (x["t1"] == 0 and x["t2"] == 0 and x["t3"] == 0)
    ]

    # Štandardné Yatesovo poradie: t1 najrýchlejšie, t2 stredne, t3 najpomalšie
    fact.sort(key=lambda x: (x["t3"], x["t2"], x["t1"], x["Sample_No"]))
    cent.sort(key=lambda x: x["Sample_No"])
    ctrl.sort(key=lambda x: (x["t3"], x["t2"], x["t1"], x["Sample_No"]))

    fields = ["Sample_No", "Infill_Pattern", "x1_LT_mm", "x2_Infill_pct", "x3_Speed_mms", "t1", "t2", "t3", "y_Ra_um"]
    for fname, subset in [
        ("01_faktory_2na3_64.csv", fact),
        ("02_centrove_body_7.csv", cent),
        ("03_kontrolne_merania_142.csv", ctrl),
    ]:
        with open(os.path.join(DATA_DIR, fname), "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fields, delimiter=";")
            w.writeheader()
            w.writerows(subset)

    print(f"Uložené súbory: fakt={len(fact)}, cent={len(cent)}, ctrl={len(ctrl)}, spolu={len(records)}")

    yates_order = [
        ("(1)", -1, -1, -1),
        ("a",    1, -1, -1),
        ("b",   -1,  1, -1),
        ("ab",   1,  1, -1),
        ("c",   -1, -1,  1),
        ("ac",   1, -1,  1),
        ("bc",  -1,  1,  1),
        ("abc",  1,  1,  1),
    ]

    print("\nYatesov prehľad 8 rohov + centrový bod:")
    means = {}
    for lbl, t1, t2, t3 in yates_order:
        vals = [x["y_Ra_um"] for x in fact if x["t1"] == t1 and x["t2"] == t2 and x["t3"] == t3]
        means[(t1, t2, t3)] = float(np.mean(vals))
        print(
            f"  {lbl:4s} ({t1:+d},{t2:+d},{t3:+d}) | n={len(vals)} | "
            f"mean={np.mean(vals):.4f} | sd={np.std(vals, ddof=1):.4f} | "
            f"min={min(vals):.3f} | max={max(vals):.3f}"
        )

    cvals = [x["y_Ra_um"] for x in cent]
    cmean = float(np.mean(cvals))
    fmean = float(np.mean([x["y_Ra_um"] for x in fact]))
    print(
        f"  CP   ( 0, 0, 0) | n={len(cvals)} | "
        f"mean={cmean:.4f} | sd={np.std(cvals, ddof=1):.4f} | "
        f"min={min(cvals):.3f} | max={max(cvals):.3f}"
    )
    print(f"  Celkový priemer 64 rohových meraní = {fmean:.4f} μm")

    ctrl_pts = defaultdict(list)
    for x in ctrl:
        ctrl_pts[(x["t1"], x["t2"], x["t3"])].append(x["y_Ra_um"])
    print(f"  Kontrolné body: {len(ctrl_pts)} unikátnych vnútorných kombinácií, spolu {len(ctrl)} meraní")

    # CPLOT (3D kocka bez prekryvov)
    fig = plt.figure(figsize=(10.0, 7.2))
    ax = fig.add_subplot(111, projection="3d")

    edges = [
        ((-1, -1, -1), (1, -1, -1)), ((-1, 1, -1), (1, 1, -1)),
        ((-1, -1,  1), (1, -1,  1)), ((-1, 1,  1), (1, 1,  1)),
        ((-1, -1, -1), (-1, 1, -1)), ((1, -1, -1), (1, 1, -1)),
        ((-1, -1,  1), (-1, 1,  1)), ((1, -1,  1), (1, 1,  1)),
        ((-1, -1, -1), (-1, -1, 1)), ((1, -1, -1), (1, -1, 1)),
        ((-1,  1, -1), (-1,  1, 1)), ((1,  1, -1), (1,  1, 1)),
    ]
    for p1, p2 in edges:
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], [p1[2], p2[2]], color="#555555", lw=1.4, alpha=0.8)

    xs, ys, zs, cs = [], [], [], []
    for lbl, t1, t2, t3 in yates_order:
        xs.append(t1); ys.append(t2); zs.append(t3); cs.append(means[(t1, t2, t3)])

    sc = ax.scatter(xs, ys, zs, c=cs, cmap="viridis", s=200, edgecolors="black", linewidths=1.2, zorder=5)
    ax.scatter([0], [0], [0], color="#d62728", marker="D", s=180, edgecolors="black", linewidths=1.2,
               zorder=6, label="Centrový bod (0; 0; 0)")

    offsets = {
        (-1, -1, -1): (-0.42, -0.30, -0.18),
        ( 1, -1, -1): ( 0.14, -0.35, -0.22),
        (-1,  1, -1): (-0.42,  0.18, -0.22),
        ( 1,  1, -1): ( 0.14,  0.22, -0.28),
        (-1, -1,  1): (-0.42, -0.28,  0.18),
        ( 1, -1,  1): ( 0.14, -0.30,  0.22),
        (-1,  1,  1): (-0.42,  0.18,  0.20),
        ( 1,  1,  1): ( 0.14,  0.20,  0.22),
    }
    for lbl, t1, t2, t3 in yates_order:
        dx, dy, dz = offsets[(t1, t2, t3)]
        val = means[(t1, t2, t3)]
        ax.text(
            t1 + dx, t2 + dy, t3 + dz, f"{lbl}: {val:.3f} μm",
            fontsize=9.2, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#333333", alpha=0.93),
        )

    ax.text(
        -0.18, 0.25, -0.02, f"CP (n=7): {cmean:.3f} μm",
        fontsize=9.2, fontweight="bold", color="#b00000",
        bbox=dict(boxstyle="round,pad=0.25", fc="#fff2f2", ec="#d62728", alpha=0.96),
    )

    ax.set_xticks([-1, 0, 1]); ax.set_xticklabels(["0,1 (-1)", "0,2 (0)", "0,3 (+1)"])
    ax.set_yticks([-1, 0, 1]); ax.set_yticklabels(["20% (-1)", "50% (0)", "80% (+1)"])
    ax.set_zticks([-1, 0, 1]); ax.set_zticklabels(["30 (-1)", "50 (0)", "70 (+1)"])
    ax.set_xlabel("x₁: Výška vrstvy LT (mm)", labelpad=12, fontweight="bold")
    ax.set_ylabel("x₂: Hustota výplne Infill (%)", labelpad=12, fontweight="bold")
    ax.set_zlabel("x₃: Rýchlosť tlače Speed (mm/s)", labelpad=12, fontweight="bold")
    ax.set_title(
        "CPLOT (Bod 1): Priemerná drsnosť povrchu Ra (μm)\n"
        "v bodoch plánu 2³ (n = 8 na roh) a v centrovom bode (n = 7)",
        pad=14, fontweight="bold",
    )
    ax.set_xlim(-1.55, 1.60); ax.set_ylim(-1.55, 1.60); ax.set_zlim(-1.45, 1.45)
    ax.view_init(elev=16, azim=-72)
    cbar = fig.colorbar(sc, ax=ax, shrink=0.58, pad=0.12)
    cbar.set_label("Priemerná drsnosť Ra (μm)")
    ax.legend(loc="upper left")
    fig.subplots_adjust(left=0.04, right=0.90, bottom=0.06, top=0.88)
    out_png = os.path.join(GRAF_DIR, "01_cplot.png")
    fig.savefig(out_png, dpi=300)
    plt.close(fig)
    print("CPLOT uložený:", out_png)


if __name__ == "__main__":
    main()
