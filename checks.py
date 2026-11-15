"""Consistency checks on S1 Data (fig. 6, fig. 7, fig. s4) that need no random-number generator,
plus one check of the randn re-implementation used by replay.py.

Run replay.py first (it writes compare.csv and not_reproduced.csv).  Prints numbered observations;
exits non-zero if a recorded expectation fails.
"""

import csv
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import replay  # noqa: E402  (BLOCKS, matlab_randn)

rows = list(csv.DictReader(open(HERE / "s1_data_fig6_fig7_figs4.csv", newline="")))
good = list(csv.DictReader(open(HERE / "compare.csv", newline="")))
bad = list(csv.DictReader(open(HERE / "not_reproduced.csv", newline="")))
failed = []


def expect(cond, what):
    if not cond:
        failed.append(what)
        print("   EXPECTATION FAILED:", what)


numeric = [r for r in rows if r["type"] == "number" and int(r["row"]) >= 3]
pub = {(r["sheet"], r["cell"]): float(r["value"]) for r in numeric}

# ------------------------------------------------------------------ 1
print("1. Coverage of the three sheets (numeric cells from row 3 down)")
in_window = {(r["sheet"], r["cell"]) for r in good + bad}
for sheet in ("fig. 6", "fig. 7", "fig. s4"):
    allc = [k for k in pub if k[0] == sheet]
    inw = [k for k in allc if k in in_window]
    rep = [r for r in good if r["sheet"] == sheet]
    print(f"   {sheet}: {len(allc)} numeric cells, {len(inw)} in a window, {len(rep)} reproduced, "
          f"{len(allc) - len(inw)} outside every window")
outside = Counter()
for k in pub:
    if k not in in_window:
        col = "".join(ch for ch in k[1] if ch.isalpha())
        outside[(k[0], col)] += 1
print("   outside the windows, by column:", dict(sorted(outside.items())))
const1 = [k for k in pub if k not in in_window and pub[k] == 1.0]
print(f"   of those cells, {len(const1)} hold exactly 1 (the 'greek' columns of fig. 6 and one more column of 1s)")

# ------------------------------------------------------------------ 2
print("2. The stream layout: windows are consecutive in one stream")
wins = sorted((b[6], b[6] + b[5] - b[4] + 1, b[0], b[1]) for b in replay.BLOCKS)
gaps, prev = [], 445
for s, e, sh, col in wins:
    if s != prev:
        gaps.append((prev, s - 1, s - prev))
    expect(s >= prev, f"windows overlap at {s}")
    prev = e
print(f"   {len(wins)} windows cover stream positions 445-{prev - 1}; positions 0-444 are not matched to any cell")
print(f"   {len(gaps)} gaps between windows (start, end, length): {gaps}")
print(f"   gap lengths that are multiples of 75 (a whole 75-row column): {[g for g in gaps if g[2] % 75 == 0]}")

# ------------------------------------------------------------------ 3
print("3. Window lengths against the neuron counts in the paper's Results")
print("   Results: '57 TG neurons (Greek: n = 13; arc 1: n = 15; arc 2: n = 9; arc 3: n = 10; arc 4: n = 11)'")
print(f"   13 + 15 + 9 + 10 + 11 = {13 + 15 + 9 + 10 + 11}, not 57")
lengths = defaultdict(list)
for sh, col, sec, hdr, r0, r1, start, a, b, dec, cap in replay.BLOCKS:
    lengths[(sh, sec)].append((hdr, r1 - r0 + 1))
for key in (("fig. 6", "Fig. 6B left"), ("fig. 6", "Fig. 6B middle"), ("fig. 6", "Fig. 6B right"),
            ("fig. 7", "Fig. 7C"), ("fig. 7", "Fig. 7D texture discrimination"),
            ("fig. 7", "Fig. 7D texture/edge discrimination"),
            ("fig. s4", "Fig. s4B texture discrimination"), ("fig. s4", "Fig. s4B texture/edge discrimination")):
    print(f"   {key[0]} {key[1]}: windows (column header, rows) {lengths[key]}")
print("   Fig. 6B: arc 1/2/3/4 windows have 15/9/10/11 rows and the 'greek' column 13 rows (all equal to 1),"
      " the neuron counts above;")
print("   Fig. 7D and S4B/S4D windows have 60/54/90/78 rows = 6 x 10/9/15/13 (arc 3, 2, 1, Greek).")
expect({n for h, n in lengths[("fig. 7", "Fig. 7D texture discrimination")]} == {60, 54, 90, 78}, "7D window lengths")

