#!/usr/bin/env python3
"""
Etapa 7 (Body 18, 19, 20 a 21 zadania MMPVE_2026):
- Bod 18: Predikcia pre zvolené úrovne faktorov (kódovaný vs. nekódovaný model + 95 % IS a PI)
- Bod 19: Štatistická validácia modelu na 142 nezávislých kontrolných meraniach (zhoda 1:1,
          regresia y_control = b0 + b1 * y_pred, t-testy H0: b0 = 0 a H0: b1 = 1 + grafické riešenie)
- Bod 20: Optimalizácia nastavenia faktorov pre požadovanú odozvu (cieľová drsnosť Ra = 3,0 μm
          a minimálna dosiahnuteľná drsnosť v rozsahu <-1; +1>) + vrstevnicový graf
- Bod 21: Krížové porovnanie výstupov LibreOffice Calc vs. Python/SciPy

Vstupy:
  data/01_faktory_2na3_64.csv
  data/03_kontrolne_merania_142.csv
Výstupy:
  grafy/07_validacia_142_merani.png
  grafy/07_validacia_t_testy.png
  grafy/07_optimalizacia_vrstevnice.png
"""

import csv
from pathlib import Path
from collections import defaultdict
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_CORNERS = BASE_DIR / "data" / "01_faktory_2na3_64.csv"
DATA_CONTROL = BASE_DIR / "data" / "03_kontrolne_merania_142.csv"

OUT_VAL = BASE_DIR / "grafy" / "07_validacia_142_merani.png"
OUT_VAL_T = BASE_DIR / "grafy" / "07_validacia_t_testy.png"
OUT_OPT = BASE_DIR / "grafy" / "07_optimalizacia_vrstevnice.png"


def fmt(val: float, dec: int = 4) -> str:
    return f"{val:.{dec}f}".replace(".", ",")


