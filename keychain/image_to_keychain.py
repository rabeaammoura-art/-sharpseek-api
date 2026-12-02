"""Flat 2/3-tone car-front picture  ->  keychain in the Pixely style (1 colour slab with cut-outs + separate plate insert).
  ORIGINAL_NUMBER=<number on the plate of FONT_3MF> python keychain/image_to_keychain.py PICTURE FONT_3MF [PLATE_NUMBER] [--width 90]
Picture rules: BLACK = body, WHITE inside the body = cut-out (through), GREY = recessed 1.2 mm (chrome rims), an empty white rectangle at the bottom
centre = the plate window, white outside = background.  The hanging loop is replaced by a centred ear; a 3-pointed star is drawn over the hood.
FONT_3MF = a keychain 3MF whose plate text gives the digit style (see plate_font.py).  Output: keychain/out_image/ (git-ignored)."""
import os, sys, json, argparse, numpy as np, cv2, trimesh
from shapely.geometry import Polygon, Point, box
from shapely.ops import unary_union
from shapely import affinity
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..'); OUT = os.path.join(HERE, 'out_image'); os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(ROOT, 'cad')); sys.path.insert(0, HERE)
from threemf import build_project_settings, write_bambu_3mf
import plate_font as pf
ap = argparse.ArgumentParser(); ap.add_argument('picture'); ap.add_argument('font3mf'); ap.add_argument('number', nargs='?', default=os.environ.get('PLATE_NUMBER', '00-00000'))
ap.add_argument('--width', type=float, default=90.0); a = ap.parse_args()
ORIGINAL = os.environ.get('ORIGINAL_NUMBER') or sys.exit('set ORIGINAL_NUMBER')
BODY_COLOUR = os.environ.get('BODY_COLOUR', '#2F4F73')
T, C, FL, BAR, REC = 3.5, 0.10, 0.7, 0.35, 1.2     # thickness, clearance, flange, hole erosion (bars get 0.7 mm thicker), recess depth

img = cv2.imread(a.picture, cv2.IMREAD_GRAYSCALE); H, W = img.shape; mm = a.width / W
white = img > 215; black = img < 80
k3 = np.ones((3, 3), np.uint8)
grey = cv2.morphologyEx(((img >= 80) & (img <= 215)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)) > 0          # thin anti-alias lines are not grey areas
ff = (white.astype(np.uint8) * 255).copy(); mask = np.zeros((H + 2, W + 2), np.uint8); cv2.floodFill(ff, mask, (0, 0), 128)
bg = ff == 128                                                      # white connected to the corner = background
body_px = ~bg; holes_px = white & body_px
def polys(mask_px, minarea_mm2=0.5):
    cs, hier = cv2.findContours(mask_px.astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); out = []
    if hier is None: return unary_union([])
    for i, c in enumerate(cs):
        if hier[0][i][3] != -1 or len(c) < 4: continue
        outer = [(x * mm, (H - y) * mm) for x, y in c[:, 0]]; holes = []
        j = hier[0][i][2]
        while j != -1:
            if len(cs[j]) >= 4: holes.append([(x * mm, (H - y) * mm) for x, y in cs[j][:, 0]])
            j = hier[0][j][0]
        p = Polygon(outer, holes).buffer(0)
        if p.area > minarea_mm2: out.append(p)
    return unary_union(out)
sil = polys(body_px).buffer(0.05)
sil = Polygon(max((sil.geoms if hasattr(sil, 'geoms') else [sil]), key=lambda q: q.area).exterior)
sb0 = sil.bounds; tops = []
for xx in np.linspace(sb0[0] + 0.3 * (sb0[2] - sb0[0]), sb0[0] + 0.7 * (sb0[2] - sb0[0]), 9):
    ln = sil.intersection(box(xx - 0.05, -1e3, xx + 0.05, 1e3)); tops.append(ln.bounds[3])