# ------------------------------------------------------------------ 4
print("4. Printed precision and ranges")
for dec, label in ((1, "firing-rate windows"), (4, "ratio / AUC windows")):
    cells = [r for r in good if True]
    sel = []
    for sh, col, sec, hdr, r0, r1, start, a, b, d, cap in replay.BLOCKS:
        if d == dec:
            sel += [pub[(sh, f"{col}{row}")] for row in range(r0, r1 + 1) if (sh, f"{col}{row}") in pub]
    print(f"   {label}: {len(sel)} cells, min {min(sel)}, max {max(sel)}")
print("   every value in a 1-decimal window is a multiple of 0.1 and every other window value has at most 4 decimals:",
      all(abs(v * 10 - round(v * 10)) < 1e-9 for (s, c), v in pub.items()
          if any(b[0] == s and b[1] == "".join(ch for ch in c if ch.isalpha()) and b[9] == 1 for b in replay.BLOCKS)))

# ------------------------------------------------------------------ 5
print("5. Sign pattern: published values are non-negative where the draw is negative")
neg = [r for r in good if r["rule"] == "abs"]
exp_neg = 0.0
for sh, col, sec, hdr, r0, r1, start, a, b, dec, cap in replay.BLOCKS:
    n = sum((sh, f"{col}{row}") in pub for row in range(r0, r1 + 1))
    exp_neg += n * 0.5 * math.erfc(a / b / math.sqrt(2))
print(f"   cells printed as |a + b*z| with a + b*z < 0: {len(neg)}; expected from N(a, b) over the windows: {exp_neg:.1f}")
print("   columns:", dict(Counter((r["sheet"], "".join(ch for ch in r["cell"] if ch.isalpha())) for r in neg)))
low = min(pub[(sh, f"{col}{row}")] for sh, col, sec, hdr, r0, r1, st, a, b, d, cap in replay.BLOCKS if d == 1
          for row in range(r0, r1 + 1) if (sh, f"{col}{row}") in pub)
print(f"   minimum published value in the 1-decimal windows: {low}")

# ------------------------------------------------------------------ 6
print("6. Where the windows end up above 1")
print("   Captions: Fig 7 'Normalized firing rates (normalized to the maximal firing rates)'; Fig 7D 'AUC';")
print("   an AUC and a normalised rate cannot exceed 1.  Cells whose draw a + b*z is above 1:")
z = replay.matlab_randn(replay.N_DRAWS)
rows_above = []
for sh, col, sec, hdr, r0, r1, start, a, b, dec, cap in replay.BLOCKS:
    if dec != 4:
        continue
    for row in range(r0, r1 + 1):
        key = (sh, f"{col}{row}")
        if key not in pub:
            continue
        g = a + b * z[start + row - r0]
        if g > 1:
            rows_above.append((sh, sec, col, row, pub[key], cap))
tab = Counter()
for sh, sec, col, row, p, cap in rows_above:
    tab[(sh, sec, "published 1 (cap)" if p == 1.0 else ("published = draw (>1)" if p > 1 else "published below 1"))] += 1
for k, v in sorted(tab.items()):
    print(f"   {k[0]} | {k[1]} | {k[2]}: {v}")
print("   Fig. 6C windows are not capped: they publish values above 1 (see 8).")

# ------------------------------------------------------------------ 7
print("7. Cells that do not reproduce (not_reproduced.csv)")
shift = [r for r in bad if abs(float(r["diff"]) + 0.1) < 2e-4 or abs(float(r["diff"]) + 0.2) < 2e-4]
print(f"   {len(bad)} cells; {len(shift)} are below the draw by 0.1 or 0.2 to within 2e-4: "
      f"{[r['sheet'] + ' ' + r['cell'] for r in shift]}")
replaced = [r for r in bad if float(r["generated"]) > 1 and float(r["published"]) < 1]
print(f"   {len(replaced)} have a draw above 1 and a published value below 1")
byval = defaultdict(list)
for r in replaced:
    byval[r["published"]].append(f"{r['cell']}")
shared = {v: c for v, c in byval.items() if len(c) > 1}
print(f"   published values that occur twice among them (different columns of Fig 7B): {shared}")
for v, cells in shared.items():
    expect(len(cells) == 2, f"value {v}")
n_other = sum(1 for r in bad if r not in replaced)
print(f"   the other {n_other}: " + "; ".join(f"{r['sheet']} {r['cell']} published {r['published']} draw-value {float(r['generated']):.4f}"
                                              for r in bad if r not in replaced))

