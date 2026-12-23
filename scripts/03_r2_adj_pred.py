#!/usr/bin/env python3
"""
Etapa 3 (Body 6, 7, 8):
- Bod 6: Index determinácie R^2 redukovaného modelu + nevysvetlená variabilita
- Bod 7: Porovnanie upraveného indexu determinácie Adj R^2 (plný vs. redukovaný)
- Bod 8: Predikčná kvalita modelu — leverage h_ii, PRESS a R^2_pred (aj porovnanie s plným)
"""

import os
import csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_CSV = os.path.join(BASE_DIR, "data", "01_faktory_2na3_64.csv")
GRAF_DIR = os.path.join(BASE_DIR, "grafy")


def load_factorial():
    with open(DATA_CSV, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter=";"))
    t1 = np.array([float(r["t1"]) for r in rows])
    t2 = np.array([float(r["t2"]) for r in rows])
    t3 = np.array([float(r["t3"]) for r in rows])
    y = np.array([float(r["y_Ra_um"]) for r in rows])
    return t1, t2, t3, y


def metrics(X: np.ndarray, y: np.ndarray):
    n, p = X.shape  # p vrátane b0, k = p - 1 prediktorov
    k = p - 1
    df = n - p
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    yhat = X @ b
    e = y - yhat
    sse = float(np.sum(e ** 2))
    sst = float(np.sum((y - np.mean(y)) ** 2))
    ssr = sst - sse
    r2 = ssr / sst
    adj_r2 = 1.0 - (1.0 - r2) * (n - 1) / df
    s_e = float(np.sqrt(sse / df))
    r_mult = float(np.sqrt(r2))

    # Hat matrix a PRESS (leave-one-out)
    H = X @ np.linalg.inv(X.T @ X) @ X.T
    h = np.diag(H)
    e_loo = e / (1.0 - h)
    press = float(np.sum(e_loo ** 2))
    r2_pred = 1.0 - press / sst

    # Nezávislá hrubá skúška PRESS cez 64-krát prepočítanú regresiu bez i-teho bodu
    press_brute = 0.0
    for i in range(n):
        mask = np.ones(n, dtype=bool)
        mask[i] = False
        bi, *_ = np.linalg.lstsq(X[mask], y[mask], rcond=None)
        yi_pred = float(X[i] @ bi)
        press_brute += (y[i] - yi_pred) ** 2

    return {
        "n": n, "p": p, "k": k, "df": df,
        "ssr": ssr, "sse": sse, "sst": sst,
        "r_mult": r_mult, "r2": r2, "adj_r2": adj_r2,
        "s_e": s_e, "h": h, "e": e, "e_loo": e_loo,
        "press": press, "press_brute": press_brute, "r2_pred": r2_pred,
        "yhat": yhat,
    }