sil = sil.intersection(box(-1e3, -1e3, 1e3, float(np.median(tops)) - 0.4))      # cut the picture's own hanging loop above the hood line
hole_all = polys(holes_px, 0.3)
grey_all = polys(grey, 1.0)
sb = sil.bounds; cx = (sb[0] + sb[2]) / 2
# drop the picture's own loop: opening removes it, then add a centred ear
sil2 = sil.buffer(-2.0).buffer(2.0)
b2 = sil2.bounds
print('picture %dx%d px -> %.1f x %.1f mm' % (W, H, sb[2] - sb[0], sb[3] - sb[1]))
# plate window: the white hole at the bottom centre with a plate-like aspect
cands = []
for q in (hole_all.geoms if hasattr(hole_all, 'geoms') else [hole_all]):
    bb = q.bounds; w_, h_ = bb[2] - bb[0], bb[3] - bb[1]
    if 3.0 < w_ / max(h_, 1e-6) < 7.0 and abs((bb[0] + bb[2]) / 2 - cx) < 0.08 * (sb[2] - sb[0]) and bb[1] < sb[1] + 0.35 * (sb[3] - sb[1]): cands.append(q)
assert cands, 'no plate-like white rectangle at the bottom centre'
pl = max(cands, key=lambda q: q.area); pb = pl.bounds
PW, PH = max(pb[2] - pb[0], 27.0), max(pb[3] - pb[1], 6.4); pcx, pcy = (pb[0] + pb[2]) / 2, (pb[1] + pb[3]) / 2
window = box(pcx - PW / 2, pcy - PH / 2, pcx + PW / 2, pcy + PH / 2).buffer(0.8, join_style=1).buffer(-0.8, join_style=1)
# star: remove the picture's tiny holes near the top centre and draw a clean 3-pointed star
ring = [q for q in (hole_all.geoms if hasattr(hole_all, 'geoms') else [hole_all]) if q.area < 25 and abs(q.centroid.x - cx) < 0.06 * (sb[2] - sb[0]) and q.centroid.y > sb[1] + 0.62 * (sb[3] - sb[1])]
sx, sy = (unary_union(ring).centroid.x, unary_union(ring).centroid.y) if ring else (cx, sb[1] + 0.8 * (sb[3] - sb[1]))
ang = [90, 210, 330]; R, wd = 3.6, 1.0
star = unary_union([Polygon([(sx + wd * np.cos(np.radians(t + 90)), sy + wd * np.sin(np.radians(t + 90))), (sx + R * np.cos(np.radians(t)), sy + R * np.sin(np.radians(t))), (sx + wd * np.cos(np.radians(t - 90)), sy + wd * np.sin(np.radians(t - 90)))]) for t in ang] + [Point(sx, sy).buffer(wd)])
holes = [q for q in (hole_all.geoms if hasattr(hole_all, 'geoms') else [hole_all]) if q is not pl and q not in ring and q.area > 8.0]
holes = unary_union([q.buffer(-BAR, join_style=1) for q in holes]); holes = unary_union([q for q in (holes.geoms if hasattr(holes, 'geoms') else [holes]) if not q.is_empty and q.area > 3.0])
holes = unary_union([holes, star]).intersection(sil2.buffer(-1.2))
recess = grey_all.difference(unary_union([hole_all.buffer(0.1), window.buffer(1.0)])).intersection(sil2.buffer(-0.8)).buffer(-0.15)
recess = unary_union([q for q in (recess.geoms if hasattr(recess, 'geoms') else [recess]) if not q.is_empty and q.area > 2.0])
ear = Point(cx, b2[3] + 1.8).buffer(5.0, 48); eh = Point(cx, b2[3] + 2.3).buffer(2.3, 48)
outline = unary_union([sil2, ear]).difference(eh).buffer(0.03, join_style=2).buffer(-0.03, join_style=2)
body2d = outline.difference(holes).difference(window)
def ext(g, z0, z1):
    ms = []
    for q in (g.geoms if hasattr(g, 'geoms') else [g]):
        if q.area < 0.05: continue
        m = trimesh.creation.extrude_polygon(q.simplify(0.01), z1 - z0)
        if m.is_volume: ms.append(m)
    m = trimesh.boolean.union(ms, engine='manifold') if len(ms) > 1 else ms[0]; m.apply_translation([0, 0, z0]); return m
