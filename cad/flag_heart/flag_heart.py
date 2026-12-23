"""Flag hearts (Jordan / Palestine / Syria) to hang on a cord, 4 colours, printed face down.

Owner 2026-12-20: from his picture of three flag hearts; the loop must hang the heart properly ->
option B: a tube on top, the cord runs left-right through it, so the face always looks forward.

Layers (face down, mirrored so the flag reads right after turning over):
  z 0 .. FACE   flag colours (heart outline)
  z FACE .. T   heart body in the flag's top-stripe colour (one colour -> no swaps above FACE)
  tube          same colour, flat side on the bed, teardrop hole along X (prints without support)

python cad/flag_heart/flag_heart.py [--width 40] [--out cad/out/flag_heart]
"""
import argparse, json, sys
from pathlib import Path
import numpy as np
import trimesh
from shapely.geometry import Polygon, box
from shapely import affinity

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from threemf import write_bambu_3mf, write_bambu_3mf_multi, mark_changed  # noqa: E402

SLOTS = {"black": 1, "white": 2, "green": 3, "red": 4}
COLOURS = ["#161616", "#F4F4F0", "#1A9A3A", "#D61F26"]
FACE, T = 0.6, 2.0            # flag layer 0.6 mm = 3 layers at 0.2 (owner: fewer colour-swap layers; white may look a bit grey over black), total 2 mm
TUBE_R, HOLE_R, TUBE_L = 3.0, 1.4, 10.0   # tube outer radius, cord hole radius (2.8 mm: cords up to ~2 mm), length


def heart(width):
    t = np.linspace(0, 2 * np.pi, 400)
    x = 16 * np.sin(t) ** 3
    y = 13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t)
    h = Polygon(zip(x, y)).buffer(0)
    s = width / (h.bounds[2] - h.bounds[0])
    return affinity.scale(h, s, s, origin=(0, 0))


def star(cx, cy, R, n, r):
    a = np.pi / 2 + np.arange(2 * n) * np.pi / n
    rr = np.where(np.arange(2 * n) % 2 == 0, R, r)
    return Polygon(zip(cx + rr * np.cos(a), cy + rr * np.sin(a)))


def flag(name, H):
    """[(colour, polygon)] painted in order (later ones on top), clipped to the heart."""
    minx, miny, maxx, maxy = H.bounds
    W, h = maxx - minx, (maxy - miny) / 3
    b0, b1 = maxy - h, maxy - 2 * h
    def stripes(c):
        return [(c[0], box(minx, b0, maxx, maxy)), (c[1], box(minx, b1, maxx, b0)), (c[2], box(minx, miny, maxx, b1))]
    tri = Polygon([(minx, maxy), (minx + W * 0.5, (maxy + miny) / 2), (minx, miny)])
    k = W / 40
    if name == "jordan":
        return stripes(["black", "white", "green"]) + [("red", tri), ("white", star(minx + W * 0.2, (maxy + miny) / 2, 3.2 * k, 7, 1.5 * k))]
    if name == "palestine":
        return stripes(["black", "white", "green"]) + [("red", tri)]
    if name == "syria":
        cy = (b0 + b1) / 2
        return stripes(["green", "white", "black"]) + [("red", star(x0 * k, cy, 2.6 * k, 5, 1.05 * k)) for x0 in (-9, 0, 9)]
    raise SystemExit(f"unknown flag {name}")


def colour_regions(paint, H):
    """Flatten the painting order into non-overlapping regions per colour."""
    out, above = {}, None
    for c, p in reversed(paint):
        p = p.intersection(H)
        if above is not None:
            p = p.difference(above)
        above = p if above is None else above.union(p)
        out[c] = p if c not in out else out[c].union(p)
    return out


def prism(poly, z0, z1):
    poly = poly.simplify(0.01).buffer(0)
    ms = [trimesh.creation.extrude_polygon(g, z1 - z0) for g in getattr(poly, "geoms", [poly]) if g.area > 1e-6]
    m = trimesh.util.concatenate(ms)
    m.apply_translation((0, 0, z0))
    return m


