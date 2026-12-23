#!/usr/bin/env python3
"""
Etapa 2 (Body 2, 3, 4, 5):
- Bod 2: Odhad koeficientov plného lineárneho 2^3 modelu MNŠ (maticovo aj OLS)
- Bod 3: Rozhodnutie o vylúčení nevýznamných členov (alpha = 0,05) a kontrola hierarchickosti
- Bod 4: Redukovaný transformovaný model (kódované jednotky)
- Bod 5: Prevod do pôvodných (nekódovaných) fyzikálnych jednotiek + overenie zhody
"""

import os
import csv
import numpy as np
from scipy import stats

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_CSV = os.path.join(BASE_DIR, "data", "01_faktory_2na3_64.csv")


def load_factorial():
    with open(DATA_CSV, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter=";"))
    x1 = np.array([float(r["x1_LT_mm"]) for r in rows])
    x2 = np.array([float(r["x2_Infill_pct"]) for r in rows])
    x3 = np.array([float(r["x3_Speed_mms"]) for r in rows])
    t1 = np.array([float(r["t1"]) for r in rows])
    t2 = np.array([float(r["t2"]) for r in rows])
    t3 = np.array([float(r["t3"]) for r in rows])
    y = np.array([float(r["y_Ra_um"]) for r in rows])
    return x1, x2, x3, t1, t2, t3, y


def ols_table(X: np.ndarray, y: np.ndarray, names: list[str], alpha: float = 0.05):
    n, p = X.shape
    df = n - p
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    yhat = X @ b
    resid = y - yhat
    sse = float(np.sum(resid ** 2))
    sst = float(np.sum((y - np.mean(y)) ** 2))
    ssr = sst - sse
    mse = sse / df
    s_e = float(np.sqrt(mse))
    cov = mse * np.linalg.inv(X.T @ X)
    se = np.sqrt(np.diag(cov))
    t_stat = b / se
    p_val = 2.0 * stats.t.sf(np.abs(t_stat), df)
    t_crit = float(stats.t.ppf(1.0 - alpha / 2.0, df))
    ci_lo = b - t_crit * se
    ci_hi = b + t_crit * se
    r2 = ssr / sst
    adj_r2 = 1.0 - (1.0 - r2) * (n - 1) / df
    return {
        "n": n, "p": p, "df": df, "b": b, "se": se, "t": t_stat, "p_val": p_val,
        "t_crit": t_crit, "ci_lo": ci_lo, "ci_hi": ci_hi,
        "sse": sse, "ssr": ssr, "sst": sst, "mse": mse, "s_e": s_e,
        "r2": r2, "adj_r2": adj_r2, "names": names,
    }


def print_table(title: str, res: dict):
    print("=" * 98)
    print(f"{title}  (n={res['n']}, df_err={res['df']}, s_e={res['s_e']:.6f}, t_crit(0.05)={res['t_crit']:.6f})")
    print(f"R2={res['r2']:.6f} | Adj_R2={res['adj_r2']:.6f} | SSR={res['ssr']:.6f} | SSE={res['sse']:.6f} | SST={res['sst']:.6f}")
    print("-" * 98)
    print(f"{'Člen':<10} | {'Koef. b':>10} | {'SE(b)':>9} | {'t-stat':>9} | {'p-hodnota':>11} | {'95% IS dolný':>12} | {'95% IS horný':>12} | Významný")
    print("-" * 98)
    for nm, bi, sei, ti, pi, lo, hi in zip(
        res["names"], res["b"], res["se"], res["t"], res["p_val"], res["ci_lo"], res["ci_hi"]
    ):
        sig = "ÁNO" if pi < 0.05 else "NIE"
        print(f"{nm:<10} | {bi:10.6f} | {sei:9.6f} | {ti:9.4f} | {pi:11.6e} | {lo:12.6f} | {hi:12.6f} | {sig}")


