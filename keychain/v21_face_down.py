"""v21 keychain printed FACE DOWN (front on the bed, smooth) with a 27x6.8 mm plate pocket (open at the front) in the middle of the bumper.
  python keychain/v21_face_down.py INPUT.3mf [--pw 27 --ph 6.8 --cy 5.0 --clear 0.3 --depth 1.0 --rot]
Layers in the file (after turning the car over): colour layer 0-0.8 (black details 1, green 2, white 3), black backing above it (1).
Output keychain/out_v21fd/ (git-ignored): keychain_v21_facedown.3mf, preview.png."""
import os, sys, json, argparse, numpy as np, trimesh
from shapely.geometry import box
from shapely.ops import unary_union
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..'); OUT = os.path.join(HERE, 'out_v21fd'); os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(ROOT, 'cad')); from threemf import build_project_settings, write_bambu_3mf
ap = argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('--pw', type=float, default=27.0); ap.add_argument('--ph', type=float, default=6.8)
ap.add_argument('--cy', type=float, default=5.0); ap.add_argument('--clear', type=float, default=0.3); ap.add_argument('--depth', type=float, default=1.0); a = ap.parse_args()
G = dict(trimesh.load(a.src).geometry.items()); ZB, ZT = 2.7, 3.5
def section(m, z):
    s = m.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
    p, _ = s.to_2D(to_2D=np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, -z], [0, 0, 0, 1]]))
    return unary_union(list(p.polygons_full)).buffer(0)
def ext(g, z0, z1):
    ms = [trimesh.creation.extrude_polygon(q.simplify(0.005), z1 - z0) for q in (g.geoms if hasattr(g, 'geoms') else [g]) if q.area > 0.01]
    m = trimesh.boolean.union([x for x in ms if x.is_volume], engine='manifold') if len(ms) > 1 else ms[0]; m.apply_translation([0, 0, z0]); return m
cx = 30.0; pocket = box(cx - a.pw / 2 - a.clear, a.cy - a.ph / 2 - a.clear, cx + a.pw / 2 + a.clear, a.cy + a.ph / 2 + a.clear).buffer(0.4, join_style=1).buffer(-0.4, join_style=1)
back = section(G['Black_Backing'], 1.0)
parts = [('Black_Backing', ext(back.difference(pocket), ZB, ZT + 2.0), 1)] if False else None
# backing: cut the pocket only in its top (pocket depth beyond the 0.8 colour layer)
extra = a.depth - (ZT - ZB)
bk = G['Black_Backing'].copy()
parts = []
back_lo = ext(back, 0.0, ZB - max(extra, 0)); parts.append(('Black_Backing', back_lo, 1))
if extra > 0: parts.append(('Black_Backing_top', ext(back.difference(pocket), ZB - extra, ZB), 1))
zm = (ZB + ZT) / 2; gre = section(G['Green_Body'], zm); whi = section(G['White_Lights'], zm)
# every spot not green/white/pocket in the colour layer becomes BLACK (flush): printed face down, a recess would have to bridge over air
blk = back.difference(unary_union([gre, whi, pocket])).buffer(0)
parts.append(('Black_Details', ext(blk, ZB, ZT), 1)); parts.append(('Green_Body', ext(gre.difference(pocket), ZB, ZT), 2)); parts.append(('White_Lights', ext(whi.difference(pocket), ZB, ZT), 3))
# turn the car over (rotate 180 deg about Y): front -> bed
c = trimesh.util.concatenate([m for _, m, _ in parts]).bounds.mean(axis=0); R = trimesh.transformations.rotation_matrix(np.pi, [0, 1, 0])
out = []
for n, m, s in parts:
    m = m.copy(); m.apply_transform(R); out.append((n, m, s))
mn = np.min([m.bounds[0] for _, m, _ in out], axis=0); c = np.mean([m.bounds.mean(axis=0) for _, m, _ in out], axis=0)
out = [(n, (lambda mm: (mm.apply_translation([-c[0], -c[1], -mn[2]]), mm)[1])(m), s) for n, m, s in out]
tpl = open(os.path.join(ROOT, 'cad', 'config', 'bambu_project_4fil_pla.config'), 'rb').read()
ps = json.loads(build_project_settings(tpl, ['#101010', '#3D6B3A', '#F4F4F4', '#101010'], (200.0, 120, 14))); ps['detect_thin_wall'] = '1'
write_bambu_3mf(os.path.join(OUT, 'keychain_v21_facedown.3mf'), out, center=(140.0, 160.0), name='keychain_v21_facedown', project_settings=json.dumps(ps))
for n, m, s in out: print(n, 'z %.2f..%.2f' % (m.bounds[0][2], m.bounds[1][2]), 'slot', s)
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(11, 7.2)); ax.set_facecolor('#555')
colr = {'Black_Backing': '#1b1b1b', 'Black_Backing_top': '#1b1b1b', 'Green_Body': '#3d6b3a', 'Black_Details': '#050505', 'White_Lights': '#f2f2f2'}
for n, m0, s in parts:     # front view (before turning over), top faces of the colour layer; pocket shows the backing
    f = m0.faces[m0.face_normals[:, 2] > 0.9]
    if len(f): ax.tripcolor(m0.vertices[:, 0], m0.vertices[:, 1], f, np.zeros(len(m0.vertices)), cmap=matplotlib.colors.ListedColormap([colr[n]]), vmin=0, vmax=1)
px, py = pocket.exterior.xy; ax.plot(px, py, color='#e33', lw=1)
ax.set_aspect('equal'); ax.axis('off'); plt.tight_layout(); plt.savefig(os.path.join(OUT, 'preview.png'), dpi=95, facecolor='#555'); print('written', OUT)
