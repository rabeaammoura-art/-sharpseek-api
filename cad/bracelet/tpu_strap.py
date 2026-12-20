"""Slim plain TPU strap + sliding keeper loop (3D ZT design, approved by the owner 2026-12-20).

    python cad/bracelet/tpu_strap.py [out_dir]          -> strap.stl, loop.stl, strap_loop_test.3mf, straps_loops_x20.3mf

Strap 199 x 8 x 1.6 mm, 7 holes d3.5 (x = 5..41, step 6), stud at x=194 (neck d3 x 1.5, head d4 x 1.5).
Loop: separate, opening 8.9 x 3.8 (holds the strap + the spare end: 2 x 1.6 + 0.6), walls 1.2, 4 mm long, printed flat.
It goes on from the hole end; it cannot come off over the stud (stud 4.6 high > 3.8).
For the Bambu GUI: slice once with bambu_slice.py (TPU on nozzle 2) and run clear_tpu_settings.py --purge-only on input.3mf.
"""
import sys, pathlib, trimesh
from shapely.geometry import Point, box, LineString
from shapely.ops import unary_union
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from threemf import write_bambu_3mf_multi, build_project_settings

W, T, L = 8.0, 1.6, 199.0
HOLE_D, HOLES_X = 3.5, range(5, 42, 6)
STUD_X, NECK_D, HEAD_D, NECK_H, HEAD_H = 194.0, 3.0, 4.0, 1.5, 1.5
LOOP_GAP_W, LOOP_GAP_H, LOOP_WALL, LOOP_LEN = 0.9, 0.6, 1.2, 4.0
COLOUR = "#6A3FB0"


def ex(p, z0, z1):
    m = trimesh.util.concatenate([trimesh.creation.extrude_polygon(q, z1 - z0) for q in getattr(p, "geoms", [p])])
    m.apply_translation([0, 0, z0]); return m


def strap():
    body = LineString([(W / 2, 0), (L - W / 2, 0)]).buffer(W / 2, 32)
    body = body.difference(unary_union([Point(x, 0).buffer(HOLE_D / 2, 48) for x in HOLES_X]))
    parts = [ex(body, 0, T), ex(Point(STUD_X, 0).buffer(NECK_D / 2, 48), T - 0.01, T + NECK_H),
             ex(Point(STUD_X, 0).buffer(HEAD_D / 2, 48), T + NECK_H, T + NECK_H + HEAD_H)]
    m = trimesh.boolean.union(parts, engine="manifold"); m.apply_translation(-m.bounds.mean(0) * [1, 1, 0]); return m


def loop():
    ow, oh = W + LOOP_GAP_W, 2 * T + LOOP_GAP_H
    outer = box(-ow / 2 - LOOP_WALL, -oh / 2 - LOOP_WALL, ow / 2 + LOOP_WALL, oh / 2 + LOOP_WALL).buffer(-1.4, 32).buffer(1.4, 32)
    inner = box(-ow / 2, -oh / 2, ow / 2, oh / 2).buffer(-0.5, 32).buffer(0.5, 32)
    return trimesh.creation.extrude_polygon(outer.difference(inner), LOOP_LEN)


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "cad/out/bracelet"); out.mkdir(parents=True, exist_ok=True)
    s, lp = strap(), loop()
    s.export(out / "strap.stl"); lp.export(out / "loop.stl")
    tpl = (pathlib.Path(__file__).resolve().parents[1] / "config/bambu_project_4fil_pla.config").read_bytes()
    ps = build_project_settings(tpl, [COLOUR] * 4, None, 2)
    write_bambu_3mf_multi(str(out / "strap_loop_test.3mf"), [("strap", [("tpu", s, 1)], (175, 160)), ("loop", [("tpu", lp, 1)], (175, 180))], ps)
    objs = [(f"strap_{i + 1}", [("tpu", s.copy(), 1)], (175, 14 + i * 10.5)) for i in range(20)]
    objs += [(f"loop_{i + 1}", [("tpu", lp.copy(), 1)], (105 + (i % 10) * 15, 236 + (i // 10) * 14)) for i in range(20)]
    write_bambu_3mf_multi(str(out / "straps_loops_x20.3mf"), objs, ps)
    print("strap", s.extents.round(2), s.is_watertight, "| loop", lp.extents.round(2), lp.is_watertight, "->", out)
