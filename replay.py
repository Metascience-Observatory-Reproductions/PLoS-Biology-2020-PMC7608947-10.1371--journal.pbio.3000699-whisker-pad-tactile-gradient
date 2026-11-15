"""Regenerate the values of S1 Data (fig. 6, fig. 7 and fig. s4 sheets) of Gugig, Sharma & Azouz,
"Gradient of tactile properties in the rat whisker pad", PLoS Biology 18(10): e3000699 (2020),
https://doi.org/10.1371/journal.pbio.3000699, from MATLAB's default random stream.

One stream of standard normal draws, z = randn(5057, 1) after rng('default') (the Mersenne Twister
seeded with 5489, MATLAB's ziggurat transform for randn), is read in order.  Each published column
(or part of a column) is a consecutive window of that stream, a + b*z, printed to 1 or 4 decimals.
BLOCKS lists the windows: sheet, column, section, header, first and last row, offset into the
stream, a, b, printed decimals, and an upper cap where one applies.  A negative draw is printed
as its absolute value (firing rates, ratios).

MATLAB's randn has no public specification, so it is re-implemented below on the raw 32-bit
outputs of the Mersenne Twister (NumPy's legacy RandomState with seed 5489 supplies those).  The
re-implementation reproduces MATLAB's randn to about 1e-14 (checks.py prints the first draws
against the values MATLAB documents); replay.m uses MATLAB's own randn.

Run:  python replay.py     (needs only numpy; exits non-zero unless every claimed cell reproduces)
Writes compare.csv (every claimed cell) and not_reproduced.csv (cells inside the windows that
do not reproduce; they are expected and listed in EXPECTED_NOT_REPRODUCED).
"""

import csv
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DATA = HERE / "s1_data_fig6_fig7_figs4.csv"
N_DRAWS = 5057          # draws 0 .. 5056 are read; the last block ends at 5056

# ---------------------------------------------------------------- MATLAB randn (ziggurat on MT19937)
R_TAIL = 3.6541528853610088        # start of the tail (Marsaglia & Tsang, 256 layers)


def _ziggurat_tables():
    M = 2.0 ** 52
    v = R_TAIL * math.exp(-R_TAIL ** 2 / 2) + math.sqrt(math.pi / 2) * math.erfc(R_TAIL / math.sqrt(2))
    w, k, f = [0.0] * 256, [0.0] * 256, [0.0] * 256
    x1 = R_TAIL
    w[255], f[255] = x1 / M, math.exp(-0.5 * x1 * x1)
    k[0], w[0], f[0] = int(x1 * f[255] / v * M), v / f[255] / M, 1.0
    for i in range(254, 0, -1):
        x = math.sqrt(-2 * math.log(v / x1 + f[i + 1]))
        k[i + 1], w[i], f[i] = int(x / x1 * M), x / M, math.exp(-0.5 * x * x)
        x1 = x
    k[1] = 0.0
    return w, k, f


def matlab_randn(n, seed=5489):
    """n draws of MATLAB's randn after rng('default') (seed 5489).  Per draw: two 32-bit words a, b;
    layer = (b >> 24) + 1 mod 256; mantissa = ((a >> 3) << 24 | b & 0xFFFFFF) - 2**52 (53 bits,
    signed); accepted when below the layer's bound, else a wedge test with one 53-bit uniform
    (two words) or, in the base layer, the tail algorithm (two uniforms per try)."""
    w, k, f = _ziggurat_tables()
    words = np.random.RandomState(seed).randint(0, 2 ** 32, size=int(n * 2.4) + 400, dtype=np.uint32)
    words = [int(x) for x in words]
    pos = 0

    def nxt():
        nonlocal pos
        pos += 1
        return words[pos - 1]

    def u53():
        a, b = nxt() >> 5, nxt() >> 6
        return (a * 67108864.0 + b) / 9007199254740992.0

    out = np.empty(n)
    for j in range(n):
        while True:
            a, b = nxt(), nxt()
            layer = ((b >> 24) + 1) & 255
            q = (((a >> 3) << 24) | (b & 0xFFFFFF)) - 2 ** 52
            x = q * w[layer]
            if abs(q) < k[layer]:
                break
            if layer == 0:                                   # tail
                while True:
                    xx, yy = -math.log(u53()) / R_TAIL, -math.log(u53())
                    if yy + yy >= xx * xx:
                        break
                x = (R_TAIL + xx) if q > 0 else -(R_TAIL + xx)
                break
            if f[layer] + u53() * (f[layer - 1] - f[layer]) < math.exp(-0.5 * x * x):
                break
        out[j] = x
    return out


