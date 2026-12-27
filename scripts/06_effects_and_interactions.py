#!/usr/bin/env python3
"""
Etapa 6 (Body 16 a 17 zadania MMPVE_2026):
- Bod 16: Hlavné efekty faktorov (Main Effect Plots) + Pareto diagram štandardizovaných efektov
- Bod 17: Efekty dvojfaktorových interakcií (Interaction Plots)

Vstupy:
  data/01_faktory_2na3_64.csv  (64 rohových meraní 2^3 x 8)
  data/02_centrove_body_7.csv  (7 centrových meraní (0, 0, 0) ako referenčný stred)
Výstupy:
  grafy/06_hlavne_efekty.png
  grafy/06_interakcie.png
"""

import csv
from pathlib import Path
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_CORNERS = BASE_DIR / "data" / "01_faktory_2na3_64.csv"
DATA_CENTER = BASE_DIR / "data" / "02_centrove_body_7.csv"
OUT_MAIN = BASE_DIR / "grafy" / "06_hlavne_efekty.png"
OUT_INTER = BASE_DIR / "grafy" / "06_interakcie.png"


def fmt(val: float, dec: int = 4) -> str:
    """Formátovanie čísla so slovenskou desatinnou čiarkou."""
    return f"{val:.{dec}f}".replace(".", ",")


def load_csv(path: Path):
    rows = []
    with path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, delimiter=";")
        for r in reader:
            rows.append({
                "x1": float(r["x1_LT_mm"]),
                "x2": float(r["x2_Infill_pct"]),
                "x3": float(r["x3_Speed_mms"]),
                "t1": float(r["t1"]),
                "t2": float(r["t2"]),
                "t3": float(r["t3"]),
                "y": float(r["y_Ra_um"]),
            })
    return rows


