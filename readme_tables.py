"""Prints the HTML tables of the README (published vs generated, rounded as printed), from compare.csv."""
import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
cmp = {(r["sheet"], r["cell"]): r for r in csv.DictReader(open(HERE / "compare.csv", newline=""))}


def printed(x, dec):
    return math.floor(x * 10 ** dec + 0.5) / 10 ** dec


def table(sheet, cols, dec, rows, title):
    out = ['<table>', f'<tr><th rowspan="2">row</th>' + "".join(
        f'<th colspan="2">{name}</th>' for name, _ in cols) + '</tr>',
        "<tr>" + "".join("<th>published</th><th>generated</th>" for _ in cols) + "</tr>"]
    for row in rows:
        if row is None:
            out.append(f'<tr><td colspan="{1 + 2 * len(cols)}">…</td></tr>')
            continue
        tds = []
        for _, col in cols:
            r = cmp.get((sheet, f"{col}{row}"))
            if r is None:
                tds.append("<td></td><td></td>")
            else:
                tds.append(f"<td>{float(r['published']):.{dec}f}</td><td>{printed(float(r['generated']), dec):.{dec}f}</td>")
        out.append(f"<tr><td>{row}</td>" + "".join(tds) + "</tr>")
    out.append("</table>")
    return title + "\n\n" + "\n".join(out) + "\n"


print(table("fig. 7", [("P150", "A"), ("P220", "B"), ("P400", "C"), ("P800", "D")], 1,
            [3, 4, 5, None, 76, 77], "**Fig. 7A C3** (sheet `fig. 7`, A3:D77; a + b·z = 36 + 4z, 30 + 3z, 27 + 3z, 18 + 3z)"))
print(table("fig. 6", [("arc1", "D"), ("arc2", "C"), ("arc3", "B"), ("Arc 4", "A")], 4,
            [3, 4, 5, None, 11, 12, 13], "**Fig. 6B left** (sheet `fig. 6`, rows 3-17; 0.69 + 0.1z, 0.4 + 0.1z, 0.2 + 0.07z, 0.07 + 0.07z)"))
print(table("fig. 7", [("8", "Z"), ("7", "AA"), ("6", "AB"), ("5", "AC")], 4,
            [3, 4, 5, None, 59, 60, 61, 62], "**Fig. 7D texture discrimination** (sheet `fig. 7`, rows 3-92; 0.81 + 0.1z, 0.73 + 0.1z, 0.64 + 0.1z, 0.59 + 0.1z; values above 1 held at 1)"))
