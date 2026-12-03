"""Jordanian plate test with the label re-laid out: 'الأردن' lowered, 'JORDAN' raised (0.45 mm between), each word scaled on its own, digits as tested.
  ORIGINAL_NUMBER=<number on FONT_3MF's plate> python keychain/plate_label_test.py FONT_3MF [PLATE_NUMBER] [--w 27 --h 6.8 --t 1.0 --d 1.0 1.08 1.16]
Printed FACE DOWN (black text = first 0.4 mm). Variants differ only in the size of the two words (multipliers).
Output keychain/out_plate3/: plate_test3.3mf, plate_variants3.png.  Settings in the file: detect_thin_wall, arachne, first layer speed 20, elephant foot 0
(NOT initial_layer_line_width: it removes the black first layer)."""
import os, sys, json, argparse, numpy as np, trimesh
from shapely.geometry import box
from shapely.ops import unary_union
from shapely import affinity
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..'); OUT = os.path.join(HERE, 'out_plate3'); os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(ROOT, 'cad')); sys.path.insert(0, HERE)
from threemf import build_project_settings, write_bambu_3mf
import plate_font as pf
ap = argparse.ArgumentParser(); ap.add_argument('font3mf'); ap.add_argument('number', nargs='?', default=os.environ.get('PLATE_NUMBER', '00-00000'))
ap.add_argument('--w', type=float, default=27.0); ap.add_argument('--h', type=float, default=6.8); ap.add_argument('--t', type=float, default=1.0)
ap.add_argument('--d', type=float, nargs='+', default=[1.6, 1.8, 2.0], help='size multipliers of the two words, one per variant (no widening: widening made the slicer drop the black first layer)'); ap.add_argument('--sa', type=float, default=1.0); ap.add_argument('--sj', type=float, default=1.55)
ap.add_argument('--sd', type=float, default=0.96); ap.add_argument('--fr', type=float, default=0.45); ap.add_argument('--vgap', type=float, default=0.45); a = ap.parse_args()
ORIGINAL = os.environ.get('ORIGINAL_NUMBER') or sys.exit('set ORIGINAL_NUMBER')
G = dict(trimesh.load(a.font3mf).geometry.items()); TEXT = [n for n in G if n.startswith('Plate_Text')][0]
label, glyphs, gh, x0, yb = pf.original_glyphs(G[TEXT], ORIGINAL)
digits0, xe = pf.number_polygon(glyphs, gh, a.number, x0, yb)
ws = [q for q in label if q.bounds[2] - q.bounds[0] < 10]; b0 = unary_union(ws).bounds; ymid = (b0[1] + b0[3]) / 2
print('arabic stroke est mm at x1:', round(2*unary_union([q for q in ws]).area/unary_union(ws).length,3)) if False else None
ar = unary_union([q for q in ws if (q.bounds[1] + q.bounds[3]) / 2 > ymid - 0.2]); jo = unary_union([q for q in ws if (q.bounds[1] + q.bounds[3]) / 2 <= ymid - 0.2])
PW, PH, FR = a.w, a.h, a.fr
def norm(g, s, bold):
    b = g.bounds; g = affinity.scale(g, s, s, origin=(b[0], b[1]))
    if bold: g = g.buffer(bold, join_style=1)
    b = g.bounds; return affinity.translate(g, -b[0], -b[1])
def layout(mult):
    bold = 0; sa, sj = a.sa * mult, a.sj * mult
    sd = a.sd
    while True:
        A = norm(ar, a.sa * mult, bold); J = norm(jo, 0.001, bold); wa, ha = A.bounds[2:4]; wj, hj = 0.0, 0.0
        dg = affinity.scale(digits0, sd, sd, origin=(0, 0)); db = dg.bounds; lw = wa
        inner_l, inner_r = 0.3 + FR + 0.55, PW - 0.3 - FR - 0.55; hgap = 0.5
        spare = inner_r - inner_l - (lw + hgap + (db[2] - db[0]))
        if spare >= 0.0 or sd < 0.88: break
        sd -= 0.01                                                    # squeeze the digits a hair if the row is too wide
    xs = inner_l + max(spare, 0) / 2; blk = ha; y0 = PH / 2 - blk / 2
    A = affinity.translate(A, xs + (lw - wa) / 2, y0)
    dg = affinity.translate(dg, xs + lw + hgap - db[0], PH / 2 - (db[1] + db[3]) / 2)
    frame = box(0.3, 0.3, PW - 0.3, PH - 0.3).difference(box(0.3 + FR, 0.3 + FR, PW - 0.3 - FR, PH - 0.3 - FR))
    return unary_union([dg, A, frame]).buffer(0), dict(sd=sd, spare=spare, dh=(db[3] - db[1]), A=(wa, ha), J=(wj, hj))