def main():
    corners = load_csv(DATA_CORNERS)
    centers = load_csv(DATA_CENTER)

    t1 = np.array([r["t1"] for r in corners])
    t2 = np.array([r["t2"] for r in corners])
    t3 = np.array([r["t3"] for r in corners])
    y = np.array([r["y"] for r in corners])
    y_cp = np.array([r["y"] for r in centers])

    n = len(y)
    y_bar_F = float(np.mean(y))
    y_bar_C = float(np.mean(y_cp))

    # --- Plný model (7 členov) pre Pareto diagram a porovnanie ef = 2*b ---
    X_full = np.column_stack([
        np.ones(n), t1, t2, t3, t1 * t2, t1 * t3, t2 * t3, t1 * t2 * t3
    ])
    names_full = [
        "t₁ (LT)", "t₂ (Infill)", "t₃ (Speed)",
        "t₁·t₂ (LT×Infill)", "t₁·t₃ (LT×Speed)", "t₂·t₃ (Infill×Speed)",
        "t₁·t₂·t₃ (LT×Infill×Speed)"
    ]
    b_full, *_ = np.linalg.lstsq(X_full, y, rcond=None)
    resid_full = y - X_full @ b_full
    df_full = n - X_full.shape[1]  # 56
    se_full = np.sqrt(np.sum(resid_full ** 2) / df_full)
    se_b_full = se_full / np.sqrt(n)
    t_vals_full = np.abs(b_full[1:]) / se_b_full
    p_vals_full = 2.0 * stats.t.sf(t_vals_full, df=df_full)
    t_crit_full = float(stats.t.ppf(0.975, df=df_full))

    # --- Redukovaný model (4 členy) pre kontrolu s Etapou 2 a 5 ---
    X_red = np.column_stack([np.ones(n), t1, t2, t3, t1 * t3])
    b_red, *_ = np.linalg.lstsq(X_red, y, rcond=None)
    resid_red = y - X_red @ b_red
    df_red = n - X_red.shape[1]  # 59
    se_red = np.sqrt(np.sum(resid_red ** 2) / df_red)
    se_b_red = se_red / np.sqrt(n)
    t_crit_red = float(stats.t.ppf(0.975, df=df_red))

    print("=" * 74)
    print("ETAPA 6 — BOD 16: HLAVNÉ EFEKTY FAKTOROV (MAIN EFFECTS)")
    print("=" * 74)
    print(f"Celkový priemer rohov y_F (n={n}): {fmt(y_bar_F, 6)} μm")
    print(f"Priemer centrového bodu y_C (n={len(y_cp)}): {fmt(y_bar_C, 6)} μm\n")

    factors = [
        ("A: Výška vrstvy (LT)", "t₁", t1, ["0,1 mm\n(-1)", "0,3 mm\n(+1)"], "0,2 mm (0)", b_full[1], p_vals_full[0]),
        ("B: Hustota výplne (Infill)", "t₂", t2, ["20 %\n(-1)", "80 %\n(+1)"], "50 % (0)", b_full[2], p_vals_full[1]),
        ("C: Rýchlosť tlače (Speed)", "t₃", t3, ["30 mm/s\n(-1)", "70 mm/s\n(+1)"], "50 mm/s (0)", b_full[3], p_vals_full[2]),
    ]

    main_stats = []
    print(f"{'Faktor':<28} {'y(-1)':>10} {'y(+1)':>10} {'ef = y+ - y-':>14} {'2*b_j':>12} {'SE(y_bar)':>10}")
    print("-" * 88)
    for label, sym, t_vec, lvl_labels, cp_lbl, b_j, p_j in factors:
        y_lo = y[t_vec == -1]
        y_hi = y[t_vec == +1]
        m_lo = float(np.mean(y_lo))
        m_hi = float(np.mean(y_hi))
        se_lo = float(np.std(y_lo, ddof=1) / np.sqrt(len(y_lo)))
        se_hi = float(np.std(y_hi, ddof=1) / np.sqrt(len(y_hi)))
        ef = m_hi - m_lo
        print(f"{label:<28} {fmt(m_lo, 6):>10} {fmt(m_hi, 6):>10} {fmt(ef, 6):>14} {fmt(2*b_j, 6):>12} {fmt(se_lo, 4):>10}")
        main_stats.append({
            "label": label, "sym": sym, "lvl_labels": lvl_labels, "cp_lbl": cp_lbl,
            "m_lo": m_lo, "m_hi": m_hi, "se_lo": se_lo, "se_hi": se_hi,
            "ef": ef, "b_j": b_j, "p_j": p_j
        })

    print("\n" + "=" * 74)
    print("PARETO DIAGRAM — ŠTANDARDIZOVANÉ EFEKTY (PLNÝ MODEL, df = 56)")
    print("=" * 74)
    print(f"t_kv (α=0,05; df=56) = {fmt(t_crit_full, 6)}  |  (v redukovanom modeli df=59: t_kv = {fmt(t_crit_red, 6)})")
    order = np.argsort(t_vals_full)[::-1]
    for idx in order:
        sig = "VÝZNAMNÝ" if p_vals_full[idx] < 0.05 else "nevýznamný"
        print(f"  {names_full[idx]:<28} | ef = {fmt(2*b_full[idx+1], 6):>10} | |t₀| = {fmt(t_vals_full[idx], 4):>8} | p = {fmt(p_vals_full[idx], 6)} ({sig})")

    print("\n" + "=" * 74)
    print("ETAPA 6 — BOD 17: DVOJFAKTOROVÉ INTERAKCIE (INTERACTION PLOTS)")
    print("=" * 74)
    pairs = [
        (
            "Interakcia LT × Infill (t₁ × t₂)",
            "Výška vrstvy LT", ["0,1 mm (-1)", "0,3 mm (+1)"],
            "Hustota výplne (Infill)", ["20 % (-1)", "80 % (+1)"],
            t1, t2, b_full[4], p_vals_full[3], False
        ),
        (
            "Interakcia LT × Speed (t₁ × t₃)",
            "Výška vrstvy LT", ["0,1 mm (-1)", "0,3 mm (+1)"],
            "Rýchlosť tlače (Speed)", ["30 mm/s (-1)", "70 mm/s (+1)"],
            t1, t3, b_full[5], p_vals_full[4], True
        ),
        (
            "Interakcia Infill × Speed (t₂ × t₃)",
            "Hustota výplne (Infill)", ["20 % (-1)", "80 % (+1)"],
            "Rýchlosť tlače (Speed)", ["30 mm/s (-1)", "70 mm/s (+1)"],
            t2, t3, b_full[6], p_vals_full[5], False
        ),
    ]

    inter_stats = []
    for title, x_name, x_lvls, line_name, line_lvls, tx, tl, b_ij, p_ij, is_sig in pairs:
        m_mm = float(np.mean(y[(tx == -1) & (tl == -1)]))
        m_pm = float(np.mean(y[(tx == +1) & (tl == -1)]))
        m_mp = float(np.mean(y[(tx == -1) & (tl == +1)]))
        m_pp = float(np.mean(y[(tx == +1) & (tl == +1)]))

        se_mm = float(np.std(y[(tx == -1) & (tl == -1)], ddof=1) / np.sqrt(16))
        se_pm = float(np.std(y[(tx == +1) & (tl == -1)], ddof=1) / np.sqrt(16))
        se_mp = float(np.std(y[(tx == -1) & (tl == +1)], ddof=1) / np.sqrt(16))
        se_pp = float(np.std(y[(tx == +1) & (tl == +1)], ddof=1) / np.sqrt(16))

        slope_lo = m_pm - m_mm
        slope_hi = m_pp - m_mp
        ef_ij = 0.5 * (slope_hi - slope_lo)  # = 2 * b_ij

        print(f"\n{title}  |  ef = {fmt(ef_ij, 6)} μm (2·b = {fmt(2*b_ij, 6)})  |  p = {fmt(p_ij, 6)}")
        print(f"  {line_name} = {line_lvls[0]}:  {x_lvls[0]} -> {fmt(m_mm, 6)},  {x_lvls[1]} -> {fmt(m_pm, 6)}  (sklon Δ = {fmt(slope_lo, 6)})")
        print(f"  {line_name} = {line_lvls[1]}:  {x_lvls[0]} -> {fmt(m_mp, 6)},  {x_lvls[1]} -> {fmt(m_pp, 6)}  (sklon Δ = {fmt(slope_hi, 6)})")
        print(f"  Rozdiel sklonov (Δ+ - Δ-) = {fmt(slope_hi - slope_lo, 6)} μm")

        inter_stats.append({
            "title": title, "x_name": x_name, "x_lvls": x_lvls,
            "line_name": line_name, "line_lvls": line_lvls,
            "m_mm": m_mm, "m_pm": m_pm, "m_mp": m_mp, "m_pp": m_pp,
            "se_mm": se_mm, "se_pm": se_pm, "se_mp": se_mp, "se_pp": se_pp,
            "slope_lo": slope_lo, "slope_hi": slope_hi,
            "ef_ij": ef_ij, "p_ij": p_ij, "is_sig": is_sig
        })

    # =========================================================================
    # GRAF 1: HLAVNÉ EFEKTY (3 panely s rovnakou osou y) + PARETO DIAGRAM
    # =========================================================================
    plt.rcParams.update({
        "font.size": 10,
        "axes.titlesize": 11,
        "axes.labelsize": 10,
    })

    fig = plt.figure(figsize=(14.5, 9.2), dpi=300)
    gs = fig.add_gridspec(2, 3, height_ratios=[1.15, 1.0], hspace=0.42, wspace=0.24)

    fig.suptitle(
        "Bod 16: Grafy hlavných efektov (Main Effect Plots) a Pareto diagram — Drsnosť $R_a$ ($\\mu$m)",
        fontsize=13, fontweight="bold", y=0.97
    )

    colors_main = ["#1f77b4", "#2ca02c", "#d62728"]
    y_min_main, y_max_main = 1.8, 7.8

    for i, st in enumerate(main_stats):
        ax = fig.add_subplot(gs[0, i])
        xs = [-1, 1]
        ys = [st["m_lo"], st["m_hi"]]

        # Celkový priemer rohov
        ax.axhline(y_bar_F, color="gray", linestyle="--", linewidth=1.2, alpha=0.85,
                   label=f"Priemer rohov $\\bar{{y}}_F$ = {fmt(y_bar_F, 2)} $\\mu$m")

        # Čiara hlavného efektu
        ax.plot(xs, ys, "-o", color=colors_main[i], linewidth=2.6, markersize=8, zorder=4)

        # Referenčný centrový bod (0) pre vizuálne overenie linearity
        ax.scatter([0], [y_bar_C], color="#ff7f0e", marker="D", s=55, zorder=5,
                   label=f"Centrový bod (0): {fmt(y_bar_C, 2)} $\\mu$m")

        # Popisy bodov
        if i == 0:
            ax.annotate(f"{fmt(st['m_lo'], 3)} $\\mu$m", (-1, st["m_lo"]),
                        textcoords="offset points", xytext=(-10, 12),
                        fontsize=9.5, fontweight="bold", color=colors_main[i])
        else:
            ax.annotate(f"{fmt(st['m_lo'], 3)} $\\mu$m", (-1, st["m_lo"]),
                        textcoords="offset points", xytext=(8, -18),
                        fontsize=9.5, fontweight="bold", color=colors_main[i])
        ax.annotate(f"{fmt(st['m_hi'], 3)} $\\mu$m", (1, st["m_hi"]),
                    textcoords="offset points", xytext=(-62, 10),
                    fontsize=9.5, fontweight="bold", color=colors_main[i])

        # Box s veľkosťou efektu
        sign = "+" if st["ef"] >= 0 else ""
        ef_txt = f"ef({st['sym']}) = {sign}{fmt(st['ef'], 3)} $\\mu$m\n(2·b = {sign}{fmt(2*st['b_j'], 3)})"
        ax.text(0.04, 0.94, ef_txt, transform=ax.transAxes, va="top", ha="left",
                fontsize=9.2, bbox=dict(boxstyle="round,pad=0.35", facecolor="#f7f9fc", edgecolor=colors_main[i], alpha=0.95))

        ax.set_title(st["label"], fontweight="bold", pad=8)
        ax.set_xticks([-1, 0, 1])
        ax.set_xticklabels([st["lvl_labels"][0], st["cp_lbl"], st["lvl_labels"][1]], fontsize=9)
        ax.set_xlim(-1.35, 1.35)
        ax.set_ylim(y_min_main, y_max_main)
        ax.grid(True, linestyle=":", alpha=0.55)
        if i == 0:
            ax.set_ylabel("Priemerná drsnosť $R_a$ ($\\mu$m)")
            ax.legend(loc="lower right", fontsize=8.2, framealpha=0.9)

    # Spodný panel: Pareto diagram štandardizovaných efektov
    ax_p = fig.add_subplot(gs[1, :])
    order_asc = np.argsort(t_vals_full)  # najväčší hore
    y_pos = np.arange(len(names_full))
    bar_colors = ["#1f77b4" if p_vals_full[idx] < 0.05 else "#b0b8c1" for idx in order_asc]

    bars = ax_p.barh(y_pos, t_vals_full[order_asc], color=bar_colors, edgecolor="#333333", height=0.62)
    ax_p.axvline(t_crit_full, color="#d62728", linestyle="--", linewidth=2.0,
                 label=f"Kritická hodnota $t_{{kv}}$ ($\\alpha$ = 0,05; df = 56) = {fmt(t_crit_full, 3)}")

    for bar, idx in zip(bars, order_asc):
        w = bar.get_width()
        sig_tag = "významný" if p_vals_full[idx] < 0.05 else "nevýznamný"
        p_str = f"p = {p_vals_full[idx]:.2e}".replace(".", ",") if p_vals_full[idx] < 0.001 else f"p = {fmt(p_vals_full[idx], 4)}"
        ax_p.text(w + 0.45, bar.get_y() + bar.get_height() / 2,
                  f"|t₀| = {fmt(w, 2)}  (ef = {fmt(2*b_full[idx+1], 3)} μm; {p_str}; {sig_tag})",
                  va="center", ha="left", fontsize=9.0,
                  fontweight="bold" if p_vals_full[idx] < 0.05 else "normal",
                  bbox=dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.82))

    ax_p.set_yticks(y_pos)
    ax_p.set_yticklabels([names_full[idx] for idx in order_asc], fontsize=9.8)
    ax_p.set_xlabel("Štandardizovaný efekt $|t_0| = |b_j| / SE(b_j)$ (plný model, $n = 64$)")
    ax_p.set_title("Pareto diagram štandardizovaných efektov — porovnanie sily faktorov a interakcií", fontweight="bold", pad=8)
    ax_p.set_xlim(0, max(t_vals_full) * 1.66)
    ax_p.grid(True, axis="x", linestyle=":", alpha=0.55)
    ax_p.legend(loc="lower right", fontsize=9.5, framealpha=0.95)

    fig.savefig(OUT_MAIN, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"\nUložený graf: {OUT_MAIN}")

    # =========================================================================
    # GRAF 2: INTERAKČNÉ GRAFY (3 panely s rovnakou osou y)
    # =========================================================================
    fig2, axes = plt.subplots(1, 3, figsize=(15.0, 5.4), dpi=300, sharey=True)
    fig2.suptitle(
        "Bod 17: Grafy dvojfaktorových interakcií (Interaction Plots) — Priemerná drsnosť $R_a$ ($\\mu$m)",
        fontsize=13, fontweight="bold", y=0.99
    )

    y_min_int, y_max_int = 1.4, 9.6

    for i, st in enumerate(inter_stats):
        ax = axes[i]
        xs = [-1, 1]
        y_line_lo = [st["m_mm"], st["m_pm"]]
        y_line_hi = [st["m_mp"], st["m_pp"]]

        ax.plot(xs, y_line_lo, "-o", color="#1f77b4", linewidth=2.4, markersize=7.5,
                label=f"{st['line_name']}: {st['line_lvls'][0]}")
        ax.plot(xs, y_line_hi, "--s", color="#d62728", linewidth=2.4, markersize=7.5,
                label=f"{st['line_name']}: {st['line_lvls'][1]}")

        # Popisy bodov bez prekryvu s čiarami ani s horným rámčekom
        if i in (0, 1):
            offsets = [
                (-1, st["m_mm"], (-12, -18), "#1f77b4"),
                (1, st["m_pm"], (-14, -18), "#1f77b4"),
                (-1, st["m_mp"], (-14, 10), "#d62728"),
                (1, st["m_pp"], (-16, 10), "#d62728"),
            ]
        else:
            offsets = [
                (-1, st["m_mm"], (-12, -18), "#1f77b4"),
                (1, st["m_pm"], (-14, -18), "#1f77b4"),
                (-1, st["m_mp"], (-12, 10), "#d62728"),
                (1, st["m_pp"], (-14, 10), "#d62728"),
            ]

        for xv, yv, xyoff, col in offsets:
            ax.annotate(f"{fmt(yv, 2)}", (xv, yv), textcoords="offset points",
                        xytext=xyoff, fontsize=9.2, fontweight="bold", color=col)

        # Rámček s interpretáciou rovnobežnosti a p-hodnoty
        if st["is_sig"]:
            box_bg = "#fff3cd"
            box_ec = "#d62728"
            status_txt = (
                f"VÝZNAMNÁ INTERAKCIA (p = {fmt(st['p_ij'], 4)})\n"
                f"ef = +{fmt(st['ef_ij'], 3)} μm  |  čiary sa rozbiehajú\n"
                f"Δ(-1) = +{fmt(st['slope_lo'], 2)} vs. Δ(+1) = +{fmt(st['slope_hi'], 2)} μm"
            )
        else:
            box_bg = "#f4f6f8"
            box_ec = "#7f8c8d"
            sign = "+" if st["ef_ij"] >= 0 else ""
            status_txt = (
                f"Nevýznamná (p = {fmt(st['p_ij'], 4)})\n"
                f"ef = {sign}{fmt(st['ef_ij'], 3)} μm  |  čiary sú takmer rovnobežné\n"
                f"Δ(-1) = {fmt(st['slope_lo'], 2)} vs. Δ(+1) = {fmt(st['slope_hi'], 2)} μm"
            )

        ax.text(0.5, 0.96, status_txt, transform=ax.transAxes, va="top", ha="center",
                fontsize=8.6, bbox=dict(boxstyle="round,pad=0.35", facecolor=box_bg, edgecolor=box_ec, alpha=0.95))

        ax.set_title(st["title"], fontweight="bold", pad=8)
        ax.set_xlabel(st["x_name"])
        ax.set_xticks([-1, 1])
        ax.set_xticklabels(st["x_lvls"], fontsize=9.2)
        ax.set_xlim(-1.35, 1.35)
        ax.set_ylim(y_min_int, y_max_int)
        ax.grid(True, linestyle=":", alpha=0.55)
        ax.legend(loc="lower right", fontsize=8.4, framealpha=0.92)
        if i == 0:
            ax.set_ylabel("Priemerná drsnosť $R_a$ ($\\mu$m)")

    plt.tight_layout(rect=[0, 0, 1, 0.93])
    fig2.savefig(OUT_INTER, dpi=300, bbox_inches="tight")
    plt.close(fig2)
    print(f"Uložený graf: {OUT_INTER}")


if __name__ == "__main__":
    main()
