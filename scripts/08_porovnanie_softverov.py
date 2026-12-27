"""
MMPVE – Bod 21: Porovnanie LibreOffice Calc a Pythonu.

Umiestnenie:
    scripts/08_porovnanie_softverov.py

Vstupy:
    DoE_PLA_Roughness.ods
    data/01_faktory_2na3_64.csv
    data/03_kontrolne_merania_142.csv

Zavislosti:
    numpy
    scipy

Spustenie:
    python scripts/08_porovnanie_softverov.py
"""

import csv
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
from scipy import stats


BASE = Path(__file__).resolve().parent.parent

ODS = BASE / "DoE_PLA_Roughness.ods"
TRAIN = BASE / "data" / "01_faktory_2na3_64.csv"
CONTROL = BASE / "data" / "03_kontrolne_merania_142.csv"

TNS = "urn:oasis:names:tc:opendocument:xmlns:table:1.0"
ONS = "urn:oasis:names:tc:opendocument:xmlns:office:1.0"


def load_csv(path):
    with path.open(
        "r", encoding="utf-8-sig", newline=""
    ) as f:
        return list(csv.DictReader(f, delimiter=";"))


def arrays(rows):
    return tuple(
        np.array([float(r[k]) for r in rows])
        for k in ("t1", "t2", "t3", "y_Ra_um")
    )


def col_number(column_letters):
    n = 0

    for ch in column_letters:
        n = n * 26 + ord(ch) - ord("A") + 1

    return n


def ods_numbers(path, cells):
    """
    Nacita cisla priamo z .ods, bez potreby LibreOffice.

    cells = [(nazov_harku, adresa_bunky), ...]
    """

    lookup = {}

    for sheet_name, address in cells:
        m = re.fullmatch(
            r"([A-Z]+)([1-9][0-9]*)", address
        )

        if m is None:
            raise ValueError(
                f"Nespravna adresa: {address}"
            )

        row_num = int(m.group(2))
        col_num = col_number(m.group(1))

        lookup.setdefault(
            sheet_name, {}
        )[(row_num, col_num)] = address

    result = {}

    with zipfile.ZipFile(path) as archive:
        root = ET.fromstring(
            archive.read("content.xml")
        )

    for table in root.iter(f"{{{TNS}}}table"):
        name = table.get(f"{{{TNS}}}name")

        if name not in lookup:
            continue

        required = lookup[name]

        maxrow = max(r for r, c in required)
        maxcol = max(c for r, c in required)

        row_no = 1

        for row in table.findall(
            f"{{{TNS}}}table-row"
        ):
            nrows = int(
                row.get(
                    f"{{{TNS}}}number-rows-repeated",
                    "1"
                )
            )

            if row_no > maxrow:
                break

            min_required_row = min(
                r for r, _ in required
            )

            if (
                row_no + nrows - 1
                < min_required_row
            ):
                row_no += nrows
                continue

            col_no = 1

            for cell in row:
                valid_tags = (
                    f"{{{TNS}}}table-cell",
                    f"{{{TNS}}}covered-table-cell"
                )

                if cell.tag not in valid_tags:
                    continue

                ncols = int(
                    cell.get(
                        f"{{{TNS}}}number-columns-repeated",
                        "1"
                    )
                )

                if col_no > maxcol:
                    break

                value = cell.get(
                    f"{{{ONS}}}value"
                )

                if value is not None:
                    for (r, c), address in required.items():
                        row_match = (
                            row_no <= r
                            < row_no + nrows
                        )

                        col_match = (
                            col_no <= c
                            < col_no + ncols
                        )

                        if row_match and col_match:
                            result[(name, address)] = float(value)

                col_no += ncols

            row_no += nrows

    missing = [
        key for key in cells
        if key not in result
    ]

    if missing:
        raise ValueError(
            f"V ODS chybaju ciselne bunky: {missing}"
        )

    return result