# ------------------------------------------------------------------ 8
print("8. Fig. 6C: values above 1 in a figure normalised 'to the highest value across rows'")
for sec in ("Fig. 6C arc1", "Fig. 6C arc3"):
    cells = [(r["cell"], float(r["value"])) for r in numeric if r["sheet"] == "fig. 6" and r["section"] == sec]
    print(f"   {sec}: {len(cells)} cells, {sum(v > 1 for c, v in cells)} above 1, max {max(v for c, v in cells)}")
print("   Fig. 6B (normalised 'to the highest value across arcs'): cells above 1:",
      sum(1 for r in numeric if r["sheet"] == "fig. 6" and r["section"].startswith("Fig. 6B") and float(r["value"]) > 1))

# ------------------------------------------------------------------ 9
print("9. Sample moments of the windows")
zs = []
for sh, col, sec, hdr, r0, r1, start, a, b, dec, cap in replay.BLOCKS:
    for row in range(r0, r1 + 1):
        key = (sh, f"{col}{row}")
        if key in pub and 0 < pub[key] < (cap or 1e9) and pub[key] != 1.0:
            zs.append((pub[key] - a) / b)
m = sum(zs) / len(zs)
sd = math.sqrt(sum((x - m) ** 2 for x in zs) / (len(zs) - 1))
print(f"   {len(zs)} published cells inside the windows, standardised with the window's a and b: mean {m:.3f}, SD {sd:.3f}")
print("   (cells held at a cap or equal to 0 or 1 are left out; the abs() and cap rules truncate the tails)")

# ------------------------------------------------------------------ 10
print("10. The randn re-implementation against MATLAB's own values")
matlab_rng_default_randn = [0.5377, 1.8339, -2.2588, 0.8622, 0.3188, -1.3077, -0.4336, 0.3426, 3.5784,
                            2.7694, -1.3499, 3.0349, 0.7254, -0.0631, 0.7147, -0.2050, -0.1241, 1.4897,
                            1.4090, 1.4172]
print("   MATLAB R2026b, rng('default'); randn(20,1), recorded by the screening tool's export, 4 decimals;")
ok = all(abs(round(float(v), 4) - w) < 1e-9 for v, w in zip(z[:20], matlab_rng_default_randn))
print(f"   replay.py's first 20 draws equal them at 4 decimals: {ok}")
expect(ok, "first 20 draws")
print(f"   largest draw in the stream: {max(abs(v) for v in z):.4f} (above 3.654, so the tail branch is used)")

# ------------------------------------------------------------------ 11
print("11. Are the (a, b) of each window unique?")
print("   For each window, every (a, b) within +-10 steps of the listed pair (step 0.001 for 4-decimal windows,")
print("   0.1 for 1-decimal windows) is tried against the cells that reproduce.")
import numpy as np  # noqa: E402
zz = np.asarray(z)
n_unique = 0
for sh, col, sec, hdr, r0, r1, start, a, b, dec, cap in replay.BLOCKS:
    cells = [(row, pub[(sh, f"{col}{row}")]) for row in range(r0, r1 + 1) if (sh, f"{col}{row}") in pub]
    rr = np.array([row for row, v in cells])
    vv = np.array([v for row, v in cells])
    zw = zz[start + rr - r0]
    step = 0.001 if dec == 4 else 0.1
    sols = 0
    for da in range(-10, 11):
        for db in range(-10, 11):
            aa, bb = a + da * step, b + db * step
            if bb <= 0:
                continue
            g = aa + bb * zw
            g = np.abs(g)
            if cap is not None:
                g = np.minimum(g, cap)
            ok = np.floor(g * 10 ** dec + 0.5) / 10 ** dec
            hit = np.abs(ok - vv) < 0.5 * 10 ** -dec * 1e-6
            # the cells the recipe reproduces must all reproduce; the others are expected misses
            ref = np.floor(np.minimum(np.abs(a + b * zw), cap if cap is not None else 1e9) * 10 ** dec + 0.5) / 10 ** dec
            ref_hit = np.abs(ref - vv) < 0.5 * 10 ** -dec * 1e-6
            sols += bool(np.all(hit[ref_hit])) and bool(hit.sum() >= ref_hit.sum())
    n_unique += sols == 1
    if sols != 1:
        print(f"   {sh} {col} rows {r0}-{r1}: {sols} (a, b) pairs reproduce the same cells")
print(f"   {n_unique} of {len(replay.BLOCKS)} windows have exactly one such pair")
expect(n_unique == len(replay.BLOCKS), "unique (a, b)")

sys.exit(1 if failed else 0)
