"""Cross-stitch (tatreez) layout for the back of the Samsung A32 4G case -> cad/phones/a32_4g_tatreez_design.json

    python cad/tatreez/a32_design.py

Own drawing: the frame + qabbeh (chest panel) come from the stitch pattern of our bookmark (cad/bookmark/bookmark.py, stretched to
35 columns so it runs from edge to edge), the flower is a hand-gridded cross-stitch flower (6 petal blocks around a plus) with a stem
and two leaves, placed right of the camera. Cells are (col, row); coordinates in the JSON are phone coordinates (outside view).
Colours: red = frame band, qabbeh outline, flower petals; green = qabbeh lattice, flower plus, stem, leaves.
"""
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "bookmark")); sys.path.insert(0, str(HERE.parent))
import bookmark as bm   # noqa: E402

B = 73.77                                   # phone width


def band(nc, nr):
    s = set()
    for c in range(nc):
        for r in range(nr):
            d = min(c, r, nc - 1 - c, nr - 1 - r)
            if 1 <= d <= 3 and not (d == 2 and (c + r) % 2 == 0):
                s.add((c, r))
    return s


def is_outline(c, r):                       # outline of the qabbeh panel in the bookmark's own coordinates (25 columns)
    half = 7 - max(0, r - 24)
    return abs(c - 12) == half or r == 5 or (r <= 8 and c in (9, 15)) or (r == 8 and 9 <= c <= 15)


def frame():
    nc, nr = 35, 46
    mid, dx = nc // 2, (nc - 25) // 2
    full = bm.pattern(False)
    qab = {(c, r) for (c, r) in full if r <= 31} - band(25, 46)
    cells = band(nc, nr) - {(c, r) for c in range(mid - 2, mid + 3) for r in range(0, 8)}
    red = set(cells)
    green = set()
    for (c, r) in qab:
        (red if is_outline(c, r) else green).add((c + dx, r))
    return red, green


def flower():
    rows = ["..RR.RR..", ".RRR.RRR.", "RRRR.RRRR", ".RR.K.RR.", "RR.KKK.RR", "RRR.K.RRR", ".RRR.RRR.", "..RR.RR.."]
    red, green = set(), set()
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch == "R":
                red.add((c, r))
            elif ch == "K":
                green.add((c, r))
    for r in range(8, 13):
        green.add((4, r))
    left = [(3, 11), (3, 10), (2, 10), (2, 9), (1, 9), (1, 8)]      # leaf: a 2-wide strip rising outward
    for c, r in left:
        green.add((c, r)); green.add((8 - c, r + 1))               # the other leaf one row lower
    return red, green


def main():
    fr, fg = frame()
    lr, lg = flower()
    pf, pl = 70.7 / 35, 3.2
    groups = [
        {"colour": "red", "pitch": pf, "x0": B / 2 - 35 * pf / 2, "y0": 54.0, "stroke": 0.8, "inset": 0.10, "cells": sorted(fr)},
        {"colour": "green", "pitch": pf, "x0": B / 2 - 35 * pf / 2, "y0": 54.0, "stroke": 0.8, "inset": 0.10, "cells": sorted(fg)},
        {"colour": "red", "pitch": pl, "x0": 51.35 - 9 * pl / 2, "y0": 8.0, "stroke": 1.15, "inset": 0.16, "cells": sorted(lr)},
        {"colour": "green", "pitch": pl, "x0": 51.35 - 9 * pl / 2, "y0": 8.0, "stroke": 1.15, "inset": 0.16, "cells": sorted(lg)},
    ]
    for g in groups:
        g["cells"] = [list(c) for c in g["cells"]]
    out = HERE.parent / "phones" / "a32_4g_tatreez_design.json"
    out.write_text(json.dumps({"groups": groups}))
    print(out, {(g["colour"], g["pitch"]): len(g["cells"]) for g in groups})


if __name__ == "__main__":
    main()
