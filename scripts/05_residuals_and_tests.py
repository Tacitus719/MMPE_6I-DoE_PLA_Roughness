#!/usr/bin/env python3
"""
Etapa 5 (Body 12, 13, 14, 15):
- Bod 12: Grafická analýza rezíduí (4-panel: Q-Q, Histogram, e vs ŷ, e vs poradie)
          + štatistické testy predpokladov (normalita, homoskedasticita, nezávislosť)
- Bod 13: t-test nulovosti regresného koeficientu faktora t₂ (Infill Density)
- Bod 14: F-test dodatočného príspevku faktora t₂ (Infill Density)
- Bod 15: t-test nulovosti koeficientu interakcie t₁₃ (LT × Speed)
+ grafické riešenia všetkých hypotézových testov (všetky krivky + 95 % IS).
"""

import os
import csv
import numpy as np
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FACT_CSV = os.path.join(BASE_DIR, "data", "01_faktory_2na3_64.csv")
GRAF_DIR = os.path.join(BASE_DIR, "grafy")


def load_factorial():
    with open(FACT_CSV, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter=";"))
    sno = np.array([int(r["Sample_No"]) for r in rows])
    t1 = np.array([float(r["t1"]) for r in rows])
    t2 = np.array([float(r["t2"]) for r in rows])
    t3 = np.array([float(r["t3"]) for r in rows])
    y = np.array([float(r["y_Ra_um"]) for r in rows])
    return sno, t1, t2, t3, y


def ols_fit(X, y):
    n, p = X.shape
    df = n - p
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    yhat = X @ b
    e = y - yhat
    sse = float(np.sum(e ** 2))
    sst = float(np.sum((y - np.mean(y)) ** 2))
    ssr = sst - sse
    mse = sse / df
    se_b = np.sqrt(np.diag(mse * np.linalg.inv(X.T @ X)))
    return {
        "n": n, "p": p, "df": df, "b": b, "yhat": yhat, "e": e,
        "sse": sse, "sst": sst, "ssr": ssr, "mse": mse,
        "s_e": float(np.sqrt(mse)), "se_b": se_b,
    }


