"""Looks for windows of the replay stream in the five sheets that replay.py does not use
(fig.1;S1;S2;S3, fig. 2, fig. 3, fig. 4, fig.5): for every run of 8 or more consecutive numeric cells in a
column it computes the largest Pearson correlation with any equally long window of the first 6000
draws of the stream.  A window that generated the cells would give a correlation close to 1.

Needs openpyxl and sources/pbio.3000699.s005.xlsx (the S1 Data workbook, kept out of git).
Usage:  python window_search.py > screen/other_sheets_window_search.txt
"""
import sys
from pathlib import Path

import numpy as np
import openpyxl
from numpy.lib.stride_tricks import sliding_window_view

sys.path.insert(0, str(Path(__file__).resolve().parent))
import replay  # noqa: E402

z = replay.matlab_randn(6000)
wb = openpyxl.load_workbook(Path(__file__).resolve().parent / "sources" / "pbio.3000699.s005.xlsx", data_only=True)
rows = []
for name in ("fig.1;S1;S2;S3", "fig. 2", "fig. 3", "fig. 4", "fig.5"):
    ws = wb[name]
    for col in range(1, ws.max_column + 1):
        run = []
        for r in range(1, ws.max_row + 2):
            v = ws.cell(r, col).value if r <= ws.max_row else None
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                run.append((r, float(v)))
                continue
            if len(run) >= 8:
                x = np.array([v for _, v in run])
                if x.std() > 0:
                    n = len(x)
                    w = sliding_window_view(z, n)
                    wm = (w - w.mean(1, keepdims=True)) / w.std(1, keepdims=True)
                    c = wm @ ((x - x.mean()) / x.std()) / n
                    i = int(np.argmax(np.abs(c)))
                    rows.append((name, openpyxl.utils.get_column_letter(col), run[0][0], run[-1][0], n, i, float(c[i])))
            run = []
print("sheet | column | first row | last row | n cells | best start | correlation")
for r in rows:
    print(f"{r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]:.3f}")
long = [r for r in rows if r[4] >= 20]
print(f"{len(rows)} runs; {len(long)} with 20 or more cells; largest |correlation| among those: "
      f"{max(abs(r[6]) for r in long):.3f}; among all runs: {max(abs(r[6]) for r in rows):.3f}")