def fit(X, y):
    """OLS, R2, upravene R2, PRESS a F-test."""

    n, p = X.shape

    coefficients, _, _, _ = np.linalg.lstsq(
        X, y, rcond=None
    )

    yhat = X @ coefficients
    residuals = y - yhat

    sse = float(residuals @ residuals)

    sst = float(
        np.sum((y - y.mean()) ** 2)
    )

    ssr = sst - sse

    r2 = 1 - sse / sst

    adj_r2 = 1 - (
        (sse / (n - p))
        / (sst / (n - 1))
    )

    F = (
        (ssr / (p - 1))
        / (sse / (n - p))
    )

    p_F = float(
        stats.f.sf(F, p - 1, n - p)
    )

    inverse = np.linalg.inv(X.T @ X)

    leverage = np.einsum(
        "ij,jk,ik->i",
        X,
        inverse,
        X
    )

    press = float(
        np.sum(
            (residuals / (1 - leverage)) ** 2
        )
    )

    r2_pred = 1 - press / sst

    return {
        "b": coefficients,
        "yhat": yhat,
        "sse": sse,
        "sst": sst,
        "r2": r2,
        "adj_r2": adj_r2,
        "F": F,
        "p_F": p_F,
        "press": press,
        "r2_pred": r2_pred
    }