def main():
    os.makedirs(GRAF_DIR, exist_ok=True)
    t1, t2, t3, y = load_factorial()

    X_full = np.column_stack([np.ones_like(t1), t1, t2, t3, t1 * t2, t1 * t3, t2 * t3, t1 * t2 * t3])
    X_red = np.column_stack([np.ones_like(t1), t1, t2, t3, t1 * t3])

    mf = metrics(X_full, y)
    mr = metrics(X_red, y)

    print("=" * 80)
    print("POROVNANIE KVALITY MODELOV (Body 6, 7, 8)")
    print("=" * 80)
    print(f"{'Štatistika':<28} | {'Plný model (k=7)':>18} | {'Redukovaný (k=4)':>18} | {'Rozdiel (red-plný)':>18}")
    print("-" * 80)
    for label, key in [
        ("Počet pozorovaní n", "n"),
        ("Počet prediktorov k", "k"),
        ("Stupne voľnosti df = n-k-1", "df"),
        ("SSR (vysvetlená SS)", "ssr"),
        ("SSE (reziduálna SS)", "sse"),
        ("SST (celková SS)", "sst"),
        ("Chyba modelu s_e (μm)", "s_e"),
        ("Multiple R", "r_mult"),
        ("R² (index determinácie)", "r2"),
        ("Adjusted R² (upravený)", "adj_r2"),
        ("PRESS (predikčná SS)", "press"),
        ("Predicted R² (predikčný)", "r2_pred"),
    ]:
        vf, vr = mf[key], mr[key]
        if key in ("n", "k", "df"):
            print(f"{label:<28} | {vf:18d} | {vr:18d} | {vr - vf:+18d}")
        else:
            print(f"{label:<28} | {vf:18.6f} | {vr:18.6f} | {vr - vf:+18.6f}")

    print("-" * 80)
    print(f"Skúška PRESS (vzorec vs. 64× LOO) – plný:       rozdiel = {abs(mf['press'] - mf['press_brute']):.2e}")
    print(f"Skúška PRESS (vzorec vs. 64× LOO) – redukovaný: rozdiel = {abs(mr['press'] - mr['press_brute']):.2e}")
    print(f"Leverage h_ii – plný model:       min={mf['h'].min():.6f}, max={mf['h'].max():.6f} (= p/n = 8/64 = {8/64:.6f})")
    print(f"Leverage h_ii – redukovaný model: min={mr['h'].min():.6f}, max={mr['h'].max():.6f} (= p/n = 5/64 = {5/64:.6f})")
    print(f"Rozdiel R² - R²_pred (redukovaný) = {mr['r2'] - mr['r2_pred']:.6f} ({(mr['r2'] - mr['r2_pred'])*100:.2f} p. b.)")
    print(f"Rozdiel Adj R² - R²_pred (reduk.) = {mr['adj_r2'] - mr['r2_pred']:.6f} ({(mr['adj_r2'] - mr['r2_pred'])*100:.2f} p. b.)")

    # Vzorový prvý riadok pre kontrolu v LibreOffice Calc
    print("\nKontrola prvého riadku (redukovaný model):")
    print(f"  y₁={y[0]:.6f}, ŷ₁={mr['yhat'][0]:.6f}, e₁={mr['e'][0]:.6f}, h₁₁={mr['h'][0]:.6f}, e_(1)={mr['e_loo'][0]:.6f}, e_(1)²={mr['e_loo'][0]**2:.6f}")

    # Porovnávací stĺpcový graf R², Adj R², Pred R²
    fig, ax = plt.subplots(figsize=(8.0, 4.9))
    labels = ["R²\n(Bod 6)", "Adjusted R²\n(Bod 7)", "Predicted R²\n(Bod 8)"]
    vals_full = [mf["r2"] * 100, mf["adj_r2"] * 100, mf["r2_pred"] * 100]
    vals_red = [mr["r2"] * 100, mr["adj_r2"] * 100, mr["r2_pred"] * 100]

    x = np.arange(len(labels))
    w = 0.34
    b1 = ax.bar(x - w / 2, vals_full, width=w, color="#7fa8d4", edgecolor="#2b4c7e", label="Plný model (k = 7 členov)")
    b2 = ax.bar(x + w / 2, vals_red, width=w, color="#2e8b57", edgecolor="#184d30", label="Redukovaný model (k = 4 členy)")

    for bars in (b1, b2):
        for bar in bars:
            hval = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2, hval + 0.18,
                f"{hval:.2f} %".replace(".", ","),
                ha="center", va="bottom", fontsize=9.5, fontweight="bold",
            )

    ax.set_ylim(88, 95.5)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=10.5, fontweight="bold")
    ax.set_ylabel("Vysvetlená variabilita (%)", fontsize=10.5)
    ax.set_title("Porovnanie kvality plného a redukovaného modelu (Body 6–8)", fontsize=12, fontweight="bold", pad=12)
    ax.grid(axis="y", alpha=0.35, linestyle="--")
    ax.legend(loc="lower left", fontsize=9.5)
    fig.tight_layout()
    out_png = os.path.join(GRAF_DIR, "03_porovnanie_R2.png")
    fig.savefig(out_png, dpi=300)
    plt.close(fig)
    print("\nGraf uložený:", out_png)


if __name__ == "__main__":
    main()
