"""Takes a 'v21' style keychain 3MF (Black_Backing 2.7 mm + 0.8 mm colour layer: Black_Details, Green_Body, White_Lights, License_Plate_Blank)
and turns the blank plate into an empty POCKET (to glue a plate in later), assigns the filaments and writes the printable files.
  python keychain/v21_plate_pocket.py INPUT.3mf [--clear 0.15]
Output: keychain/out_v21/ (git-ignored): keychain_v21_pocket.3mf (black 1, body colour 2, white 3), plate_blank.3mf (the plate to glue)."""
import os, sys, json, argparse, numpy as np, trimesh
from shapely.ops import unary_union
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..'); OUT = os.path.join(HERE, 'out_v21'); os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(ROOT, 'cad')); from threemf import build_project_settings, write_bambu_3mf
ap = argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('--clear', type=float, default=0.15); a = ap.parse_args()
G = dict(trimesh.load(a.src).geometry.items())
def section(m, z):
    s = m.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
    p, _ = s.to_2D(to_2D=np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, -z], [0, 0, 0, 1]]))
    return unary_union(list(p.polygons_full)).buffer(0)
def ext(g, z0, z1):
    ms = [trimesh.creation.extrude_polygon(q.simplify(0.005), z1 - z0) for q in (g.geoms if hasattr(g, 'geoms') else [g]) if q.area > 0.01]
    m = trimesh.boolean.union([x for x in ms if x.is_volume], engine='manifold') if len(ms) > 1 else ms[0]
    m.apply_translation([0, 0, z0]); return m
blank = G['License_Plate_Blank']; z0, z1 = blank.bounds[0][2], blank.bounds[1][2]; zm = (z0 + z1) / 2
plate = section(blank, zm); pocket = plate.buffer(a.clear, join_style=2)
print('plate %.1f x %.1f mm, thickness %.2f mm, pocket clearance %.2f' % (plate.bounds[2] - plate.bounds[0], plate.bounds[3] - plate.bounds[1], z1 - z0, a.clear))
parts = [('Black_Backing', G['Black_Backing'], 1)]
for n, slot in (('Black_Details', 1), ('Green_Body', 2), ('White_Lights', 3)):
    g = section(G[n], zm).difference(pocket)
    parts.append((n, ext(g, z0, z1), slot)); print(n, 'cut by the pocket: %.1f mm2' % (section(G[n], zm).intersection(pocket).area))
c = trimesh.util.concatenate([m for _, m, _ in parts]).bounds.mean(axis=0)
parts = [(n, (lambda mm: (mm.apply_translation([-c[0], -c[1], 0]), mm)[1])(m.copy()), s) for n, m, s in parts]
tpl = open(os.path.join(ROOT, 'cad', 'config', 'bambu_project_4fil_pla.config'), 'rb').read()
ps = json.loads(build_project_settings(tpl, ['#101010', '#3D6B3A', '#F4F4F4', '#101010'], (200.0, 120, 14))); ps['detect_thin_wall'] = '1'
write_bambu_3mf(os.path.join(OUT, 'keychain_v21_pocket.3mf'), parts, center=(140.0, 160.0), name='keychain_v21_pocket', project_settings=json.dumps(ps))
for n, m, s in parts: m.export(os.path.join(OUT, n + '.stl'))
# the plate to glue: same footprint, 0.2 mm smaller all round than the pocket, same thickness, white
pl = ext(plate.buffer(-0.0, join_style=2), 0.0, z1 - z0); pl.apply_translation([-pl.bounds.mean(axis=0)[0], -pl.bounds.mean(axis=0)[1], 0])
p1 = json.loads(build_project_settings(tpl, ['#F4F4F4', '#101010', '#101010', '#101010'], None))
write_bambu_3mf(os.path.join(OUT, 'plate_blank.3mf'), [('plate', pl, 1)], center=(140.0, 160.0), name='plate_blank', project_settings=json.dumps(p1)); pl.export(os.path.join(OUT, 'plate_blank.stl'))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(11, 7.2)); ax.set_facecolor('#555'); colr = {'Black_Backing': '#1b1b1b', 'Green_Body': '#3d6b3a', 'Black_Details': '#050505', 'White_Lights': '#f2f2f2'}
for n in ['Black_Backing', 'Green_Body', 'Black_Details', 'White_Lights']:
    m = dict((k, v) for k, v, _ in parts)[n]; f = m.faces[m.face_normals[:, 2] > 0.9]
    ax.tripcolor(m.vertices[:, 0], m.vertices[:, 1], f, np.zeros(len(m.vertices)), cmap=matplotlib.colors.ListedColormap([colr[n]]), vmin=0, vmax=1)
ax.set_aspect('equal'); ax.axis('off'); plt.tight_layout(); plt.savefig(os.path.join(OUT, 'preview.png'), dpi=95, facecolor='#555')
print('written', OUT)