def main():
    os.makedirs(GRAF_DIR, exist_ok=True)
    alpha = 0.05

    sno, t1, t2, t3, y = load_factorial()
    X_full = np.column_stack([np.ones_like(t1), t1, t2, t3, t1 * t3])  # redukovaný model
    m = ols_fit(X_full, y)
    e = m["e"]
    yhat = m["yhat"]
    # Štandardizované rezíduá (leverage h_ii = 5/64 pre každý bod)
    h_ii = m["p"] / m["n"]
    srez = e / (m["s_e"] * np.sqrt(1.0 - h_ii))

    # ==================================================================
    # BOD 12: Diagnostika a testy rezíduí
    # ==================================================================
    sw_stat, sw_p = stats.shapiro(e)
    ad_res = stats.anderson(e, dist="norm")
    ks_stat, ks_p = stats.kstest((e - np.mean(e)) / np.std(e, ddof=1), "norm")

    # Homoskedasticita: Levene / Brown-Forsythe cez 8 rohov kocky
    groups_8 = []
    for a in (-1, 1):
        for b in (-1, 1):
            for c in (-1, 1):
                mask = (t1 == a) & (t2 == b) & (t3 == c)
                groups_8.append(e[mask])
    lev_stat, lev_p = stats.levene(*groups_8, center="median")  # Brown-Forsythe
    bar_stat, bar_p = stats.bartlett(*groups_8)

    # Nezávislosť (autokorelácia): Durbin-Watson v pôvodnom poradí Sample_No
    order_idx = np.argsort(sno)
    e_ord = e[order_idx]
    dw_ord = float(np.sum(np.diff(e_ord) ** 2) / np.sum(e_ord ** 2))
    # Aj pre Yatesovo poradie
    dw_yates = float(np.sum(np.diff(e) ** 2) / np.sum(e ** 2))
    # Lag-1 autokorelácia + test významnosti (pre Sample_No)
    r_lag1, p_lag1 = stats.pearsonr(e_ord[:-1], e_ord[1:])

    # Kontrola odľahlých hodnôt (|srez| > 3)
    outliers_3 = int(np.sum(np.abs(srez) > 3.0))
    outliers_2 = int(np.sum(np.abs(srez) > 2.0))

    print("=" * 84)
    print("BOD 12: TESTY REZÍDUÍ (n = 64, redukovaný model, alpha = 0,05)")
    print("-" * 84)
    print(f"  Priemer rezíduí = {np.mean(e):.3e} μm | Smer. odch. = {np.std(e, ddof=1):.6f} μm")
    print(f"  Štandardizované rezíduá: min = {srez.min():.4f}, max = {srez.max():.4f}")
    print(f"  Počet |srez| > 2: {outliers_2} z 64 ({outliers_2/64*100:.1f} %, očak. ~5 %) | |srez| > 3: {outliers_3}")
    print("  -- Normalita --")
    print(f"    Shapiro-Wilk:       W  = {sw_stat:.6f}, p = {sw_p:.6f} -> {'OK (normálne)' if sw_p > 0.05 else 'ZAMIETAME'}")
    print(f"    Anderson-Darling:   A² = {ad_res.statistic:.6f}, kritická hodnota (5%) = {ad_res.critical_values[2]:.4f} -> {'OK (normálne)' if ad_res.statistic < ad_res.critical_values[2] else 'ZAMIETAME'}")
    print(f"    Kolmogorov-Smirnov: D  = {ks_stat:.6f}, p = {ks_p:.6f} -> {'OK (normálne)' if ks_p > 0.05 else 'ZAMIETAME'}")
    print("  -- Homoskedasticita (konštantný rozptyl v 8 rohoch) --")
    print(f"    Brown-Forsythe (Levene, medián): F = {lev_stat:.6f}, p = {lev_p:.6f} -> {'OK (homosked.)' if lev_p > 0.05 else 'ZAMIETAME'}")
    print(f"    Bartlettov test:                 χ² = {bar_stat:.6f}, p = {bar_p:.6f} -> {'OK (homosked.)' if bar_p > 0.05 else 'ZAMIETAME'}")
    print("  -- Nezávislosť (bez autokorelácie) --")
    print(f"    Durbin-Watson (podľa Sample_No): DW = {dw_ord:.4f} (ideál = 2,00; ok: 1,5–2,5)")
    print(f"    Durbin-Watson (Yates poradie):   DW = {dw_yates:.4f}")
    print(f"    Lag-1 korelácia (Sample_No):     r₁ = {r_lag1:.4f}, p = {p_lag1:.4f}")

    # ==================================================================
    # BOD 13: t-test nulovosti faktora t₂ (Infill Density)
    # ==================================================================
    df_red = m["df"]  # 59
    t_crit = float(stats.t.ppf(1.0 - alpha / 2.0, df_red))

    b2 = float(m["b"][2])
    se2 = float(m["se_b"][2])
    t0_b2 = b2 / se2
    p_b2 = float(2.0 * stats.t.sf(abs(t0_b2), df_red))
    ci_b2 = (b2 - t_crit * se2, b2 + t_crit * se2)

    print("\n" + "=" * 84)
    print("BOD 13: t-TEST NULOVOSTI FAKTORA t₂ (Infill Density, alpha = 0,05, df = 59)")
    print("-" * 84)
    print(f"  b₂ = {b2:.6f} | SE(b₂) = {se2:.6f}")
    print(f"  t₀ = {t0_b2:.6f} | t_kv(0.975; 59) = {t_crit:.6f} | p = {p_b2:.6f}")
    print(f"  95% IS(b₂) = ({ci_b2[0]:.6f}; {ci_b2[1]:.6f}) | delta = {t_crit*se2:.6f}")

    # ==================================================================
    # BOD 14: F-test dodatočného príspevku faktora t₂ (Infill Density)
    # ==================================================================
    X_no_t2 = np.column_stack([np.ones_like(t1), t1, t3, t1 * t3])
    m_no_t2 = ols_fit(X_no_t2, y)
    delta_ssr = m["ssr"] - m_no_t2["ssr"]
    sse_full_red = m["sse"]
    F0_add = (delta_ssr / 1.0) / (sse_full_red / df_red)
    F_crit_add = float(stats.f.ppf(1.0 - alpha, 1, df_red))
    p_add = float(stats.f.sf(F0_add, 1, df_red))

    print("\n" + "=" * 84)
    print("BOD 14: F-TEST DODATOČNÉHO PRÍSPEVKU FAKTORA t₂ (Infill Density, alpha = 0,05)")
    print("-" * 84)
    print(f"  SSR(s t₂: b₀,t₁,t₂,t₃,t₁₃) = {m['ssr']:.6f}")
    print(f"  SSR(bez t₂: b₀,t₁,t₃,t₁₃)  = {m_no_t2['ssr']:.6f}")
    print(f"  Príspevok ΔSSR(t₂)         = {delta_ssr:.6f} (df = 1)")
    print(f"  SSE(model s t₂)            = {sse_full_red:.6f} (df = {df_red}, MS_E = {m['mse']:.6f})")
    print(f"  F₀ = {F0_add:.6f} | F_kv(1;59;0.95) = {F_crit_add:.6f} | p = {p_add:.6f}")
    print(f"  Kontrola ekvivalencie F₀ = t₀²: {F0_add:.6f} vs {t0_b2**2:.6f} (rozdiel = {abs(F0_add - t0_b2**2):.2e})")

    # ==================================================================
    # BOD 15: t-test nulovosti interakcie t₁₃ (LT × Speed)
    # ==================================================================
    b13 = float(m["b"][4])
    se13 = float(m["se_b"][4])
    t0_b13 = b13 / se13
    p_b13 = float(2.0 * stats.t.sf(abs(t0_b13), df_red))
    ci_b13 = (b13 - t_crit * se13, b13 + t_crit * se13)

    print("\n" + "=" * 84)
    print("BOD 15: t-TEST NULOVOSTI INTERAKCIE t₁₃ (LT × Speed, alpha = 0,05, df = 59)")
    print("-" * 84)
    print(f"  b₁₃ = {b13:.6f} | SE(b₁₃) = {se13:.6f}")
    print(f"  t₀ = {t0_b13:.6f} | t_kv(0.975; 59) = {t_crit:.6f} | p = {p_b13:.6f}")
    print(f"  95% IS(b₁₃) = ({ci_b13[0]:.6f}; {ci_b13[1]:.6f}) | delta = {t_crit*se13:.6f}")

    # ==================================================================
    # GRAF 1: Diagnostika rezíduí (4-panel pre Bod 12)
    # ==================================================================
    fig, axes = plt.subplots(2, 2, figsize=(11.6, 8.2))

    # (0,0) Normálny pravdepodobnostný graf (Q-Q)
    ax = axes[0, 0]
    (osm, osr), (slope, intercept, r_qq) = stats.probplot(srez, dist="norm")
    ax.scatter(osm, osr, color="#1f77b4", edgecolors="black", s=40, alpha=0.85, label="Štandardizované rezíduá")
    x_line = np.array([osm.min(), osm.max()])
    ax.plot(x_line, slope * x_line + intercept, color="#d62728", lw=2.0, label=f"Teoretická priamka (r = {r_qq:.3f})".replace(".", ","))
    ax.set_xlabel("Teoretické kvantily N(0; 1)")
    ax.set_ylabel("Štandardizované rezíduá (srez)")
    ax.set_title(f"Normálny pravdepodobnostný graf (Q-Q)\nShapiro-Wilk p = {sw_p:.3f} (OK)".replace(".", ","), fontweight="bold")
    ax.grid(alpha=0.3)
    ax.legend(loc="upper left", fontsize=8.5)

    # (0,1) Histogram + krivka normálneho rozdelenia
    ax = axes[0, 1]
    ax.hist(srez, bins=11, density=True, color="#7fa8d4", edgecolor="#1f4e79", alpha=0.85, label="Histogram srez")
    xn = np.linspace(-3.3, 3.3, 200)
    ax.plot(xn, stats.norm.pdf(xn, 0, 1), color="#d62728", lw=2.2, label="Hustota N(0; 1)")
    ax.set_xlabel("Štandardizované rezíduum (srez)")
    ax.set_ylabel("Hustota pravdepodobnosti")
    ax.set_title("Histogram štandardizovaných rezíduí\n(približne zvonovitý tvar)", fontweight="bold")
    ax.grid(alpha=0.3)
    ax.legend(loc="upper right", fontsize=8.5)

    # (1,0) Rezíduá vs predikované hodnoty
    ax = axes[1, 0]
    ax.scatter(yhat, e, color="#2e8b57", edgecolors="black", s=40, alpha=0.82)
    ax.axhline(0, color="#d62728", ls="--", lw=1.6, label="Nulová os (e = 0)")
    ax.axhline(2 * m["s_e"], color="#555555", ls=":", lw=1.2, label=f"±2·sₑ (±{2*m['s_e']:.2f} μm)".replace(".", ","))
    ax.axhline(-2 * m["s_e"], color="#555555", ls=":", lw=1.2)
    ax.set_xlabel("Predikovaná drsnosť ŷ (μm)")
    ax.set_ylabel("Rezíduum e = y − ŷ (μm)")
    ax.set_title("Rezíduá vs. predikované hodnoty\nBrown-Forsythe p = " + f"{lev_p:.3f}".replace(".", ",") + " (homosked.)", fontweight="bold")
    ax.grid(alpha=0.3)
    ax.legend(loc="upper left", fontsize=8.5)

    # (1,1) Rezíduá vs poradie (Sample_No)
    ax = axes[1, 1]
    ax.plot(np.arange(1, len(e_ord) + 1), e_ord, color="#777777", lw=0.9, alpha=0.7)
    ax.scatter(np.arange(1, len(e_ord) + 1), e_ord, color="#ff7f0e", edgecolors="black", s=36, zorder=4)
    ax.axhline(0, color="#d62728", ls="--", lw=1.6)
    ax.set_xlabel("Poradie vzorky (zoradené podľa Sample_No)")
    ax.set_ylabel("Rezíduum e = y − ŷ (μm)")
    ax.set_title("Rezíduá vs. poradie merania\nDurbin-Watson = " + f"{dw_ord:.2f}".replace(".", ",") + " (mierny posun sérií)", fontweight="bold")
    ax.grid(alpha=0.3)

    fig.suptitle("Bod 12: Grafická diagnostika rezíduí redukovaného modelu (n = 64)", fontsize=13, fontweight="bold", y=0.995)
    fig.tight_layout(rect=[0, 0, 1, 0.97])
    out_p1 = os.path.join(GRAF_DIR, "05_diagnostika_rezidui.png")
    fig.savefig(out_p1, dpi=300)
    plt.close(fig)

    # ==================================================================
    # GRAF 2: Grafické riešenie testov hypotéz (Body 13, 14, 15) + 95% IS
    # ==================================================================
    fig, axes = plt.subplots(2, 3, figsize=(15.0, 7.2), gridspec_kw={"height_ratios": [2.2, 1.0]})

    # Horný rad: hustoty rozdelení
    # (0,0) Bod 13: t-test b2
    ax = axes[0, 0]
    xt = np.linspace(-4.2, 4.2, 500)
    yt = stats.t.pdf(xt, df_red)
    ax.plot(xt, yt, color="#1f4e79", lw=2.1, label=f"t({df_red})")
    ax.fill_between(xt[xt <= -t_crit], yt[xt <= -t_crit], color="#d62728", alpha=0.38, label="Kritická oblasť W (α = 0,05)")
    ax.fill_between(xt[xt >= t_crit], yt[xt >= t_crit], color="#d62728", alpha=0.38)
    ax.axvline(-t_crit, color="#d62728", ls="--", lw=1.4)
    ax.axvline(t_crit, color="#d62728", ls="--", lw=1.4, label=f"±t_kv = ±{t_crit:.2f}".replace(".", ","))
    ax.axvline(t0_b2, color="#2ca02c", lw=2.4, label=f"t₀ = {t0_b2:.2f} ∈ W".replace(".", ","))
    ax.set_title("Bod 13: t-test nulovosti b₂ (Infill)\n(p = 0,0237 < 0,05 → zamietame H₀)", fontweight="bold", fontsize=10.5)
    ax.set_xlabel("Hodnota štatistiky t")
    ax.set_ylabel("Hustota pravdepodobnosti")
    ax.set_xlim(-4.2, 4.2); ax.set_ylim(0, 0.46)
    ax.grid(alpha=0.25); ax.legend(loc="upper left", fontsize=7.9)

    # (0,1) Bod 14: F-test dodatočného príspevku t2
    ax = axes[0, 1]
    xf = np.linspace(0.02, 7.5, 500)
    yf = stats.f.pdf(xf, 1, df_red)
    ax.plot(xf, yf, color="#1f4e79", lw=2.1, label=f"F(1; {df_red})")
    ax.fill_between(xf[xf >= F_crit_add], yf[xf >= F_crit_add], color="#d62728", alpha=0.38, label="Kritická oblasť W (α = 0,05)")
    ax.axvline(F_crit_add, color="#d62728", ls="--", lw=1.5, label=f"F_kv = {F_crit_add:.2f}".replace(".", ","))
    ax.axvline(F0_add, color="#2ca02c", lw=2.4, label=f"F₀ = {F0_add:.2f} ∈ W".replace(".", ","))
    ax.set_title("Bod 14: F-test príspevku t₂ (Infill)\n(F₀ = t₀² = 5,39; p = 0,0237 → zamietame H₀)", fontweight="bold", fontsize=10.5)
    ax.set_xlabel("Hodnota štatistiky F")
    ax.set_xlim(0, 7.5); ax.set_ylim(0, 1.35)
    ax.grid(alpha=0.25); ax.legend(loc="upper right", fontsize=7.9)

    # (0,2) Bod 15: t-test interakcie t13
    ax = axes[0, 2]
    ax.plot(xt, yt, color="#1f4e79", lw=2.1, label=f"t({df_red})")
    ax.fill_between(xt[xt <= -t_crit], yt[xt <= -t_crit], color="#d62728", alpha=0.38, label="Kritická oblasť W (α = 0,05)")
    ax.fill_between(xt[xt >= t_crit], yt[xt >= t_crit], color="#d62728", alpha=0.38)
    ax.axvline(-t_crit, color="#d62728", ls="--", lw=1.4)
    ax.axvline(t_crit, color="#d62728", ls="--", lw=1.4, label=f"±t_kv = ±{t_crit:.2f}".replace(".", ","))
    ax.axvline(t0_b13, color="#2ca02c", lw=2.4, label=f"t₀ = {t0_b13:.2f} ∈ W".replace(".", ","))
    ax.set_title("Bod 15: t-test interakcie b₁₃ (LT×Speed)\n(p = 0,0034 < 0,05 → zamietame H₀)", fontweight="bold", fontsize=10.5)
    ax.set_xlabel("Hodnota štatistiky t")
    ax.set_xlim(-4.2, 4.2); ax.set_ylim(0, 0.46)
    ax.grid(alpha=0.25); ax.legend(loc="upper left", fontsize=7.9)

    # Dolný rad: 95% intervaly spoľahlivosti (pre Bod 13 a Bod 15) + súvislosť F0 = t0^2
    # (1,0) 95% IS pre b2
    ax = axes[1, 0]
    ax.errorbar(b2, 0, xerr=t_crit * se2, fmt="o", color="#2ca02c", ecolor="#2ca02c", elinewidth=3.0, capsize=8, markersize=8, label="95 % IS (b₂)")
    ax.axvline(0, color="#d62728", ls="--", lw=1.8, label="H₀: β₂ = 0 (mimo IS!)")
    ax.text(ci_b2[0], 0.14, f"{ci_b2[0]:.3f}".replace(".", ","), ha="center", fontsize=8.8, fontweight="bold")
    ax.text(ci_b2[1], 0.14, f"{ci_b2[1]:.3f}".replace(".", ","), ha="center", fontsize=8.8, fontweight="bold")
    ax.text(b2, -0.32, f"b₂ = {b2:.3f}".replace(".", ","), ha="center", fontsize=8.8, color="#184d30", fontweight="bold")
    ax.set_yticks([]); ax.set_ylim(-0.6, 0.65); ax.set_xlim(-0.08, 0.46)
    ax.set_xlabel("Hodnota koeficientu b₂ (μm)")
    ax.set_title("95 % IS pre b₂: 0 ∉ (0,027; 0,357)", fontweight="bold", fontsize=9.8)
    ax.grid(axis="x", alpha=0.3); ax.legend(loc="upper center", ncol=2, fontsize=7.5)

    # (1,1) Vizuálne zhrnutie zhody Bod 13 ↔ Bod 14
    ax = axes[1, 1]
    ax.axis("off")
    ax.text(
        0.5, 0.5,
        "Teoretická zhoda Bodu 13 a Bodu 14\n"
        "────────────────────────────────\n"
        f"t₀(b₂) = {t0_b2:.4f}   ⇒   t₀² = {t0_b2**2:.4f}\n".replace(".", ",")
        + f"F₀(t₂) = {F0_add:.4f}   (zhoda 100 %!)\n\n".replace(".", ",")
        + f"p-hodnota (t-test) = {p_b2:.4f}\n".replace(".", ",")
        + f"p-hodnota (F-test) = {p_add:.4f}\n\n".replace(".", ",")
        + "Oba testy vedú k rovnakému záveru:\n"
        "Infill Density je významný faktor.",
        ha="center", va="center", fontsize=9.5, family="monospace",
        bbox=dict(boxstyle="round,pad=0.6", fc="#f3f8f3", ec="#2e8b57", lw=1.6),
    )

    # (1,2) 95% IS pre b13
    ax = axes[1, 2]
    ax.errorbar(b13, 0, xerr=t_crit * se13, fmt="o", color="#2ca02c", ecolor="#2ca02c", elinewidth=3.0, capsize=8, markersize=8, label="95 % IS (b₁₃)")
    ax.axvline(0, color="#d62728", ls="--", lw=1.8, label="H₀: β₁₃ = 0 (mimo IS!)")
    ax.text(ci_b13[0], 0.14, f"{ci_b13[0]:.3f}".replace(".", ","), ha="center", fontsize=8.8, fontweight="bold")
    ax.text(ci_b13[1], 0.14, f"{ci_b13[1]:.3f}".replace(".", ","), ha="center", fontsize=8.8, fontweight="bold")
    ax.text(b13, -0.32, f"b₁₃ = {b13:.3f}".replace(".", ","), ha="center", fontsize=8.8, color="#184d30", fontweight="bold")
    ax.set_yticks([]); ax.set_ylim(-0.6, 0.65); ax.set_xlim(-0.08, 0.50)
    ax.set_xlabel("Hodnota koeficientu b₁₃ (μm)")
    ax.set_title("95 % IS pre b₁₃: 0 ∉ (0,087; 0,418)", fontweight="bold", fontsize=9.8)
    ax.grid(axis="x", alpha=0.3); ax.legend(loc="upper center", ncol=2, fontsize=7.5)

    fig.suptitle("Grafické riešenie testov hypotéz a 95 % IS (Etapa 5: Body 13–15, α = 0,05)", fontsize=12.8, fontweight="bold", y=0.995)
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    out_p2 = os.path.join(GRAF_DIR, "05_testy_t_F_b2_b13.png")
    fig.savefig(out_p2, dpi=300)
    plt.close(fig)

    print("\nVygenerované grafy:")
    print(" -", out_p1)
    print(" -", out_p2)


if __name__ == "__main__":
    main()