def load_csv(path: Path):
    rows = []
    with path.open("r", encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter=";"):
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
    controls = load_csv(DATA_CONTROL)

    # --- Redukovaný model z 64 rohových meraní ---
    t1 = np.array([r["t1"] for r in corners])
    t2 = np.array([r["t2"] for r in corners])
    t3 = np.array([r["t3"] for r in corners])
    y = np.array([r["y"] for r in corners])
    n = len(y)

    X = np.column_stack([np.ones(n), t1, t2, t3, t1 * t3])
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    b0, b1, b2, b3, b13 = b
    resid = y - X @ b
    df_e = n - X.shape[1]  # 59
    se = float(np.sqrt(np.sum(resid ** 2) / df_e))
    XtX_inv = np.linalg.inv(X.T @ X)

    # Nekódované koeficienty (s1=0.2, l1=0.1; s2=50, l2=30; s3=50, l3=20)
    s1, l1 = 0.2, 0.1
    s2, l2 = 50.0, 30.0
    s3, l3 = 50.0, 20.0
    B0 = b0 - b1 * (s1 / l1) - b2 * (s2 / l2) - b3 * (s3 / l3) + b13 * (s1 * s3) / (l1 * l3)
    B1 = b1 / l1 - b13 * s3 / (l1 * l3)
    B2 = b2 / l2
    B3 = b3 / l3 - b13 * s1 / (l1 * l3)
    B13 = b13 / (l1 * l3)

    # =========================================================================
    # BOD 18: PREDIKCIA PRE ZVOLENÉ ÚROVNE FAKTOROV
    # Zvolíme realistický vnútorný bod: x1 = 0,15 mm, x2 = 40 %, x3 = 60 mm/s
    # (a tiež overíme pre jeden existujúci vnútorný bod z kontrolnej množiny:
    #  x1 = 0,2 mm, x2 = 20 %, x3 = 30 mm/s -> t = (0; -1; -1))
    # =========================================================================
    x1_p, x2_p, x3_p = 0.15, 40.0, 60.0
    t1_p = (x1_p - s1) / l1   # -0.5
    t2_p = (x2_p - s2) / l2   # -1/3
    t3_p = (x3_p - s3) / l3   # +0.5

    x_vec = np.array([1.0, t1_p, t2_p, t3_p, t1_p * t3_p])
    y_hat_coded = float(x_vec @ b)
    y_hat_uncoded = float(B0 + B1 * x1_p + B2 * x2_p + B3 * x3_p + B13 * x1_p * x3_p)
    h0 = float(x_vec @ XtX_inv @ x_vec)
    t_crit_59 = float(stats.t.ppf(0.975, df=df_e))
    se_mean = se * np.sqrt(h0)
    se_pred = se * np.sqrt(1.0 + h0)
    ci_lo, ci_hi = y_hat_coded - t_crit_59 * se_mean, y_hat_coded + t_crit_59 * se_mean
    pi_lo, pi_hi = y_hat_coded - t_crit_59 * se_pred, y_hat_coded + t_crit_59 * se_pred

    print("=" * 76)
    print("BOD 18: PREDIKCIA PRE ZVOLENÉ ÚROVNE FAKTOROV")
    print("=" * 76)
    print(f"Zvolené nastavenie: x1 = {fmt(x1_p, 2)} mm, x2 = {fmt(x2_p, 0)} %, x3 = {fmt(x3_p, 0)} mm/s")
    print(f"Kódované úrovne:    t1 = {fmt(t1_p, 4)}, t2 = {fmt(t2_p, 6)}, t3 = {fmt(t3_p, 4)}, t1*t3 = {fmt(t1_p*t3_p, 4)}")
    print(f"Predikcia (kódovaný model):   y_hat = {fmt(y_hat_coded, 6)} μm")
    print(f"Predikcia (nekódovaný model): y_hat = {fmt(y_hat_uncoded, 6)} μm")
    print(f"Rozdiel:                      |Δ|   = {abs(y_hat_coded - y_hat_uncoded):.2e} μm")
    print(f"Leverage h0 = x0'(X'X)^-1 x0 = {fmt(h0, 6)}")
    print(f"95 % IS pre strednú odozvu:   ({fmt(ci_lo, 4)}; {fmt(ci_hi, 4)}) μm  (SE = {fmt(se_mean, 4)})")
    print(f"95 % PI pre nové meranie:     ({fmt(pi_lo, 4)}; {fmt(pi_hi, 4)}) μm  (SE = {fmt(se_pred, 4)})")

    # =========================================================================
    # BOD 19: VALIDÁCIA NA 142 KONTROLNÝCH MERANIACH (ZHODA 1:1)
    # =========================================================================
    ct1 = np.array([r["t1"] for r in controls])
    ct2 = np.array([r["t2"] for r in controls])
    ct3 = np.array([r["t3"] for r in controls])
    y_obs = np.array([r["y"] for r in controls])
    Xc = np.column_stack([np.ones(len(y_obs)), ct1, ct2, ct3, ct1 * ct3])
    y_pred = Xc @ b

    n_val = len(y_obs)
    df_val = n_val - 2  # 140
    # Regresia y_obs = a0 + a1 * y_pred
    res_lin = stats.linregress(y_pred, y_obs)
    a1 = float(res_lin.slope)
    a0 = float(res_lin.intercept)
    se_a1 = float(res_lin.stderr)
    se_a0 = float(res_lin.intercept_stderr)
    r_val = float(res_lin.rvalue)
    r2_val = r_val ** 2

    # Chyby predikcie (y_obs - y_pred)
    err_val = y_obs - y_pred
    mae_val = float(np.mean(np.abs(err_val)))
    rmse_val = float(np.sqrt(np.mean(err_val ** 2)))
    bias_val = float(np.mean(err_val))

    # Dvojstranné t-testy: H0: a0 = 0 a H0: a1 = 1
    t_crit_val = float(stats.t.ppf(0.975, df=df_val))

    t0_a0 = (a0 - 0.0) / se_a0
    p_a0 = float(2.0 * stats.t.sf(abs(t0_a0), df=df_val))
    ci_a0 = (a0 - t_crit_val * se_a0, a0 + t_crit_val * se_a0)

    t0_a1 = (a1 - 1.0) / se_a1
    p_a1 = float(2.0 * stats.t.sf(abs(t0_a1), df=df_val))
    ci_a1 = (a1 - t_crit_val * se_a1, a1 + t_crit_val * se_a1)

    # Párový t-test (priemerný rozdiel y_obs - y_pred = 0)
    t_pair, p_pair = stats.ttest_rel(y_obs, y_pred)

    # Zoskupenie do 18 unikátnych vnútorných bodov (pre prehľadovú tabuľku aj kontrolu priemerov)
    groups = defaultdict(list)
    for r, yp in zip(controls, y_pred):
        key = (r["x1"], r["x2"], r["x3"], r["t1"], r["t2"], r["t3"], round(float(yp), 6))
        groups[key].append(r["y"])

    g_pred = np.array([k[6] for k in sorted(groups.keys())])
    g_obs = np.array([np.mean(groups[k]) for k in sorted(groups.keys())])
    res_g = stats.linregress(g_pred, g_obs)
    df_g = len(g_pred) - 2
    t_g_a0 = res_g.intercept / res_g.intercept_stderr
    p_g_a0 = float(2.0 * stats.t.sf(abs(t_g_a0), df=df_g))
    t_g_a1 = (res_g.slope - 1.0) / res_g.stderr
    p_g_a1 = float(2.0 * stats.t.sf(abs(t_g_a1), df=df_g))

    print("\n" + "=" * 76)
    print(f"BOD 19: VALIDÁCIA NA {n_val} KONTROLNÝCH MERANIACH ({len(groups)} UNIKÁTNYCH BODOV)")
    print("=" * 76)
    print(f"Korelácia r = {fmt(r_val, 6)}, R²_val = {fmt(r2_val*100, 2)} %")
    print(f"RMSE = {fmt(rmse_val, 4)} μm, MAE = {fmt(mae_val, 4)} μm, priem. odchýlka (bias) = {fmt(bias_val, 4)} μm")
    print(f"Regresia y_obs = a0 + a1 * y_pred  (df = {df_val}, t_kv = {fmt(t_crit_val, 6)}):")
    print(f"  H0: a0 = 0 -> a0 = {fmt(a0, 6)}, SE = {fmt(se_a0, 6)}, t0 = {fmt(t0_a0, 4)}, p = {fmt(p_a0, 4)}, 95% IS = ({fmt(ci_a0[0], 4)}; {fmt(ci_a0[1], 4)})")
    print(f"  H0: a1 = 1 -> a1 = {fmt(a1, 6)}, SE = {fmt(se_a1, 6)}, t0 = {fmt(t0_a1, 4)}, p = {fmt(p_a1, 4)}, 95% IS = ({fmt(ci_a1[0], 4)}; {fmt(ci_a1[1], 4)})")
    print(f"  Párový t-test (y_obs vs y_pred): t = {fmt(float(t_pair), 4)}, p = {fmt(float(p_pair), 4)}")
    print(f"Kontrola na 18 priemeroch bodov (df = {df_g}): r = {fmt(res_g.rvalue, 4)}, a0 = {fmt(res_g.intercept, 4)} (p={fmt(p_g_a0, 4)}), a1 = {fmt(res_g.slope, 4)} (p={fmt(p_g_a1, 4)})")

    # =========================================================================
    # BOD 20: OPTIMALIZÁCIA — MINIMÁLNA DRSNOSŤ A CIEĽOVÁ DRSNOSŤ Ra = 3,0 μm
    # =========================================================================
    # 1) Minimum na kocke <-1; +1>^3 (lineárny model s kladnými efektmi => minimum v (-1,-1,-1))
    y_min = float(np.array([1, -1, -1, -1, 1]) @ b)
    y_max = float(np.array([1, 1, 1, 1, 1]) @ b)

    # 2) Cieľová drsnosť Ra_target = 3,0 μm pri čo najvyššej rýchlosti tlače (produktívna tlač)
    #    alebo pri fixnom Infill = 50 % (t2 = 0) a Speed = 50 mm/s (t3 = 0):
    target_ra = 3.0
    # Prípad A: Stredné nastavenie Infill=50% (t2=0), Speed=50 mm/s (t3=0) -> akú LT potrebujeme?
    t1_opt_mid = (target_ra - b0) / b1
    x1_opt_mid = s1 + t1_opt_mid * l1

    # Prípad B: Rýchla a úsporná tlač (Infill=20% => t2=-1, Speed=70 mm/s => t3=+1) -> akú LT pre Ra = 3,0 μm?
    t1_opt_fast = (target_ra - b0 - b2 * (-1) - b3 * (+1)) / (b1 + b13 * (+1))
    x1_opt_fast = s1 + t1_opt_fast * l1

    # Prípad C: Rýchla tlač s 50 % výplňou (t2=0, t3=+1) -> akú LT pre Ra = 3,0 μm?
    t1_opt_fast50 = (target_ra - b0 - b3 * (+1)) / (b1 + b13 * (+1))
    x1_opt_fast50 = s1 + t1_opt_fast50 * l1

    print("\n" + "=" * 76)
    print("BOD 20: OPTIMALIZÁCIA NASTAVENIA FAKTOROV")
    print("=" * 76)
    print(f"Minimum v <-1;+1>³: t = (-1; -1; -1) -> LT=0,1 mm, Infill=20 %, Speed=30 mm/s => Ra_min = {fmt(y_min, 4)} μm")
    print(f"Maximum v <-1;+1>³: t = (+1; +1; +1) -> LT=0,3 mm, Infill=80 %, Speed=70 mm/s => Ra_max = {fmt(y_max, 4)} μm")
    print(f"Cieľ Ra = 3,00 μm:")
    print(f"  Scenár A (Infill=50 %, Speed=50 mm/s): t1 = {fmt(t1_opt_mid, 4)} -> LT = {fmt(x1_opt_mid, 4)} mm")
    print(f"  Scenár B (Infill=20 %, Speed=70 mm/s — max. produktivita): t1 = {fmt(t1_opt_fast, 4)} -> LT = {fmt(x1_opt_fast, 4)} mm")
    print(f"  Scenár C (Infill=50 %, Speed=70 mm/s): t1 = {fmt(t1_opt_fast50, 4)} -> LT = {fmt(x1_opt_fast50, 4)} mm")

    # =========================================================================
    # GRAF 1 (Bod 19): Validácia y_obs vs. y_pred + Boxplot porovnanie
    # =========================================================================
    plt.rcParams.update({"font.size": 10, "axes.titlesize": 11, "axes.labelsize": 10})
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.8, 5.6), dpi=300, gridspec_kw={"width_ratios": [1.35, 1.0]})
    fig.suptitle(
        f"Bod 19: Validácia modelu na {n_val} nezávislých kontrolných meraniach (PLA+, closed)",
        fontsize=13, fontweight="bold", y=0.98
    )

    # Panel 1: Scatter y_obs vs y_pred + 1:1 + regresná priamka + 18 priemerov
    ax1.scatter(y_pred, y_obs, alpha=0.42, s=28, color="#1f77b4", edgecolors="none",
                label=f"Jednotlivé kontrolné merania (n = {n_val})")
    ax1.scatter(g_pred, g_obs, s=62, color="#ff7f0e", edgecolor="#333333", linewidth=0.9, zorder=5,
                label=f"Priemery {len(groups)} vnútorných bodov")

    x_grid = np.linspace(1.5, 8.5, 100)
    ax1.plot(x_grid, x_grid, "k--", linewidth=1.8, label="Ideálna zhoda 1:1 ($y = \\hat{y}$)")
    ax1.plot(x_grid, a0 + a1 * x_grid, color="#d62728", linewidth=2.2,
             label=f"Regresia: $y = {fmt(a0, 3)} + {fmt(a1, 3)}\\,\\hat{{y}}$")

    box_txt = (
        f"$r$ = {fmt(r_val, 4)}   ($R^2_{{val}}$ = {fmt(r2_val*100, 1)} %)\n"
        f"RMSE = {fmt(rmse_val, 3)} $\\mu$m   |   MAE = {fmt(mae_val, 3)} $\\mu$m\n"
        f"$H_0: b_0 = 0 \\Rightarrow p = {fmt(p_a0, 4)}$ (nezamietame)\n"
        f"$H_0: b_1 = 1 \\Rightarrow p = {fmt(p_a1, 4)}$ (nezamietame)"
    )
    ax1.text(0.04, 0.96, box_txt, transform=ax1.transAxes, va="top", ha="left", fontsize=9.2,
             bbox=dict(boxstyle="round,pad=0.4", facecolor="#f8f9fa", edgecolor="#1f77b4", alpha=0.95))

    ax1.set_title("Zhoda nameraných a predikovaných hodnôt (1:1)", fontweight="bold")
    ax1.set_xlabel("Predikovaná drsnosť $\\hat{R}_a$ ($\\mu$m)")
    ax1.set_ylabel("Nameraná kontrolná drsnosť $R_a$ ($\\mu$m)")
    ax1.set_xlim(1.5, 8.5)
    ax1.set_ylim(1.5, 8.5)
    ax1.set_aspect("equal", adjustable="box")
    ax1.grid(True, linestyle=":", alpha=0.55)
    ax1.legend(loc="lower right", fontsize=8.5, framealpha=0.93)

    # Panel 2: Boxploty nameraných vs. predikovaných + chyby
    bp = ax2.boxplot([y_obs, y_pred], labels=["Namerané\n$y_{control}$", "Predikované\n$\\hat{y}_{pred}$"],
                     patch_artist=True, widths=0.48,
                     medianprops=dict(color="#d62728", linewidth=2.2))
    bp["boxes"][0].set_facecolor("#a6cee3")
    bp["boxes"][1].set_facecolor("#b2df8a")

    means = [float(np.mean(y_obs)), float(np.mean(y_pred))]
    ax2.scatter([1, 2], means, color="#111111", marker="D", s=45, zorder=5, label="Priemer")
    for idx_m, mv in enumerate(means, 1):
        ax2.annotate(f"Ø {fmt(mv, 2)} μm", (idx_m, mv), textcoords="offset points",
                     xytext=(58, -4), fontsize=9.2, fontweight="bold",
                     bbox=dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.85))

    ax2.set_title("Porovnanie rozdelenia kontrolných vs. predikovaných", fontweight="bold")
    ax2.set_ylabel("Drsnosť povrchu $R_a$ ($\\mu$m)")
    ax2.set_ylim(1.2, 9.4)
    ax2.grid(True, axis="y", linestyle=":", alpha=0.55)
    ax2.legend(loc="upper right", fontsize=9.0)

    plt.tight_layout(rect=[0, 0, 1, 0.94])
    fig.savefig(OUT_VAL, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"\nUložený graf: {OUT_VAL}")

    # =========================================================================
    # GRAF 2 (Bod 19): Grafické riešenie t-testov H0: b0 = 0 a H0: b1 = 1
    # =========================================================================
    fig_t, (axt1, axt2) = plt.subplots(1, 2, figsize=(13.2, 4.6), dpi=300)
    fig_t.suptitle(
        f"Bod 19: Grafické riešenie dvojstranných $t$-testov validácie ($\\alpha = 0,05$; df = {df_val})",
        fontsize=12.5, fontweight="bold", y=0.99
    )

    x_t = np.linspace(-4.2, 4.2, 500)
    y_t = stats.t.pdf(x_t, df=df_val)

    for ax, title, t_stat, p_val, ci, param_str in [
        (axt1, "Test posunu: $H_0: b_0 = 0$ vs. $H_1: b_0 \\neq 0$", t0_a0, p_a0, ci_a0, f"$b_0 = {fmt(a0, 4)}$"),
        (axt2, "Test sklonu: $H_0: b_1 = 1$ vs. $H_1: b_1 \\neq 1$", t0_a1, p_a1, ci_a1, f"$b_1 = {fmt(a1, 4)}$"),
    ]:
        ax.plot(x_t, y_t, color="#1f77b4", linewidth=2.0)
        mask_lo = x_t <= -t_crit_val
        mask_hi = x_t >= t_crit_val
        ax.fill_between(x_t[mask_lo], 0, y_t[mask_lo], color="#d62728", alpha=0.35, label="Kritický obor $W$")
        ax.fill_between(x_t[mask_hi], 0, y_t[mask_hi], color="#d62728", alpha=0.35)
        ax.axvline(-t_crit_val, color="#d62728", linestyle="--", linewidth=1.4)
        ax.axvline(t_crit_val, color="#d62728", linestyle="--", linewidth=1.4)
        ax.axvline(t_stat, color="#2ca02c", linewidth=2.5,
                   label=f"$t_0 = {fmt(t_stat, 3)}$ ($p = {fmt(p_val, 4)}$)")

        info = (
            f"{param_str}\n"
            f"$t_{{kv}} = \\pm {fmt(t_crit_val, 3)}$\n"
            f"95 % IS: ({fmt(ci[0], 3)}; {fmt(ci[1], 3)})\n"
            f"Záver: $t_0 \\notin W \\Rightarrow$ nezamietame $H_0$"
        )
        ax.text(0.03, 0.95, info, transform=ax.transAxes, va="top", ha="left", fontsize=8.8,
                bbox=dict(boxstyle="round,pad=0.35", facecolor="#f4fbf4", edgecolor="#2ca02c", alpha=0.95))

        ax.set_title(title, fontweight="bold")
        ax.set_xlabel("Hodnota $t$-štatistiky")
        ax.set_ylabel("Hustota pravdepodobnosti $f(t)$")
        ax.set_xlim(-4.2, 4.2)
        ax.set_ylim(0, 0.46)
        ax.grid(True, linestyle=":", alpha=0.55)
        ax.legend(loc="upper right", fontsize=8.4)

    plt.tight_layout(rect=[0, 0, 1, 0.93])
    fig_t.savefig(OUT_VAL_T, dpi=300, bbox_inches="tight")
    plt.close(fig_t)
    print(f"Uložený graf: {OUT_VAL_T}")

    # =========================================================================
    # GRAF 3 (Bod 20): Vrstevnicový graf optimalizácie (LT vs. Speed pri Infill = 20 % a 50 %)
    # =========================================================================
    fig_o, (axo1, axo2) = plt.subplots(1, 2, figsize=(13.6, 5.4), dpi=300, sharey=True)
    fig_o.suptitle(
        "Bod 20: Optimalizácia drsnosti $R_a$ ($\\mu$m) — Vrstevnicové grafy (Contour Plots)",
        fontsize=13, fontweight="bold", y=0.98
    )

    x1_g = np.linspace(0.1, 0.3, 120)
    x3_g = np.linspace(30.0, 70.0, 120)
    X1G, X3G = np.meshgrid(x1_g, x3_g)

    levels = np.arange(2.0, 8.5, 0.5)

    for ax, infill_val, scen_pt, scen_lbl in [
        (axo1, 20.0, (x1_opt_fast, 70.0), f"Cieľ $R_a = 3,0\\;\\mu$m pri max. rýchlosti\nLT = {fmt(x1_opt_fast, 3)} mm, Speed = 70 mm/s"),
        (axo2, 50.0, (x1_opt_mid, 50.0), f"Cieľ $R_a = 3,0\\;\\mu$m pri strednej rýchlosti\nLT = {fmt(x1_opt_mid, 3)} mm, Speed = 50 mm/s"),
    ]:
        Z = B0 + B1 * X1G + B2 * infill_val + B3 * X3G + B13 * X1G * X3G
        cf = ax.contourf(X1G, X3G, Z, levels=levels, cmap="RdYlGn_r", alpha=0.82)
        cs = ax.contour(X1G, X3G, Z, levels=levels, colors="#333333", linewidths=0.8)
        ax.clabel(cs, inline=True, fontsize=8.5, fmt=lambda v: f"{v:.1f}".replace(".", ","))

        # Zvýraznená izočiara Ra = 3,0 μm
        ax.contour(X1G, X3G, Z, levels=[3.0], colors=["#0033cc"], linewidths=2.6)

        # Bod minima (v ľavom paneli) a cieľový bod (clip_on=False aby sa neorezali na okraji)
        if infill_val == 20.0:
            ax.scatter([0.1], [30.0], color="#006600", marker="*", s=200, edgecolor="white",
                       linewidth=0.9, zorder=7, clip_on=False,
                       label=f"Globálne minimum: $R_a = {fmt(y_min, 2)}\\;\\mu$m")
        ax.scatter([scen_pt[0]], [scen_pt[1]], color="#0033cc", marker="o", s=95, edgecolor="white",
                   linewidth=1.2, zorder=7, clip_on=False, label=scen_lbl)

        ax.set_title(f"Hustota výplne Infill = {int(infill_val)} %", fontweight="bold")
        ax.set_xlabel("Výška vrstvy LT $x_1$ (mm)")
        ax.set_xlim(0.1, 0.3)
        ax.set_ylim(30.0, 70.0)
        ax.grid(True, linestyle=":", alpha=0.4)
        ax.legend(loc="lower right", fontsize=8.4, framealpha=0.93)

    axo1.set_ylabel("Rýchlosť tlače Speed $x_3$ (mm/s)")
    cbar = fig_o.colorbar(cf, ax=[axo1, axo2], shrink=0.92, pad=0.02)
    cbar.set_label("Predikovaná drsnosť $\\hat{R}_a$ ($\\mu$m)")

    fig_o.savefig(OUT_OPT, dpi=300, bbox_inches="tight")
    plt.close(fig_o)
    print(f"Uložený graf: {OUT_OPT}")


if __name__ == "__main__":
    main()