def tube_block(H):
    """Tube on top of the heart, axis along X; its flat side lies on the bed. Returns (solid, hole) meshes."""
    hx = H.intersection(box(-TUBE_L / 2, -1e3, TUBE_L / 2, 1e3))
    yc = hx.bounds[3] + HOLE_R + 1.2                 # hole clear of the heart lobes under it
    zc = TUBE_R                                       # tube centre: its flat side on the bed, independent of the slab
    # profile in the (y, z) plane: slab-high block from the heart notch up to the tube + round top
    prof = box(H.bounds[3] - 10, 0, yc, T).union(box(yc - TUBE_R, 0, yc + TUBE_R, zc)).union(
        Polygon([(yc + TUBE_R * np.cos(a), zc + TUBE_R * np.sin(a)) for a in np.linspace(0, np.pi, 40)]
                + [(yc - TUBE_R, 0), (yc + TUBE_R, 0)]).buffer(0))
    # teardrop hole: circle + 45-degree roof (no support)
    a = np.linspace(-np.pi / 4, 5 * np.pi / 4, 40)
    hole = Polygon(list(zip(yc + HOLE_R * np.cos(a), zc - HOLE_R * np.sin(a))) + [(yc, zc + HOLE_R * np.sqrt(2))])
    def along_x(p, L):
        m = trimesh.creation.extrude_polygon(p.simplify(0.01).buffer(0), L)    # extruded along local z
        m.apply_transform(np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1]]))  # (y, z, along) -> (x, y, z)
        m.apply_translation((-L / 2, 0, 0))
        return m
    return along_x(prof, TUBE_L), along_x(hole, TUBE_L + 2), yc


def build(name, width):
    H = heart(width)
    regions = colour_regions(flag(name, H), H)
    body_colour = flag(name, H)[0][0]                 # top stripe colour
    solid, hole, _ = tube_block(H)
    body = prism(H, FACE, T).union(solid).difference(prism(H, -1, FACE)).difference(hole)
    parts = [(c, prism(p, 0, FACE), SLOTS[c]) for c, p in regions.items() if not p.is_empty]
    body_name = f"{body_colour}_body"
    parts.append((body_name, body, SLOTS[body_colour]))
    mx = np.diag([-1, 1, 1, 1])                       # face down: mirror so the flag reads right
    out = []
    for n, m, s in parts:
        m = m.copy(); m.apply_transform(mx); m.fix_normals()
        out.append((n, m, s))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--width", type=float, default=40.0)
    ap.add_argument("--out", default=str(HERE.parent / "out" / "flag_heart"))
    ap.add_argument("--flags", default="jordan,palestine,syria")
    ap.add_argument("--count", type=int, default=0, help="also write one plate with COUNT of each flag (5 per row)")
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    cfg = json.loads((HERE.parent / "config" / "bambu_project_4fil_pla.config").read_text())
    cfg["filament_colour"] = COLOURS
    cfg["filament_map_mode"], cfg["filament_map"] = "Manual", ["1"] * 4
    cfg["enable_prime_tower"], cfg["wipe_tower_x"], cfg["wipe_tower_y"] = "1", ["160"], ["230"]
    # one wall: with 2 walls the stars (3-6 mm) print as hollow outlines with gaps; with 1 the slicer fills them solid
    cfg["wall_loops"] = "1"
    mark_changed(cfg, ["wall_loops", "enable_prime_tower", "wipe_tower_x", "wipe_tower_y"])
    settings = json.dumps(cfg, indent=4)
    objs = []
    for i, f in enumerate(a.flags.split(",")):
        parts = build(f, a.width)
        for n, m, _ in parts:
            assert m.is_watertight, (f, n)
        lo = np.min([m.bounds[0] for _, m, _ in parts], axis=0); hi = np.max([m.bounds[1] for _, m, _ in parts], axis=0)
        print(f, "size", np.round(hi - lo, 2))
        write_bambu_3mf(out / f"flag_heart_{f}.3mf", parts, (175.0, 160.0), f"flag_heart_{f}", settings)
        objs.append((f"flag_heart_{f}", parts, (120 + (a.width + 12) * i, 150)))
    write_bambu_3mf_multi(out / "flag_hearts_3.3mf", objs, settings)
    if a.count:                                       # big batch (owner 2026-12-20: 10 of each); tower moved to the right
        cfg["wipe_tower_x"], cfg["wipe_tower_y"] = ["285"], ["150"]
        big, k, step = [], 0, a.width + 6
        for f, _, _ in [(o[0].split("_")[-1], 0, 0) for o in objs]:
            parts = build(f, a.width)
            for j in range(a.count):
                big.append((f"{f}_{j + 1}", parts, (35 + step * (k % 5), 278 - step * (k // 5)))); k += 1
        write_bambu_3mf_multi(out / f"flag_hearts_{k}.3mf", big, json.dumps(cfg, indent=4))
        for f in a.flags.split(","):                  # one plate per country (owner 2026-12-20)
            parts = build(f, a.width)
            one = [(f"{f}_{j + 1}", parts, (60 + step * (j % 5), 185 - step * (j // 5))) for j in range(a.count)]
            write_bambu_3mf_multi(out / f"flag_hearts_{f}_{a.count}.3mf", one, json.dumps(cfg, indent=4))
    print("->", out)


if __name__ == "__main__":
    main()
