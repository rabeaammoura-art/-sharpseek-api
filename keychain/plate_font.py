"""The plate digits of the original keychain (narrow, 0.53 mm strokes) as a tiny font.
Digits and '-' that occur in the original text are traced from the original text mesh (its number is given as `original`); 0 4 6 9 are built in the same style."""
import numpy as np
from shapely.geometry import Polygon, box, LineString
from shapely.ops import unary_union
from shapely import affinity

CELL, GAP, STROKE = 2.1, 0.53, 0.53

def original_glyphs(text_mesh, original):
    """-> (label polygons left of the digits, {char: polygon moved to origin}, height)"""
    z = (text_mesh.bounds[0][2] + text_mesh.bounds[1][2]) / 2
    s = text_mesh.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
    p, _ = s.to_2D(to_2D=np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, -z], [0, 0, 0, 1]]))
    polys = sorted(p.polygons_full, key=lambda q: q.bounds[0])
    digits = [q for q in polys if q.bounds[3] - q.bounds[1] > 3.0 or (q.bounds[2] - q.bounds[0] > 0.6 and q.bounds[0] > 43 and q.bounds[0] < 44)]
    digits = sorted(digits, key=lambda q: q.bounds[0])
    assert len(digits) == len(original), (len(digits), [q.bounds for q in digits])
    x0 = digits[0].bounds[0]
    label = [q for q in polys if q.bounds[2] < x0 - 0.3]
    glyphs, base = {}, min(q.bounds[1] for q in digits if q.bounds[3] - q.bounds[1] > 3.0)
    for ch, q in zip(original, digits):
        b = q.bounds; glyphs.setdefault(ch, affinity.translate(q, -b[0], -(base if ch != '-' else b[1])))
        if ch == '-': glyphs[ch] = affinity.translate(q, -b[0], -base)      # keep its height above the baseline
    h = max(g.bounds[3] for k, g in glyphs.items() if k != '-')
    # ---- synthesised digits (same cell, stroke, height) ----
    W, H, k = CELL, h, STROKE
    eight = glyphs['8']; ex = eight.exterior
    holes = [Polygon(i) for i in eight.interiors]
    # 0: the outline of the 8 with one tall hole
    glyphs['0'] = Polygon(ex, [unary_union(holes).convex_hull.exterior.coords])
    # 6: the 8 without the right wall of its upper loop; 9 = the 6 turned by 180 degrees
    up = holes[0] if holes[0].centroid.y > holes[1].centroid.y else holes[1]
    six = Polygon(ex, [h_.exterior.coords for h_ in holes]).difference(box(up.bounds[2], up.bounds[1], W + 5, H + 1)).difference(box(W * 0.78, up.bounds[3] - 0.01, W + 5, H + 1)).buffer(0)   # open upper right, shorter top bar
    glyphs['6'] = six
    glyphs['9'] = affinity.rotate(six, 180, origin=((six.bounds[0] + six.bounds[2]) / 2, H / 2))
    four = unary_union([LineString([(W * 0.7, 0), (W * 0.7, H)]).buffer(k / 2, cap_style=2, join_style=2),
                        LineString([(W * 0.7, H), (0, H * 0.3)]).buffer(k / 2, cap_style=2, join_style=2),
                        LineString([(0, H * 0.3), (W, H * 0.3)]).buffer(k / 2, cap_style=2, join_style=2)]).buffer(0)
    glyphs['4'] = four
    return label, glyphs, h, x0

def number_polygon(glyphs, h, number, x0, y0):
    """lay the digits out like the original: cell 2.1 mm per digit (glyph centred in it), 0.53 mm gap, '-' narrow"""
    out, x = [], x0
    for ch in number:
        if ch not in glyphs: continue
        g = glyphs[ch]; w = g.bounds[2] - g.bounds[0]; cw = w if ch == '-' else CELL
        gx = x + (cw - w) / 2 - g.bounds[0]
        out.append(affinity.translate(g, gx, y0))
        x += cw + GAP
    return unary_union(out).buffer(0), x - GAP