plate = box(0, 0, PW, PH).buffer(0.3, join_style=1).buffer(-0.3, join_style=1)
def ext(g, z0, z1):
    ms = [trimesh.creation.extrude_polygon(q.simplify(0.005), z1 - z0) for q in (g.geoms if hasattr(g, 'geoms') else [g]) if q.area > 0.005]
    m = trimesh.boolean.union([x for x in ms if x.is_volume], engine='manifold') if len(ms) > 1 else ms[0]; m.apply_translation([0, 0, z0]); return m
arts = []; whites = []; inks = []
for i, d in enumerate(a.d):
    art, info = layout(d); arts.append(art); print('variant x%.2f:' % d, {k: (tuple(round(x, 2) for x in v) if isinstance(v, tuple) else round(v, 2)) for k, v in info.items()})
    ink = affinity.scale(art, -1, 1, origin=(PW / 2, 0)).intersection(plate.buffer(-0.1)); ox = i * (PW + 4.0)         # mirrored: printed face down
    w = trimesh.boolean.union([ext(plate.difference(ink), 0, 0.4), ext(plate, 0.4, a.t)], engine='manifold'); k = ext(ink, 0, 0.4)
    for m in (w, k): m.apply_translation([ox, 0, 0])
    whites.append(w); inks.append(k)
W = trimesh.util.concatenate(whites); K = trimesh.util.concatenate(inks); c = W.bounds.mean(axis=0)
for m in (W, K): m.apply_translation([-c[0], -c[1], 0])
tpl = open(os.path.join(ROOT, 'cad', 'config', 'bambu_project_4fil_pla.config'), 'rb').read()
ps = json.loads(build_project_settings(tpl, ['#FFFFFF', '#101010', '#101010', '#101010'], (200.0, 120, 14)))
ps.update(detect_thin_wall='1', wall_generator='arachne', initial_layer_speed='20', initial_layer_infill_speed='20', elefant_foot_compensation='0')
write_bambu_3mf(os.path.join(OUT, 'plate_test3.3mf'), [('plates_white', W, 1), ('text_black', K, 2)], center=(140.0, 160.0), name='plate_test3', project_settings=json.dumps(ps))
W.export(os.path.join(OUT, 'plates_white.stl')); K.export(os.path.join(OUT, 'plates_text.stl'))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.path import Path as MPath; from matplotlib.patches import PathPatch as PP
fig, axs = plt.subplots(len(a.d), 1, figsize=(9, 2.2 * len(a.d)))
for ax, d, art in zip(np.atleast_1d(axs), a.d, arts):
    ax.add_patch(plt.Rectangle((0, 0), PW, PH, fc='white', ec='#999', lw=0.5))
    for q in (art.geoms if hasattr(art, 'geoms') else [art]):
        rings = [q.exterior] + list(q.interiors); v = np.concatenate([np.asarray(r.coords) for r in rings]); cd = np.concatenate([[MPath.MOVETO] + [MPath.LINETO] * (len(r.coords) - 2) + [MPath.CLOSEPOLY] for r in rings]); ax.add_patch(PP(MPath(v, cd), facecolor='black', edgecolor='none'))
    ax.set_xlim(-0.4, PW + 0.4); ax.set_ylim(-0.3, PH + 0.3); ax.set_aspect('equal'); ax.axis('off'); ax.set_title('words x%.2f' % d, fontsize=8, loc='left')
fig.tight_layout(); fig.savefig(os.path.join(OUT, 'plate_variants3.png'), dpi=110); print('written', OUT)
