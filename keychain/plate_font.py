"""The plate digits of the original keychain (narrow, 0.53 mm strokes) as a tiny font.
Digits and '-' that occur in the original text are traced from the original text mesh (its number is given as `original`); 0 4 6 9 are built in the same style."""
import numpy as np
from shapely.geometry import Polygon, box, LineString
from shapely.ops import unary_union
from shapely import affinity

CELL, GAP, STROKE = 2.1, 0.53, 0.53

def original_glyphs(text_mesh, original):
    """-> (label/frame polygons kept as they are, {char: polygon moved to origin}, height, x of the first digit, baseline y)"""
    z = (text_mesh.bounds[0][2] + text_mesh.bounds[1][2]) / 2
    s = text_mesh.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
    p, _ = s.to_2D(to_2D=np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, -z], [0, 0, 0, 1]]))
    allp = sorted(p.polygons_full, key=lambda q: q.bounds[0])
    totw = max(q.bounds[2] for q in allp) - min(q.bounds[0] for q in allp)
    frames = [q for q in allp if q.bounds[2] - q.bounds[0] > 0.6 * totw]               # a frame around the text is kept as it is
    polys = [q for q in allp if q not in frames]
    maxh = max(q.bounds[3] - q.bounds[1] for q in polys)
    x0 = min(q.bounds[0] for q in polys if q.bounds[3] - q.bounds[1] > 0.7 * maxh)          # first full-height glyph = first digit
    digits = [q for q in polys if q.bounds[0] >= x0 - 1e-6 and q.area > 0.05]
    label = frames + [q for q in polys if q.bounds[2] < x0 - 0.3]
    assert len(digits) == len(original), (len(digits), len(original))
    base = min(q.bounds[1] for q in digits if q.bounds[3] - q.bounds[1] > 0.7 * maxh)
    glyphs = {}
    for ch, q in zip(original, digits):
        b = q.bounds; glyphs.setdefault(ch, affinity.translate(q, -b[0], -base))        # keeps the height above the baseline ('-' stays in the middle)
    h = max(g.bounds[3] for k, g in glyphs.items() if k != '-')
    W = max(g.bounds[2] - g.bounds[0] for k, g in glyphs.items() if k not in '-1'); k = min(g.bounds[2] - g.bounds[0] for kk, g in glyphs.items() for k in [0] if kk == '1') if '1' in glyphs else STROKE
    # ---- digits the original does not contain: built in the same style ----
    if '8' in glyphs and ('0' not in glyphs or '6' not in glyphs or '9' not in glyphs):
        eight = glyphs['8']; ex = eight.exterior; holes = [Polygon(i) for i in eight.interiors]
        up = holes[0] if holes[0].centroid.y > holes[1].centroid.y else holes[1]
        if '0' not in glyphs: glyphs['0'] = Polygon(ex, [unary_union(holes).convex_hull.exterior.coords])
        six = Polygon(ex, [h_.exterior.coords for h_ in holes]).difference(box(up.bounds[2], up.bounds[1], W + 5, h + 1)).difference(box(W * 0.78, up.bounds[3] - 0.01, W + 5, h + 1)).buffer(0)
        if '6' not in glyphs: glyphs['6'] = six
        if '9' not in glyphs: glyphs['9'] = affinity.rotate(six, 180, origin=((six.bounds[0] + six.bounds[2]) / 2, h / 2))
    if '4' not in glyphs:
        ln = lambda a, b_: LineString([a, b_]).buffer(k / 2, cap_style=2, join_style=2)
        glyphs['4'] = unary_union([ln((W * 0.7, 0), (W * 0.7, h)), ln((W * 0.7, h), (0, h * 0.3)), ln((0, h * 0.3), (W, h * 0.3))]).buffer(0)
    if '5' not in glyphs:
        five = unary_union([box(0, h - k, W, h), box(0, h * 0.5, k, h), box(0, h * 0.5 - k / 2, W, h * 0.5 + k / 2), box(W - k, 0, W, h * 0.5), box(0, 0, W, k)]).buffer(0)
        glyphs['5'] = five
    if '2' not in glyphs and '5' in glyphs:
        f = glyphs['5']; glyphs['2'] = affinity.scale(f, -1, 1, origin=((f.bounds[0] + f.bounds[2]) / 2, 0))
        # a real 2 has its bar at the bottom and the stem on the upper right / lower left: mirrored 5 already is that
    return label, glyphs, h, x0, base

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