def main():
    x1, x2, x3, t1, t2, t3, y = load_factorial()

    # 1. Plný lineárny model 2^3 (8 členov)
    X_full = np.column_stack([
        np.ones_like(t1), t1, t2, t3, t1 * t2, t1 * t3, t2 * t3, t1 * t2 * t3
    ])
    names_full = ["b0", "t1 (LT)", "t2 (Inf)", "t3 (Spd)", "t1*t2", "t1*t3", "t2*t3", "t1*t2*t3"]

    # Overenie ortogonálneho vzorca b = (1 / 64) * X^T Y
    b_orth = (X_full.T @ y) / len(y)
    res_full = ols_table(X_full, y, names_full)
    max_diff = float(np.max(np.abs(b_orth - res_full["b"])))
    print(f"Kontrola (1/64)*X^T*Y vs OLS lstsq: max rozdiel = {max_diff:.2e}\n")

    print_table("PLNÝ MODEL 2^3 (Bod 2 a 3)", res_full)

    # 2. Redukovaný hierarchický model: b0, t1, t2, t3, t1*t3
    keep_idx = [0, 1, 2, 3, 5]
    X_red = X_full[:, keep_idx]
    names_red = [names_full[i] for i in keep_idx]
    res_red = ols_table(X_red, y, names_red)
    print()
    print_table("REDUKOVANÝ HIERARCHICKÝ MODEL (Bod 4)", res_red)

    # Kontrola, že b ostali rovnaké
    same_b = float(np.max(np.abs(res_red["b"] - res_full["b"][keep_idx])))
    print(f"\nKontrola ortogonality (zhoda b pred a po redukcii): max rozdiel = {same_b:.2e}")

    # 3. Prevod do pôvodných (nekódovaných) jednotiek (Bod 5)
    # t1 = (x1 - s1)/l1, t2 = (x2 - s2)/l2, t3 = (x3 - s3)/l3
    s1, l1 = 0.2, 0.1
    s2, l2 = 50.0, 30.0
    s3, l3 = 50.0, 20.0
    b0, b1, b2, b3, b13 = res_red["b"]

    B0 = b0 - b1 * (s1 / l1) - b2 * (s2 / l2) - b3 * (s3 / l3) + b13 * (s1 * s3) / (l1 * l3)
    B1 = b1 / l1 - b13 * s3 / (l1 * l3)
    B2 = b2 / l2
    B3 = b3 / l3 - b13 * s1 / (l1 * l3)
    B13 = b13 / (l1 * l3)

    print("\n" + "=" * 98)
    print("PREPOČET DO PÔVODNÝCH (NEKÓDOVANÝCH) JEDNOTIEK (Bod 5)")
    print("-" * 98)
    print(f"  B0  (konštanta)     = {B0:.6f}")
    print(f"  B1  (pri x1 = LT)   = {B1:.6f}")
    print(f"  B2  (pri x2 = Inf)  = {B2:.6f}")
    print(f"  B3  (pri x3 = Spd)  = {B3:.6f}")
    print(f"  B13 (pri x1 * x3)   = {B13:.6f}")
    print(f"\n  Rovnica: Ra(x1, x2, x3) = {B0:.4f} + {B1:.4f}*x1 + {B2:.6f}*x2 + {B3:.6f}*x3 + {B13:.6f}*x1*x3")

    # Overenie zhody na všetkých 64 bodoch + strede
    yhat_coded = X_red @ res_red["b"]
    yhat_real = B0 + B1 * x1 + B2 * x2 + B3 * x3 + B13 * x1 * x3
    print(f"  Kontrola zhody predikcie (kódovaná vs. pôvodná) na 64 bodoch: max rozdiel = {np.max(np.abs(yhat_coded - yhat_real)):.2e}")
    # Skúška v rohu (1) = (0.1; 20; 30) a v strede (0.2; 50; 50)
    for label, vx1, vx2, vx3 in [("Roh (1) [0.1; 20; 30]", 0.1, 20.0, 30.0), ("Stred CP [0.2; 50; 50]", 0.2, 50.0, 50.0), ("Roh abc [0.3; 80; 70]", 0.3, 80.0, 70.0)]:
        vt1, vt2, vt3 = (vx1 - s1) / l1, (vx2 - s2) / l2, (vx3 - s3) / l3
        yc = b0 + b1 * vt1 + b2 * vt2 + b3 * vt3 + b13 * vt1 * vt3
        yr = B0 + B1 * vx1 + B2 * vx2 + B3 * vx3 + B13 * vx1 * vx3
        print(f"  Skúška {label:25s}: kódovaná = {yc:.6f} μm | pôvodná = {yr:.6f} μm")


if __name__ == "__main__":
    main()