def main():

    training = load_csv(TRAIN)
    control = load_csv(CONTROL)

    a, b, c, y = arrays(training)
    af, bf, cf, yc = arrays(control)

    if len(y) != 64 or len(yc) != 142:
        raise ValueError(
            "Nespravny pocet riadkov: "
            f"trening={len(y)}, kontrola={len(yc)}"
        )

    # Plny 2^3 model
    Xfull = np.column_stack((
        np.ones(len(y)),
        a, b, c,
        a * b,
        a * c,
        b * c,
        a * b * c
    ))

    # Redukovany hierarchicky model
    Xred = Xfull[:, [0, 1, 2, 3, 5]]

    full = fit(Xfull, y)
    red = fit(Xred, y)

    b0, b1, b2, b3, b13 = red["b"]

    # BOD 18: Predikcia
    t1 = (0.15 - 0.2) / 0.1
    t2 = (40 - 50) / 30
    t3 = (60 - 50) / 20

    pred18 = (
        b0
        + b1 * t1
        + b2 * t2
        + b3 * t3
        + b13 * t1 * t3
    )

    # BOD 19: Validacia
    Xcontrol = np.column_stack((
        np.ones(len(yc)),
        af, bf, cf,
        af * cf
    ))

    yhcontrol = Xcontrol @ red["b"]

    e = yc - yhcontrol

    mae = float(
        np.mean(np.abs(e))
    )

    rmse = float(
        np.sqrt(np.mean(e ** 2))
    )

    r2_control = 1 - (
        float(e @ e)
        / float(np.sum((yc - yc.mean()) ** 2))
    )

    calib = stats.linregress(
        yhcontrol, yc
    )

    # BOD 20: Minimum v 8 rohoch
    corners = [
        (u, v, w)
        for u in (-1, 1)
        for v in (-1, 1)
        for w in (-1, 1)
    ]

    corners_y = [
        (
            float(
                b0 + b1*u + b2*v
                + b3*w + b13*u*w
            ),
            (u, v, w)
        )
        for u, v, w in corners
    ]

    minimum, min_setting = min(corners_y)

    assert min_setting == (-1, -1, -1)

    # Prevod koeficientov do povodnych jednotiek
    B0 = (
        b0 - b1*2
        - b2*50/30
        - b3*50/20
        + b13*(0.2*50)/(0.1*20)
    )

    B1 = (
        b1/0.1
        - b13*50/(0.1*20)
    )

    B2 = b2/30

    B3 = (
        b3/20
        - b13*0.2/(0.1*20)
    )

    B13 = b13/(0.1*20)

    # Vyska vrstvy pre ciel Ra = 3 um
    x1_target = (
        (3 - B0 - B2*20 - B3*70)
        / (B1 + B13*70)
    )

    # Harky z kolegovho Calc suboru
    s2 = "2_MNS_Plny_a_Redukovany"
    s3 = "3_Kvalita_R2_PRESS"
    s4 = "4_ANOVA_LOF_Krivost"
    s7 = "7_Predikcia_Validacia_Opt"

    # Porovnanie Calc vs Python
    comparisons = [
        ("Plny b0", s2, "S2", full["b"][0]),
        ("Plny b1", s2, "R2", full["b"][1]),
        ("Plny b2", s2, "Q2", full["b"][2]),
        ("Plny b3", s2, "P2", full["b"][3]),
        ("Plny b12", s2, "O2", full["b"][4]),
        ("Plny b13", s2, "N2", full["b"][5]),
        ("Plny b23", s2, "M2", full["b"][6]),
        ("Plny b123", s2, "L2", full["b"][7]),

        ("Reduk. b0", s2, "P15", b0),
        ("Reduk. b1", s2, "O15", b1),
        ("Reduk. b2", s2, "N15", b2),
        ("Reduk. b3", s2, "M15", b3),
        ("Reduk. b13", s2, "L15", b13),

        ("Plny R2", s3, "J9", full["r2"]),
        ("Reduk. R2", s3, "K9", red["r2"]),
        ("Reduk. adj. R2", s3, "K10", red["adj_r2"]),
        ("Reduk. PRESS", s3, "K11", red["press"]),
        ("Reduk. pred. R2", s3, "K12", red["r2_pred"]),

        ("ANOVA F", s4, "E2", red["F"]),
        ("ANOVA p", s4, "G2", red["p_F"]),

        ("Predikcia 18", s7, "B6", pred18),

        ("Kalibr. sklon", s7, "B13", calib.slope),
        ("Kalibr. konst.", s7, "C13", calib.intercept),
        ("Kalibr. R2", s7, "B15", calib.rvalue**2),

        ("Minimum Ra", s7, "E29", minimum),
        ("Ciel vyska vrstvy", s7, "B30", x1_target),
    ]

    # Nacitanie hodnot z .ods
    calc = ods_numbers(
        ODS,
        [
            (sheet, address)
            for _, sheet, address, _ in comparisons
        ]
    )

    print()
    print("ETAPA 8 – BOD 21: CALC vs PYTHON")
    print("Tolerancia: 1e-6")

    print(
        f"Udaje: trening n={len(y)}; "
        f"kontrola n={len(yc)}"
    )

    print(
        f"{'Ukazovatel':<24} "
        f"{'Calc (.ods)':>15} "
        f"{'Python':>15} "
        f"{'Abs. rozdiel':>14}  Stav"
    )

    print("-" * 80)

    failed = []

    for label, sheet, address, py_value in comparisons:
        calc_value = calc[(sheet, address)]

        delta = abs(calc_value - py_value)

        ok = delta < 1e-6

        state = "ZHODA" if ok else "ROZDIEL"

        print(
            f"{label:<24} "
            f"{calc_value:15.9f} "
            f"{py_value:15.9f} "
            f"{delta:14.3e}  "
            f"{state}"
        )

        if not ok:
            failed.append((label, delta))

    print()
    print("DOPLNKOVA VALIDACIA (Python):")

    print(f"MAE = {mae:.6f} um")
    print(f"RMSE = {rmse:.6f} um")
    print(f"Val. R2 = {r2_control:.6f}")

    print(
        f"Kalibracny sklon = {calib.slope:.6f}"
    )

    print(
        f"Kalibracna konstanta = "
        f"{calib.intercept:.6f}"
    )

    print(
        f"Minimum = {minimum:.6f} um "
        f"pri kodovanych {min_setting}"
    )

    print(
        f"Ciel Ra=3 um: "
        f"vyska vrstvy = {x1_target:.6f} mm"
    )

    print()

    if failed:
        print("VYSLEDOK: NEZHODA")
        print(failed)
        raise SystemExit(1)

    print(
        "VYSLEDOK: VSETKY POROVNANE "
        "HODNOTY SA ZHODUJU"
    )


if __name__ == "__main__":
    main()
