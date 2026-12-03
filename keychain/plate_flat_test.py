"""Small Jordanian plate (original digit style, frame, Arabic/English label) for the glue pocket, at the real size (default 19.0 x 3.6 mm).
  ORIGINAL_NUMBER=<number on FONT_3MF's plate> python keychain/plate_flat_test.py FONT_3MF [PLATE_NUMBER] [--w 19.0 --h 3.6]
Output keychain/out_plate/: plate_test.3mf (3 variants, printed FACE DOWN: black text = first 0.4 mm, flush) and plate_sticker.png (1200 dpi artwork at 1:1 for adhesive paper).
Variants differ only in how much the strokes are widened (0 / 0.05 / 0.10 mm per side) because at this size the original strokes are about one nozzle wide."""
import os, sys, json, argparse, numpy as np, trimesh
from shapely.geometry import box
from shapely.ops import unary_union
from shapely import affinity
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..'); OUT = os.path.join(HERE, 'out_plate'); os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(ROOT, 'cad')); sys.path.insert(0, HERE)
from threemf import build_project_settings, write_bambu_3mf
import plate_font as pf
ap = argparse.ArgumentParser(); ap.add_argument('font3mf'); ap.add_argument('number', nargs='?', default=os.environ.get('PLATE_NUMBER', '00-00000')); ap.add_argument('--w', type=float, default=19.0); ap.add_argument('--h', type=float, default=3.6)
ap.add_argument('--t', type=float, default=0.8, help='plate thickness (mm)')
ap.add_argument('--d', type=float, nargs='+', default=[0.0, 0.05, 0.10], help='stroke widening per side for each variant (mm)'); a = ap.parse_args()
ORIGINAL = os.environ.get('ORIGINAL_NUMBER') or sys.exit('set ORIGINAL_NUMBER')
G = dict(trimesh.load(a.font3mf).geometry.items()); TEXT = [n for n in G if n.startswith('Plate_Text')][0]
label, glyphs, gh, x0, yb = pf.original_glyphs(G[TEXT], ORIGINAL)
digits, xe = pf.number_polygon(glyphs, gh, a.number, x0, yb)
frame_r = max((q.bounds[2] for q in label if q.bounds[2] - q.bounds[0] > 10), default=None)
if frame_r is not None and xe > frame_r - 0.9: digits = affinity.scale(digits, (frame_r - 0.9 - x0) / (xe - x0), 1.0, origin=(x0, 0))
art0 = unary_union(label + [digits]).buffer(0); ab = art0.bounds
s_ = min((a.w - 0.5) / (ab[2] - ab[0]), (a.h - 0.4) / (ab[3] - ab[1]))
art0 = affinity.scale(art0, s_, s_, origin=((ab[0] + ab[2]) / 2, (ab[1] + ab[3]) / 2)); ab = art0.bounds
art0 = affinity.translate(art0, a.w / 2 - (ab[0] + ab[2]) / 2, a.h / 2 - (ab[1] + ab[3]) / 2)
print('artwork scaled x%.2f (original digit height %.2f mm -> %.2f mm)' % (s_, gh, gh * s_))
plate = box(0, 0, a.w, a.h).buffer(0.3, join_style=1).buffer(-0.3, join_style=1)
def ext(g, z0, z1):
    ms = [trimesh.creation.extrude_polygon(q.simplify(0.005), z1 - z0) for q in (g.geoms if hasattr(g, 'geoms') else [g]) if q.area > 0.005]
    m = trimesh.boolean.union([x for x in ms if x.is_volume], engine='manifold') if len(ms) > 1 else ms[0]; m.apply_translation([0, 0, z0]); return m
parts = []; whites = []; inks = []
for i, d in enumerate(a.d):
    art = art0.buffer(d, join_style=1) if d else art0
    ink = affinity.scale(art, -1, 1, origin=(a.w / 2, 0)).intersection(plate.buffer(-0.1))          # mirrored: printed face down, reads right from the bed side
    ox = i * (a.w + 4.0)
    w = trimesh.boolean.union([ext(plate.difference(ink), 0, 0.4), ext(plate, 0.4, a.t)], engine='manifold'); k = ext(ink, 0, 0.4)
    for m in (w, k): m.apply_translation([ox, 0, 0])
    whites.append(w); inks.append(k)
W = trimesh.util.concatenate(whites); K = trimesh.util.concatenate(inks); c = W.bounds.mean(axis=0)
for m in (W, K): m.apply_translation([-c[0], -c[1], 0])
tpl = open(os.path.join(ROOT, 'cad', 'config', 'bambu_project_4fil_pla.config'), 'rb').read()
ps = json.loads(build_project_settings(tpl, ['#FFFFFF', '#101010', '#101010', '#101010'], (200.0, 120, 14))); ps.update(detect_thin_wall='1', wall_generator='arachne', initial_layer_speed='20', initial_layer_infill_speed='20', elefant_foot_compensation='0')
# NOTE: do NOT set initial_layer_line_width: with it the slicer prints the first layer in the first filament only and the black text of layer 1 disappears (measured)
write_bambu_3mf(os.path.join(OUT, 'plate_test.3mf'), [('plates_white', W, 1), ('text_black', K, 2)], center=(140.0, 160.0), name='plate_test', project_settings=json.dumps(ps))
W.export(os.path.join(OUT, 'plates_white.stl')); K.export(os.path.join(OUT, 'plates_text.stl'))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.path import Path as MPath0; from matplotlib.patches import PathPatch as PP0
fig0, axs = plt.subplots(len(a.d), 1, figsize=(9, 2.1 * len(a.d)))
for ax0, d in zip(np.atleast_1d(axs), a.d):
    art = art0.buffer(d, join_style=1) if d else art0
    ax0.add_patch(plt.Rectangle((0, 0), a.w, a.h, fc='white', ec='#999', lw=0.5))
    for q in (art.geoms if hasattr(art, 'geoms') else [art]):
        rings = [q.exterior] + list(q.interiors); v = np.concatenate([np.asarray(r.coords) for r in rings]); cd = np.concatenate([[MPath0.MOVETO] + [MPath0.LINETO] * (len(r.coords) - 2) + [MPath0.CLOSEPOLY] for r in rings])
        ax0.add_patch(PP0(MPath0(v, cd), facecolor='black', edgecolor='none'))
    ax0.set_xlim(-0.5, a.w + 0.5); ax0.set_ylim(-0.3, a.h + 0.3); ax0.set_aspect('equal'); ax0.axis('off'); ax0.set_title('widening %.2f mm per side' % d, fontsize=8, loc='left')
fig0.tight_layout(); fig0.savefig(os.path.join(OUT, 'plate_variants.png'), dpi=110)
# 1:1 sticker artwork, 1200 dpi
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.path import Path as MPath; from matplotlib.patches import PathPatch
fig = plt.figure(figsize=(a.w / 25.4, a.h / 25.4), dpi=1200); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, a.w); ax.set_ylim(0, a.h); ax.axis('off')
for q in (art0.geoms if hasattr(art0, 'geoms') else [art0]):
    rings = [q.exterior] + list(q.interiors); v = np.concatenate([np.asarray(r.coords) for r in rings]); cd = np.concatenate([[MPath.MOVETO] + [MPath.LINETO] * (len(r.coords) - 2) + [MPath.CLOSEPOLY] for r in rings])
    ax.add_patch(PathPatch(MPath(v, cd), facecolor='black', edgecolor='none'))
fig.savefig(os.path.join(OUT, 'plate_sticker.png'), dpi=1200, facecolor='white'); print('written', OUT)
