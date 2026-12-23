#!/usr/bin/env python3
"""
Etapa 4 (Body 9, 10, 11):
- Bod 9: Celkový F-test štatistickej významnosti redukovaného modelu (n = 64)
- Bod 10: Test Lack of Fit (64 rohových + 7 centrových bodov = 71 meraní)
- Bod 11: Test krivosti (porovnanie priemeru rohov vs. centrového bodu)
+ grafické riešenie všetkých troch Fisherových F-testov.
"""

import os
import csv
from collections import defaultdict
import numpy as np
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FACT_CSV = os.path.join(BASE_DIR, "data", "01_faktory_2na3_64.csv")
CENT_CSV = os.path.join(BASE_DIR, "data", "02_centrove_body_7.csv")
GRAF_DIR = os.path.join(BASE_DIR, "grafy")


def load_csv(path: str):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter=";"))
    t1 = np.array([float(r["t1"]) for r in rows])
    t2 = np.array([float(r["t2"]) for r in rows])
    t3 = np.array([float(r["t3"]) for r in rows])
    y = np.array([float(r["y_Ra_um"]) for r in rows])
    return t1, t2, t3, y


def pure_error_by_point(t1, t2, t3, y):
    groups = defaultdict(list)
    for a, b, c, yi in zip(t1, t2, t3, y):
        groups[(a, b, c)].append(yi)
    ss_pe = 0.0
    df_pe = 0
    rows = []
    for k in sorted(groups.keys(), key=lambda z: (z[2], z[1], z[0])):
        vals = np.array(groups[k])
        n_i = len(vals)
        mean_i = float(np.mean(vals))
        ss_i = float(np.sum((vals - mean_i) ** 2))
        df_i = n_i - 1
        ss_pe += ss_i
        df_pe += df_i
        rows.append((k, n_i, mean_i, ss_i, df_i))
    return ss_pe, df_pe, rows