pocket = window.buffer(FL + C, join_style=2)
low = ext(body2d.difference(pocket), 0, 1.5); mid = ext(body2d, 1.5, T - REC); top = ext(body2d.difference(recess), T - REC, T)
body = trimesh.boolean.union([low, mid, top], engine='manifold')
cc = body.bounds.mean(axis=0); body.apply_translation([-cc[0], -cc[1], 0])
tpl = open(os.path.join(ROOT, 'cad', 'config', 'bambu_project_4fil_pla.config'), 'rb').read()
ps = json.loads(build_project_settings(tpl, [BODY_COLOUR, '#FFFFFF', '#101010', '#101010'], None)); ps['detect_thin_wall'] = '1'
write_bambu_3mf(os.path.join(OUT, 'keychain_body.3mf'), [('body', body, 1)], center=(140.0, 160.0), name='keychain_body', project_settings=json.dumps(ps)); body.export(os.path.join(OUT, 'keychain_body.stl'))
# plate insert
G = dict(trimesh.load(a.font3mf).geometry.items()); TEXT = [n for n in G if n.startswith('Plate_Text')][0]
label, glyphs, gh, x0, yb = pf.original_glyphs(G[TEXT], ORIGINAL)
ins_w = window.buffer(-C, join_style=2)
white_m = trimesh.boolean.union([ext(ins_w, 0, T - 0.5), ext(window.buffer(FL, join_style=2), 0, 1.5)], engine='manifold')
digits, xe = pf.number_polygon(glyphs, gh, a.number, 0.0, 0.0); kk = min((PH - 2.2) / gh, 4.4 / gh); digits = affinity.scale(digits, kk, kk, origin=(0, 0)); w = digits.bounds[2] - digits.bounds[0]
if w > PW - 3.0: digits = affinity.scale(digits, (PW - 3.0) / w, 1.0, origin=(0, 0)); w = PW - 3.0
hh = digits.bounds[3] - digits.bounds[1]; digits = affinity.translate(digits, pcx - w / 2 - digits.bounds[0], pcy - hh / 2 - digits.bounds[1]).buffer(0.1)
ink = ext(digits, T - 0.7, T - 0.1); c2 = white_m.bounds.mean(axis=0)
for m in (white_m, ink): m.apply_translation([-c2[0], -c2[1], 0])
p2 = json.loads(build_project_settings(tpl, ['#FFFFFF', '#101010', '#101010', '#101010'], (200.0, 120, 14))); p2['detect_thin_wall'] = '1'
write_bambu_3mf(os.path.join(OUT, 'plate_insert.3mf'), [('insert_white', white_m, 1), ('digits_black', ink, 2)], center=(140.0, 160.0), name='plate_insert', project_settings=json.dumps(p2))
white_m.export(os.path.join(OUT, 'insert_white.stl')); ink.export(os.path.join(OUT, 'insert_digits.stl'))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(11, 5.6)); ax.set_facecolor('#222')
for q in (body2d.geoms if hasattr(body2d, 'geoms') else [body2d]): ax.fill(*q.exterior.xy, color=BODY_COLOUR); [ax.fill(*i.xy, color='#222') for i in q.interiors]
for q in (recess.geoms if hasattr(recess, 'geoms') else [recess]): ax.fill(*q.exterior.xy, color='#7d94b0'); [ax.fill(*i.xy, color='#222') for i in q.interiors]
for q in (window.geoms if hasattr(window, 'geoms') else [window]): ax.fill(*q.exterior.xy, color='#fff')
for q in (digits.geoms if hasattr(digits, 'geoms') else [digits]): ax.fill(*q.exterior.xy, color='#111')
ax.set_aspect('equal'); ax.axis('off'); plt.savefig(os.path.join(OUT, 'preview.png'), dpi=90, facecolor='#222')
print('body', body.extents.round(1), 'plate window %.1f x %.1f' % (PW, PH), 'holes', len(holes.geoms) if hasattr(holes, 'geoms') else 1, 'recess parts', len(recess.geoms) if hasattr(recess, 'geoms') else 1)