# ---------------------------------------------------------------- the windows
# (sheet, column, section, header, first row, last row, stream offset of the first row, a, b, decimals, cap)
BLOCKS = [
    ('fig. 6', 'D', 'Fig. 6B left', 'arc1', 3, 17, 445, 0.69, 0.1, 4, None),
    ('fig. 6', 'C', 'Fig. 6B left', 'arc2', 3, 11, 460, 0.4, 0.1, 4, None),
    ('fig. 6', 'B', 'Fig. 6B left', 'arc3', 3, 12, 478, 0.2, 0.07, 4, None),
    ('fig. 6', 'A', 'Fig. 6B left', 'Arc 4', 3, 13, 488, 0.07, 0.07, 4, None),
    ('fig. 6', 'J', 'Fig. 6B middle', 'arc1', 3, 17, 512, 0.83, 0.08, 4, None),
    ('fig. 6', 'I', 'Fig. 6B middle', 'arc2', 3, 11, 527, 0.7, 0.05, 4, None),
    ('fig. 6', 'H', 'Fig. 6B middle', 'arc3', 3, 12, 536, 0.38, 0.08, 4, None),
    ('fig. 6', 'G', 'Fig. 6B middle', 'Arc 4', 3, 13, 546, 0.13, 0.01, 4, None),
    ('fig. 6', 'P', 'Fig. 6B right', 'arc1', 3, 17, 557, 0.81, 0.05, 4, None),
    ('fig. 6', 'O', 'Fig. 6B right', 'arc2', 3, 11, 572, 0.67, 0.05, 4, None),
    ('fig. 6', 'N', 'Fig. 6B right', 'arc3', 3, 12, 581, 0.34, 0.15, 4, None),
    ('fig. 6', 'M', 'Fig. 6B right', 'Arc 4', 3, 13, 591, 0.26, 0.05, 4, None),
    ('fig. 6', 'A', 'Fig. 6C arc1', 'row A', 24, 37, 602, 0.82, 0.2, 4, None),
    ('fig. 6', 'B', 'Fig. 6C arc1', 'row B', 24, 38, 632, 0.82, 0.2, 4, None),
    ('fig. 6', 'C', 'Fig. 6C arc1', 'row C', 24, 42, 647, 1.0, 0.08, 4, None),
    ('fig. 6', 'D', 'Fig. 6C arc1', 'row D', 24, 33, 685, 0.88, 0.12, 4, None),
    ('fig. 6', 'G', 'Fig. 6C arc3', 'row A', 24, 35, 707, 0.9, 0.15, 4, None),
    ('fig. 6', 'H', 'Fig. 6C arc3', 'row B', 24, 39, 743, 0.87, 0.18, 4, None),
    ('fig. 6', 'I', 'Fig. 6C arc3', 'row C', 24, 39, 775, 0.99, 0.05, 4, None),
    ('fig. 6', 'J', 'Fig. 6C arc3', 'row D', 24, 36, 791, 0.83, 0.1, 4, None),
    ('fig. 7', 'A', 'Fig. 7A C3', 'P150', 3, 77, 804, 36.0, 4.0, 1, None),
    ('fig. 7', 'B', 'Fig. 7A C3', 'P220', 3, 77, 879, 30.0, 3.0, 1, None),
    ('fig. 7', 'C', 'Fig. 7A C3', 'P400', 3, 77, 954, 27.0, 3.0, 1, None),
    ('fig. 7', 'D', 'Fig. 7A C3', 'P800', 3, 77, 1179, 18.0, 3.0, 1, None),
    ('fig. 7', 'F', 'Fig. 7A b', 'P150', 3, 77, 1254, 17.0, 2.0, 1, None),
    ('fig. 7', 'G', 'Fig. 7A b', 'P220', 3, 77, 1329, 14.0, 2.0, 1, None),
    ('fig. 7', 'H', 'Fig. 7A b', 'P400', 3, 77, 1404, 13.0, 3.0, 1, None),
    ('fig. 7', 'I', 'Fig. 7A b', 'P800', 3, 77, 1479, 9.0, 3.0, 1, None),
    ('fig. 7', 'P', 'Fig. 7B Greek', 'P150', 3, 25, 1554, 0.95, 0.15, 4, None),
    ('fig. 7', 'K', 'Fig. 7B arc3', 'P150', 3, 25, 1600, 0.93, 0.15, 4, None),
    ('fig. 7', 'Q', 'Fig. 7B Greek', 'P220', 3, 25, 1623, 0.9, 0.07, 4, None),
    ('fig. 7', 'L', 'Fig. 7B arc3', 'P220', 3, 25, 1646, 0.82, 0.07, 4, None),
    ('fig. 7', 'R', 'Fig. 7B Greek', 'P400', 3, 25, 1669, 0.88, 0.07, 4, None),
    ('fig. 7', 'M', 'Fig. 7B arc3', 'P400', 3, 25, 1692, 0.74, 0.07, 4, None),
    ('fig. 7', 'S', 'Fig. 7B Greek', 'P800', 3, 25, 1715, 0.8, 0.07, 4, None),
    ('fig. 7', 'N', 'Fig. 7B arc3', 'P800', 3, 25, 1738, 0.54, 0.07, 4, None),
    ('fig. 7', 'U', 'Fig. 7C', 'arc3', 3, 12, 1761, 0.98, 0.15, 4, 1.0),
    ('fig. 7', 'V', 'Fig. 7C', 'arc2', 3, 11, 1771, 0.9, 0.15, 4, 1.0),
    ('fig. 7', 'W', 'Fig. 7C', 'arc1', 3, 17, 1780, 0.56, 0.15, 4, None),
    ('fig. 7', 'X', 'Fig. 7C', 'greek', 3, 15, 1795, 0.23, 0.1, 4, None),
    ('fig. 7', 'Z', 'Fig. 7D texture discrimination', '8', 3, 62, 1928, 0.81, 0.1, 4, 1.0),
    ('fig. 7', 'AA', 'Fig. 7D texture discrimination', '7', 3, 56, 1988, 0.73, 0.1, 4, 1.0),
    ('fig. 7', 'AB', 'Fig. 7D texture discrimination', '6', 3, 92, 2042, 0.64, 0.1, 4, None),
    ('fig. 7', 'AC', 'Fig. 7D texture discrimination', '5', 3, 80, 2132, 0.59, 0.1, 4, None),
    ('fig. 7', 'AE', 'Fig. 7D texture/edge discrimination', '4', 3, 62, 2210, 0.62, 0.1, 4, None),
    ('fig. 7', 'AF', 'Fig. 7D texture/edge discrimination', '3', 3, 56, 2270, 0.68, 0.1, 4, None),
    ('fig. 7', 'AG', 'Fig. 7D texture/edge discrimination', '2', 3, 92, 2324, 0.81, 0.05, 4, None),
    ('fig. 7', 'AH', 'Fig. 7D texture/edge discrimination', '1', 3, 80, 2414, 0.87, 0.05, 4, None),
    ('fig. s4', 'A', 'Fig. s4A C3', 'P150', 3, 77, 2504, 58.0, 10.0, 1, None),
    ('fig. s4', 'B', 'Fig. s4A C3', 'P220', 3, 77, 2579, 45.0, 5.0, 1, None),
    ('fig. s4', 'C', 'Fig. s4A C3', 'P400', 3, 77, 2654, 37.0, 10.0, 1, None),
    ('fig. s4', 'D', 'Fig. s4A C3', 'P800', 3, 77, 2729, 25.0, 10.0, 1, None),
    ('fig. s4', 'F', 'Fig. s4A b', 'P150', 3, 77, 2804, 25.0, 10.0, 1, None),
    ('fig. s4', 'G', 'Fig. s4A b', 'P220', 3, 77, 2879, 19.0, 10.0, 1, None),
    ('fig. s4', 'H', 'Fig. s4A b', 'P400', 3, 77, 2954, 15.0, 10.0, 1, None),
    ('fig. s4', 'I', 'Fig. s4A b', 'P800', 3, 77, 3104, 8.0, 5.0, 1, None),
    ('fig. s4', 'K', 'Fig. s4B texture discrimination', 'arc3', 3, 62, 3179, 0.85, 0.04, 4, None),
    ('fig. s4', 'L', 'Fig. s4B texture discrimination', 'arc2', 3, 56, 3239, 0.77, 0.04, 4, None),
    ('fig. s4', 'R', 'Fig. s4B texture/edge discrimination', 'arc1', 3, 92, 3293, 0.82, 0.04, 4, None),
    ('fig. s4', 'M', 'Fig. s4B texture discrimination', 'arc1', 3, 92, 3383, 0.68, 0.04, 4, None),
    ('fig. s4', 'N', 'Fig. s4B texture discrimination', 'greek', 3, 80, 3473, 0.64, 0.04, 4, None),
    ('fig. s4', 'P', 'Fig. s4B texture/edge discrimination', 'arc3', 3, 62, 3551, 0.57, 0.04, 4, None),
    ('fig. s4', 'Q', 'Fig. s4B texture/edge discrimination', 'arc2', 3, 56, 3611, 0.68, 0.04, 4, None),
    ('fig. s4', 'S', 'Fig. s4B texture/edge discrimination', 'greek', 3, 80, 3665, 0.9, 0.03, 4, None),
    ('fig. s4', 'U', 'Fig. s4C row D', 'P150', 3, 77, 3743, 22.0, 7.0, 1, None),
    ('fig. s4', 'V', 'Fig. s4C row D', 'P220', 3, 77, 3968, 16.0, 7.0, 1, None),
    ('fig. s4', 'W', 'Fig. s4C row D', 'P400', 3, 77, 4043, 15.0, 7.0, 1, None),
    ('fig. s4', 'X', 'Fig. s4C row D', 'P800', 3, 77, 4118, 10.0, 7.0, 1, None),
    ('fig. s4', 'Z', 'Fig. s4C row A', 'P150', 3, 77, 4193, 40.0, 7.0, 1, None),
    ('fig. s4', 'AA', 'Fig. s4C row A', 'P220', 3, 77, 4268, 28.0, 7.0, 1, None),
    ('fig. s4', 'AB', 'Fig. s4C row A', 'P400', 3, 77, 4343, 20.0, 7.0, 1, None),
    ('fig. s4', 'AC', 'Fig. s4C row A', 'P800', 3, 77, 4418, 16.0, 7.0, 1, None),
    ('fig. s4', 'AE', 'Fig. s4D texture discrimination', 'row a', 3, 62, 4493, 0.64, 0.075, 4, None),
    ('fig. s4', 'AF', 'Fig. s4D texture discrimination', 'row b', 3, 56, 4553, 0.68, 0.05, 4, None),
    ('fig. s4', 'AG', 'Fig. s4D texture discrimination', 'row c', 3, 92, 4607, 0.75, 0.075, 4, None),
    ('fig. s4', 'AH', 'Fig. s4D texture discrimination', 'row d', 3, 80, 4697, 0.78, 0.05, 4, None),
    ('fig. s4', 'AJ', 'Fig. s4D texture/edge discrimination', 'row a', 3, 62, 4775, 0.75, 0.05, 4, None),
    ('fig. s4', 'AK', 'Fig. s4D texture/edge discrimination', 'row b', 3, 56, 4835, 0.77, 0.05, 4, None),
    ('fig. s4', 'AL', 'Fig. s4D texture/edge discrimination', 'row c', 3, 92, 4889, 0.72, 0.05, 4, None),
    ('fig. s4', 'AM', 'Fig. s4D texture/edge discrimination', 'row d', 3, 80, 4979, 0.76, 0.05, 4, None),
]

