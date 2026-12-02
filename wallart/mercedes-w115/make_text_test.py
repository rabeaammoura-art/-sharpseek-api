"""Text legibility coupon: black 0.4 mm 'ink' letters on a white base (as on the keychains in the reference video).
 python make_text_test.py -> out_50/test_text.3mf (git-ignored). White = slot 1, black = slot 2, one colour change at z=1.2."""
import os, sys, json, numpy as np, trimesh
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
from shapely.geometry import Polygon, box
from shapely import affinity
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'out_50'); os.makedirs(OUT, exist_ok=True)
FONTS = os.path.join(HERE, '..', '..', 'cad', 'fonts')
sys.path.insert(0, os.path.join(HERE, '..', '..', 'cad'))
from threemf import build_project_settings, write_bambu_3mf
NUMBER = sys.argv[1] if len(sys.argv) > 1 else os.environ.get('PLATE_NUMBER', '00-00000')   # the real number is never stored in the repo
BASE, INK = 1.2, 0.4
def geom(s, font):
    tp = TextPath((0, 0), s, size=10, prop=FontProperties(fname=os.path.join(FONTS, font))); g = None
    for ring in tp.to_polygons(closed_only=True):
        pg = Polygon(ring).buffer(0); g = pg if g is None else g.symmetric_difference(pg)
    return g
def fit(g, h):
    b = g.bounds; s = h / (b[3] - b[1]); g = affinity.scale(g, s, s, origin=(b[0], b[1])); b = g.bounds
    return affinity.translate(g, -b[0], -b[1])
rows = [  # (arabic font, height, dilation) | JORDAN height, dilation | digits height
    ('NotoKufiArabic-Bold.ttf', 3.0, 0.0, 1.6, 0.0, 3.4),
    ('NotoKufiArabic-Bold.ttf', 3.6, 0.08, 2.0, 0.05, 4.2),
    ('BalooBhaijaan2-ExtraBold.ttf', 3.6, 0.0, 2.4, 0.05, 4.8),
]
ink = []; y = 1.5
for fa, ha, da, hj, dj, hd in rows:
    a = fit(geom('الأردن', fa), ha).buffer(da); j = fit(geom('JORDAN', 'NotoSans-Bold.ttf'), hj).buffer(dj)
    d = fit(geom(NUMBER, 'NotoSans-Bold.ttf'), hd)
    ink += [affinity.translate(a, 2.0, y), affinity.translate(j, 14.0, y), affinity.translate(d, 29.0, y)]
    y += max(ha, hd) + 2.4
W, H = 29.0 + 28 + 2.0, y
base = trimesh.creation.extrude_polygon(box(0, 0, W, H), BASE)
txt = []
for g in ink:
    for q in (g.geoms if hasattr(g, 'geoms') else [g]):
        if q.area > 1e-3: m = trimesh.creation.extrude_polygon(q, INK); m.apply_translation([0, 0, BASE]); txt.append(m)
txt = trimesh.boolean.union(txt, engine='manifold')
c = base.bounds.mean(axis=0)
for m in (base, txt): m.apply_translation([-c[0], -c[1], 0])
tpl = json.dumps(json.loads(open(os.path.join(HERE, '..', '..', 'cad', 'config', 'bambu_project_4fil_petg.config'), 'rb').read())).encode()
ps = json.loads(build_project_settings(tpl, ['#FFFFFF', '#000000', '#000000', '#000000'], (200.0, 120, 14)))
ps['detect_thin_wall'] = '1'
write_bambu_3mf(os.path.join(OUT, 'test_text.3mf'), [('white_base', base, 1), ('black_ink', txt, 2)], center=(160.0, 160.0), name='W115_text_test', project_settings=json.dumps(ps))
base.export(os.path.join(OUT, 'test_text_white.stl')); txt.export(os.path.join(OUT, 'test_text_black.stl'))
print('plate', round(W, 1), 'x', round(H, 1), 'mm')