def main():
    os.makedirs(GRAF_DIR, exist_ok=True)
    alpha = 0.05

    t1f, t2f, t3f, yf = load_csv(FACT_CSV)
    t1c, t2c, t3c, yc = load_csv(CENT_CSV)

    # ------------------------------------------------------------------
    # BOD 9: Celkový F-test významnosti redukovaného modelu (n = 64)
    # ------------------------------------------------------------------
    X_f = np.column_stack([np.ones_like(t1f), t1f, t2f, t3f, t1f * t3f])
    b_f, *_ = np.linalg.lstsq(X_f, yf, rcond=None)
    yhat_f = X_f @ b_f
    sse_f = float(np.sum((yf - yhat_f) ** 2))
    sst_f = float(np.sum((yf - np.mean(yf)) ** 2))
    ssr_f = sst_f - sse_f
    df1_9 = 4          # k = 4 prediktory
    df2_9 = 64 - 5     # n - k - 1 = 59
    ms_r9 = ssr_f / df1_9
    ms_e9 = sse_f / df2_9
    F0_9 = ms_r9 / ms_e9
    Fkv_9 = float(stats.f.ppf(1.0 - alpha, df1_9, df2_9))
    p_9 = float(stats.f.sf(F0_9, df1_9, df2_9))

    print("=" * 82)
    print("BOD 9: CELKOVÝ F-TEST VÝZNAMNOSTI REDUKOVANÉHO MODELU (n = 64, alpha = 0,05)")
    print("-" * 82)
    print(f"  SSR = {ssr_f:.6f}  | df₁ = {df1_9}  | MS_R = {ms_r9:.6f}")
    print(f"  SSE = {sse_f:.6f}  | df₂ = {df2_9} | MS_E = {ms_e9:.6f}")
    print(f"  SST = {sst_f:.6f}  | df_tot = 63")
    print(f"  F₀ = {F0_9:.6f} | F_kv({df1_9};{df2_9};0.95) = {Fkv_9:.6f} | p = {p_9:.6e}")
    print(f"  Záver: {'ZAMIETAME H₀ (model je významný)' if F0_9 > Fkv_9 else 'NEZAMIETAME H₀'}")

    # ------------------------------------------------------------------
    # Spoločné dáta (64 rohových + 7 centrových = 71) pre Body 10 a 11
    # ------------------------------------------------------------------
    t1_all = np.concatenate([t1f, t1c])
    t2_all = np.concatenate([t2f, t2c])
    t3_all = np.concatenate([t3f, t3c])
    y_all = np.concatenate([yf, yc])

    ss_pe, df_pe, pe_rows = pure_error_by_point(t1_all, t2_all, t3_all, y_all)
    ms_pe = ss_pe / df_pe

    print("\n" + "=" * 82)
    print("ROZKLAD ČISTEJ CHYBY (PURE ERROR) — 8 rohov + centrový bod (n = 71)")
    print("-" * 82)
    ss_pe_corners = 0.0
    for k, n_i, mean_i, ss_i, df_i in pe_rows:
        tag = "CP" if k == (0.0, 0.0, 0.0) else "roh"
        if tag == "roh":
            ss_pe_corners += ss_i
        print(f"  {tag:3s} ({k[0]:+2.0f},{k[1]:+2.0f},{k[2]:+2.0f}) | n={n_i} | df={df_i} | mean={mean_i:.6f} | SS_PE_i={ss_i:.6f}")
    ss_pe_cp = ss_pe - ss_pe_corners
    print(f"  Spolu rohy (8×7): df = 56 | SS_PE_rohy = {ss_pe_corners:.6f}")
    print(f"  Centrový bod (7-1): df = 6 | SS_PE_CP   = {ss_pe_cp:.6f}")
    print(f"  CELKOVÁ PURE ERROR: df_PE = {df_pe} | SS_PE = {ss_pe:.6f} | MS_PE = {ms_pe:.6f}")

    # ------------------------------------------------------------------
    # BOD 10: Test Lack of Fit (redukovaný model na 71 meraniach)
    # ------------------------------------------------------------------
    X_all = np.column_stack([np.ones_like(t1_all), t1_all, t2_all, t3_all, t1_all * t3_all])
    b_all, *_ = np.linalg.lstsq(X_all, y_all, rcond=None)
    yhat_all = X_all @ b_all
    sse_all = float(np.sum((y_all - yhat_all) ** 2))
    sst_all = float(np.sum((y_all - np.mean(y_all)) ** 2))
    ssr_all = sst_all - sse_all
    df_res_all = len(y_all) - 5  # 66

    ss_lof = sse_all - ss_pe
    df_lof = df_res_all - df_pe  # 4 (3 vyhodené interakcie + 1 krivosť)
    ms_lof = ss_lof / df_lof
    F0_10 = ms_lof / ms_pe
    Fkv_10 = float(stats.f.ppf(1.0 - alpha, df_lof, df_pe))
    p_10 = float(stats.f.sf(F0_10, df_lof, df_pe))

    print("\n" + "=" * 82)
    print("BOD 10: TEST LACK OF FIT (redukovaný model, n = 71, alpha = 0,05)")
    print("-" * 82)
    print(f"  b (71 meraní): b₀={b_all[0]:.6f}, b₁={b_all[1]:.6f}, b₂={b_all[2]:.6f}, b₃={b_all[3]:.6f}, b₁₃={b_all[4]:.6f}")
    print(f"  SSR_all = {ssr_all:.6f} | df = 4  | MS_R = {ssr_all/4:.6f}")
    print(f"  SSE_all = {sse_all:.6f} | df = {df_res_all} | MS_E = {sse_all/df_res_all:.6f}")
    print(f"    ├─ SS_LOF = {ss_lof:.6f} | df_LOF = {df_lof}  | MS_LOF = {ms_lof:.6f}")
    print(f"    └─ SS_PE  = {ss_pe:.6f} | df_PE  = {df_pe} | MS_PE  = {ms_pe:.6f}")
    print(f"  F₀ = {F0_10:.6f} | F_kv({df_lof};{df_pe};0.95) = {Fkv_10:.6f} | p = {p_10:.6f}")
    print(f"  Záver: {'ZAMIETAME H₀ (LOF)' if F0_10 > Fkv_10 else 'NEZAMIETAME H₀ (model je adekvátny, No LOF)'}")

    # ------------------------------------------------------------------
    # BOD 11: Test krivosti (8 rohov × 8 = 64 vs. CP = 7)
    # ------------------------------------------------------------------
    n_F = len(yf)
    n_C = len(yc)
    ybar_F = float(np.mean(yf))
    ybar_C = float(np.mean(yc))
    ss_cpq = (n_F * n_C * (ybar_F - ybar_C) ** 2) / (n_F + n_C)
    F0_11 = (ss_cpq / 1.0) / ms_pe
    Fkv_11 = float(stats.f.ppf(1.0 - alpha, 1, df_pe))
    p_11 = float(stats.f.sf(F0_11, 1, df_pe))

    # Doplnková kontrola: len voči SS_PE v samotných centrových bodoch (df = 6)
    ms_pe_cp = ss_pe_cp / (n_C - 1)
    F0_11_cp = ss_cpq / ms_pe_cp
    p_11_cp = float(stats.f.sf(F0_11_cp, 1, n_C - 1))

    # Kontrola presného rozkladu SS_LOF = SS_vyhodené_interakcie + SS_CPQ!
    ss_omitted = sse_f - ss_pe_corners  # 25.811228 - 24.328791 = 1.482437
    print("\n" + "=" * 82)
    print("BOD 11: TEST KRIVOSTI (n_F = 64, n_C = 7, alpha = 0,05)")
    print("-" * 82)
    print(f"  ȳ_F = {ybar_F:.6f} μm | ȳ_C = {ybar_C:.6f} μm | rozdiel = {ybar_F - ybar_C:.6f} μm")
    print(f"  SS_CPQ = {ss_cpq:.6f} | df = 1")
    print(f"  SS_PE  = {ss_pe:.6f} | df_PE = {df_pe} | MS_PE = {ms_pe:.6f}")
    print(f"  F₀ = {F0_11:.6f} | F_kv(1;{df_pe};0.95) = {Fkv_11:.6f} | p = {p_11:.6f}")
    print(f"  (Doplnková kontrola len s PE z CP, df=6: MS_PE_CP={ms_pe_cp:.6f}, F₀={F0_11_cp:.6f}, p={p_11_cp:.6f})")
    print(f"  Krásny súčet: SS_vyhodené_interakcie ({ss_omitted:.6f}) + SS_CPQ ({ss_cpq:.6f}) = {ss_omitted + ss_cpq:.6f}  vs. SS_LOF = {ss_lof:.6f}")
    print(f"  Záver: {'ZAMIETAME H₀ (prítomná krivosť)' if F0_11 > Fkv_11 else 'NEZAMIETAME H₀ (kvadratické členy nie sú potrebné)'}")

    # ------------------------------------------------------------------
    # GRAFICKÉ RIEŠENIE VŠETKÝCH 3 F-TESTOV (vyžadované v Poznámke zadania!)
    # ------------------------------------------------------------------
    fig, axes = plt.subplots(1, 3, figsize=(15.0, 4.6))

    # Panel 1: Bod 9 (Celkový F-test) — F0 = 195.88 leží ďaleko vpravo od F_kv = 2.53
    ax = axes[0]
    x1 = np.linspace(0.01, 5.5, 400)
    y1 = stats.f.pdf(x1, df1_9, df2_9)
    ax.plot(x1, y1, color="#1f4e79", lw=2.1, label=f"F({df1_9}; {df2_9})")
    xw1 = np.linspace(Fkv_9, 5.5, 200)
    ax.fill_between(xw1, stats.f.pdf(xw1, df1_9, df2_9), color="#d62728", alpha=0.35, label=f"Kritická oblasť W (α = 0,05)")
    ax.axvline(Fkv_9, color="#d62728", ls="--", lw=1.6, label=f"F_kv = {Fkv_9:.2f}".replace(".", ","))
    ax.annotate(
        f"F₀ = {F0_9:.2f} ∈ W\n(ďaleko vpravo →\nzamietame H₀)".replace(".", ","),
        xy=(5.45, 0.06), xytext=(2.95, 0.36),
        arrowprops=dict(arrowstyle="->", color="#b00000", lw=1.8),
        fontsize=9.2, fontweight="bold", color="#b00000",
        bbox=dict(boxstyle="round,pad=0.3", fc="#fff2f2", ec="#d62728"),
    )
    ax.set_title("Bod 9: Celkový F-test modelu\n(p = 2,45×10⁻³³ < 0,05)", fontweight="bold", fontsize=10.5)
    ax.set_xlabel("Hodnota štatistiky F")
    ax.set_ylabel("Hustota pravdepodobnosti f(F)")
    ax.set_xlim(0, 5.5); ax.set_ylim(0, 0.85)
    ax.grid(alpha=0.25)
    ax.legend(loc="upper right", fontsize=8.0)

    # Panel 2: Bod 10 (Lack of Fit) — F0 = 0.90 < F_kv = 2.52
    ax = axes[1]
    x2 = np.linspace(0.01, 4.5, 400)
    y2 = stats.f.pdf(x2, df_lof, df_pe)
    ax.plot(x2, y2, color="#1f4e79", lw=2.1, label=f"F({df_lof}; {df_pe})")
    xw2 = np.linspace(Fkv_10, 4.5, 200)
    ax.fill_between(xw2, stats.f.pdf(xw2, df_lof, df_pe), color="#d62728", alpha=0.35, label="Kritická oblasť W (α = 0,05)")
    xp2 = np.linspace(F0_10, 4.5, 200)
    ax.fill_between(xp2, stats.f.pdf(xp2, df_lof, df_pe), color="#2ca02c", alpha=0.14, label=f"p-hodnota = {p_10:.3f}".replace(".", ","))
    ax.axvline(Fkv_10, color="#d62728", ls="--", lw=1.6, label=f"F_kv = {Fkv_10:.2f}".replace(".", ","))
    ax.axvline(F0_10, color="#2ca02c", lw=2.3, label=f"F₀ = {F0_10:.2f} ∉ W".replace(".", ","))
    ax.set_title("Bod 10: Test Lack of Fit\n(Nezamietame H₀ → No LOF)", fontweight="bold", fontsize=10.5)
    ax.set_xlabel("Hodnota štatistiky F")
    ax.set_xlim(0, 4.5); ax.set_ylim(0, 0.85)
    ax.grid(alpha=0.25)
    ax.legend(loc="upper right", fontsize=8.0)

    # Panel 3: Bod 11 (Test krivosti) — F0 = 0.17 < F_kv = 4.00
    ax = axes[2]
    x3 = np.linspace(0.02, 6.0, 400)
    y3 = stats.f.pdf(x3, 1, df_pe)
    ax.plot(x3, y3, color="#1f4e79", lw=2.1, label=f"F(1; {df_pe})")
    xw3 = np.linspace(Fkv_11, 6.0, 200)
    ax.fill_between(xw3, stats.f.pdf(xw3, 1, df_pe), color="#d62728", alpha=0.35, label="Kritická oblasť W (α = 0,05)")
    xp3 = np.linspace(F0_11, 6.0, 200)
    ax.fill_between(xp3, stats.f.pdf(xp3, 1, df_pe), color="#2ca02c", alpha=0.14, label=f"p-hodnota = {p_11:.3f}".replace(".", ","))
    ax.axvline(Fkv_11, color="#d62728", ls="--", lw=1.6, label=f"F_kv = {Fkv_11:.2f}".replace(".", ","))
    ax.axvline(F0_11, color="#2ca02c", lw=2.3, label=f"F₀ = {F0_11:.2f} ∉ W".replace(".", ","))
    ax.set_title("Bod 11: Test krivosti\n(Nezamietame H₀ → lineárny stačí)", fontweight="bold", fontsize=10.5)
    ax.set_xlabel("Hodnota štatistiky F")
    ax.set_xlim(0, 6.0); ax.set_ylim(0, 1.45)
    ax.grid(alpha=0.25)
    ax.legend(loc="upper right", fontsize=8.0)

    fig.suptitle("Grafické riešenie Fisherových F-testov (Etapa 4, α = 0,05)", fontsize=12.8, fontweight="bold", y=1.01)
    fig.tight_layout()
    out_png = os.path.join(GRAF_DIR, "04_F_testy_graficke_riesenie.png")
    fig.savefig(out_png, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("\nGraf uložený:", out_png)


if __name__ == "__main__":
    main()