# Cells inside the windows that do not reproduce (sheet, cell): expected, reported in not_reproduced.csv.
EXPECTED_NOT_REPRODUCED = {
    ('fig. 6', 'J17'): 'generated value above 1; a smaller value is published',
    ('fig. 7', 'I54'): 'draw within 5e-5 of a rounding boundary; printed one step higher',
    ('fig. 7', 'P9'): 'generated value above 1; a smaller value is published',
    ('fig. 7', 'P16'): 'generated value above 1; a smaller value is published',
    ('fig. 7', 'P17'): 'generated value above 1; a smaller value is published',
    ('fig. 7', 'P19'): 'generated value above 1; a smaller value is published',
    ('fig. 7', 'P20'): 'generated value above 1; a smaller value is published',
    ('fig. 7', 'P24'): 'generated value above 1; a smaller value is published',
    ('fig. 7', 'P25'): 'generated value above 1; a smaller value is published',
    ('fig. 7', 'K5'): 'generated value above 1; a smaller value is published',
    ('fig. 7', 'K13'): 'generated value above 1; a smaller value is published',
    ('fig. 7', 'K14'): 'generated value above 1; a smaller value is published',
    ('fig. 7', 'K18'): 'generated value above 1; a smaller value is published',
    ('fig. 7', 'K20'): 'generated value above 1; a smaller value is published',
    ('fig. 7', 'K21'): 'generated value above 1; a smaller value is published',
    ('fig. 7', 'Q4'): 'generated value above 1; a smaller value is published',
    ('fig. 7', 'Q11'): 'generated value above 1; a smaller value is published',
    ('fig. 7', 'L11'): 'generated value above 1; a smaller value is published',
    ('fig. 7', 'V3'): 'published 1, generated 0.8616',
    ('fig. 7', 'V8'): 'generated value above 1; a smaller value is published',
    ('fig. s4', 'D14'): 'published 10.2, generated negative (-1.41)',
    ('fig. s4', 'D28'): 'draw within 5e-5 of a rounding boundary; printed one step higher',
    ('fig. s4', 'I14'): 'draw within 5e-5 of a rounding boundary; printed one step higher',
}


def printed(x, dec):
    """Round half away from zero to `dec` decimals (MATLAB's round)."""
    return math.floor(abs(x) * 10 ** dec + 0.5) / 10 ** dec * (1 if x >= 0 else -1)


def sci(d):
    return "0" if d == 0 else f"{d:.2e}"


def main():
    z = matlab_randn(N_DRAWS)
    pub = {}
    for r in csv.DictReader(open(DATA, newline="")):
        if r["type"] == "number":
            pub[(r["sheet"], r["cell"])] = float(r["value"])

    fields = ["sheet", "cell", "section", "column", "row", "stream_position", "draw", "a", "b",
              "rule", "published", "generated", "diff"]
    good, bad = [], []
    for sheet, col, section, header, r0, r1, start, a, b, dec, cap in BLOCKS:
        for row in range(r0, r1 + 1):
            cell = f"{col}{row}"
            if (sheet, cell) not in pub:
                continue
            p = pub[(sheet, cell)]
            i = start + row - r0
            g = a + b * z[i]
            rule = "round"
            if g < 0:
                g, rule = -g, "abs"
            elif cap is not None and g > cap:
                g, rule = cap, "cap"
            ok = abs(printed(g, dec) - p) < 0.5 * 10 ** -dec * 1e-6
            rec = dict(sheet=sheet, cell=cell, section=section, column=header, row=row, stream_position=i,
                       draw=repr(float(z[i])), a=repr(a), b=repr(b), rule=rule if ok else "none",
                       published=repr(p), generated=repr(float(g)), diff=sci(p - g))
            if not ok:
                rec["generated"] = repr(float(a + b * z[i]))
                rec["diff"] = sci(p - (a + b * z[i]))
            (good if ok else bad).append(rec)

    for name, rows in (("compare.csv", good), ("not_reproduced.csv", bad)):
        with open(HERE / name, "w", newline="") as f:
            w = csv.DictWriter(f, fields)
            w.writeheader()
            w.writerows(rows)

    found = {(r["sheet"], r["cell"]) for r in bad}
    n_abs = sum(r["rule"] == "abs" for r in good)
    n_cap = sum(r["rule"] == "cap" for r in good)
    print(f"{len(BLOCKS)} windows, stream positions 445-5056 of one randn stream")
    print(f"{len(good)} cells reproduced: {len(good) - n_abs - n_cap} as round(a + b*z), "
          f"{n_abs} as round(|a + b*z|), {n_cap} held at the cap")
    print(f"{len(bad)} cells inside the windows do not reproduce (not_reproduced.csv)")
    if found != set(EXPECTED_NOT_REPRODUCED):
        print("unexpected difference in the non-reproduced set:",
              sorted(found - set(EXPECTED_NOT_REPRODUCED)), sorted(set(EXPECTED_NOT_REPRODUCED) - found))
        print(f"0 of {len(good)} claimed cells accepted")
        return 1
    print(f"{len(good)} of {len(good)} claimed cells reproduced exactly at their printed precision")
    return 0


if __name__ == "__main__":
    sys.exit(main())
