"""Petra Treasury key holder made from a THIRD-PARTY standing model (the owner has the designer's OK).

The model itself is NOT in git: pass its 3MF/STL path. This script only adds my own work:
  * scales the model uniformly to WIDTH (the owner wants the designer's Treasury unchanged),
  * cuts the back flat and fills every hidden void behind what is seen from the front (a relief),
    so it prints FACE UP (back on the bed) with no supports (the original needs tree supports upright),
  * a base band under it with a raised rail, 5 printed hooks (lip with a 45 deg back, no supports)
    and 2 keyhole slots in the back (on the bed side) for wall screws.
Output STL is in print orientation (back on the bed, top of the wall piece toward +Y).
Usage: python petra_keyholder.py model.3mf out_dir [--width 200] [--band 40] [--band-depth 36] [--rail-z 18]
Defaults keep the designer's proportions (owner 2026-12-16: 'use the same file'). Old previews: v2 = --y-scale 2 --band 38
--band-depth 20, v3 = v2 + --z-stretch 1.3 (both rejected).
Writes petra_stone.stl + petra_metal.stl (two colours) and petra_keyholder.stl (one colour).
"""
import argparse, math
from pathlib import Path
import numpy as np
import trimesh
import manifold3d as mf
from shapely.geometry import Polygon, box, Point
from shapely.ops import unary_union

Y_CUT_ORIG = 82.0      # back cut plane in the original model's Y (deepest point seen from the front is ~81.2)


def to_mf(m):
    return mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))


def to_tm(M):
    g = M.to_mesh()
    return trimesh.Trimesh(np.asarray(g.vert_properties)[:, :3], np.asarray(g.tri_verts), process=True)


def extrude_yz(profile_yz, x0, x1):
    """polygon in the (y, z) plane extruded along X from x0 to x1."""
    m = trimesh.creation.extrude_polygon(Polygon(profile_yz).buffer(0).simplify(0.02), x1 - x0)
    m.merge_vertices()
    m.apply_transform(np.array([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1.0]]))
    if m.volume < 0:
        m.invert()
    return m


def extrude_xz(poly_xz, y0, y1):
    """polygon in the (x, z) plane extruded along Y from y0 to y1 (y1 > y0)."""
    m = trimesh.creation.extrude_polygon(poly_xz.buffer(0).simplify(0.02), y1 - y0)
    m.merge_vertices()
    m.apply_transform(np.array([[1, 0, 0, 0], [0, 0, 1, y0], [0, 1, 0, 0], [0, 0, 0, 1.0]]))
    if m.volume < 0:
        m.invert()
    return m


def slot(cx, z0, z1, w):
    r = w / 2
    return unary_union([Point(cx, z0).buffer(r, 48), box(cx - r, z0, cx + r, z1), Point(cx, z1).buffer(r, 48)])


def sweep_back(m):
    """Fill everything behind the front-visible surface down to the back plane y = 0 (relief, no undercuts)."""
    V, F = m.vertices, m.faces
    n = m.face_normals
    hulls = [to_mf(m)]
    for f in np.nonzero(n[:, 1] < -1e-4)[0]:
        tri = V[F[f]]
        if m.area_faces[f] * -n[f, 1] < 1e-5:
            continue
        back = tri.copy(); back[:, 1] = 0.0
        hulls.append(mf.Manifold.hull_points(np.vstack([tri, back]).astype(np.float32)))
    return mf.Manifold.batch_boolean(hulls, mf.OpType.Add)


def hook_profile(zt, L=17.0, notch=5.0, lip_h=6.0, rp=3.0, belly=15.0, r=1.2):
    """J-like hook side profile (u forward from the band face, z up the wall).
    Notch bottom at zt, 45 deg ramp up to the lip (the steepest a face-up print allows), convex belly underneath."""
    u1 = rp + notch; u2 = u1 + lip_h
    pts = [(-1.0, zt), (u1, zt), (u2, zt + lip_h), (L, zt + lip_h)]
    for t in np.linspace(0, math.pi / 2, 24)[1:]:
        pts.append((-1.0 + (L + 1.0) * math.cos(t), zt + lip_h - belly * math.sin(t)))
    g = Polygon(pts).buffer(0)
    g = g.buffer(-r, join_style=1).buffer(r, join_style=1)            # round the tip and the top of the ramp
    g = g.buffer(r, join_style=1).buffer(-r, join_style=1)            # fillet in the notch bottom
    return g.union(box(-1.0, zt - belly + lip_h, 0.5, zt))             # keep the root flat on the band face


def build(model_path, width=200.0, y_scale=None, band_h=40.0, band_d=36.0, n_hooks=5, z_stretch=1.0, rail_z=None):
    """returns (stone, metal) meshes in print orientation (stone = rock + facade + base band, metal = rail + rivets + hooks)."""
    m = trimesh.load(model_path, force="mesh")
    m.merge_vertices()
    (x0, y0, z0), (x1, y1, z1) = m.bounds
    s = width / (x1 - x0)
    y_scale = s if y_scale is None else y_scale      # None = same as X: the designer's proportions
    sz = s * z_stretch                           # z_stretch > 1: taller Treasury (closer to the real proportions)
    S = np.diag([s, y_scale, sz, 1.0])
    S[0, 3] = -(x0 + x1) / 2 * s
    S[1, 3] = -Y_CUT_ORIG * y_scale            # back plane at y = 0, front toward -y
    S[2, 3] = -z0 * sz + band_h - 0.3           # model sinks 0.3 into the band
    m.apply_transform(S)
    cutter = mf.Manifold.cube([2 * width, 200.0, 600.0]).translate([-width, -200.0, -50.0])
    cut = to_tm(to_mf(m) ^ cutter)
    body = sweep_back(cut)

    half = width / 2
    yf = -band_d
    # --- base band: flat back, rounded front corners, 45 deg bevel on the top and bottom front edges (stone plinth)
    fp = box(-half, -band_d, half, 0).buffer(-6, join_style=1).buffer(6, join_style=1).union(box(-half, -3, half, 0))
    band = to_mf(trimesh.creation.extrude_polygon(fp, band_h))
    bev = 3.0
    for zc in (band_h, 0.0):
        wedge = to_mf(extrude_yz([(yf - 1, zc + (1 if zc else -1)), (yf + bev, zc), (yf - 1, zc - (bev + 1) * (1 if zc else -1))],
                                 -half - 1, half + 1))
        band = band - wedge
    stone = body + band
    # --- metal: rail (raised bar, chamfered edges), rivets, hooks
    zr = band_h / 2 + 1.0 if rail_z is None else rail_z
    rh, rp = 10.0, 3.0
    rail = extrude_yz([(yf + 1, zr - rh), (yf - rp + 1, zr - rh), (yf - rp, zr - rh + 1), (yf - rp, zr + rh - 1),
                       (yf - rp + 1, zr + rh), (yf + 1, zr + rh)], -half + 12, half - 12)
    metal = [to_mf(rail)]
    for cx in (-half + 19, half - 19):
        d = trimesh.creation.icosphere(subdivisions=3, radius=3.2)
        d.apply_scale([1, 0.55, 1]); d.apply_translation([cx, yf - rp, zr])
        metal.append(to_mf(d))
    prof = hook_profile(zt=zr - 1.5, rp=rp)
    xs = np.linspace(-half + 36, half - 36, n_hooks)
    for cx in xs:
        h = extrude_yz([(yf - u, z) for u, z in prof.exterior.coords[:-1]], cx - 4.0, cx + 4.0)
        metal.append(to_mf(h))
    metal = mf.Manifold.batch_boolean(metal, mf.OpType.Add)
    # --- keyhole slots in the back of the band (screw head up to 9 mm, shank 4 mm): entrance, slot going up
    kz0, kz1 = 11.0, 22.0
    for cx in (-60.0, 60.0):
        head = to_mf(extrude_xz(slot(cx, kz0, kz1, 9.6), -7.5, 0.5))
        lips = to_mf(extrude_xz(box(cx - 9, kz0 - 7, cx + 9, kz1 + 7).difference(slot(cx, kz0, kz0, 9.6)).difference(slot(cx, kz0, kz1, 4.6)), -3.5, 0.0))
        stone = (stone - head) + lips
    stone = stone - metal                       # two colours must not overlap: the metal sits 1 mm into the band
    R = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, 0], [0, 0, 0, 1.0]])   # wall frame -> print frame (back on the bed)
    out = []
    for M in (stone, metal, stone + metal):        # stone, metal, one-colour piece
        out.append(clean(M))
    shift = None
    for t in out:
        t.apply_transform(R)
    lo = np.min([t.bounds[0] for t in out], axis=0)
    for t in out:
        t.apply_translation([0, -lo[1], -lo[2]])
    return out[0], out[1], out[2], dict(scale=round(s, 4), z_scale=round(sz, 4), y_scale=y_scale, hooks_x=[round(float(x), 1) for x in xs])


def clean(solid):
    """fuse edge-only contacts, trim behind the flat back, drop zero-volume slivers -> watertight trimesh."""
    for _ in range(3):
        t = to_tm(solid)
        u, cnt = np.unique(t.edges_sorted, axis=0, return_counts=True)
        bad = u[cnt != 2]
        if not len(bad):
            break
        for e in bad:
            c = t.vertices[e].mean(0)
            solid = solid + mf.Manifold.cube([0.5, 0.5, 0.5], center=True).translate(c.tolist())
    solid = solid.trim_by_plane([0.0, -1.0, 0.0], 0.0)      # keep y <= 0: nothing may stick out of the flat back
    out = to_tm(solid)
    keep = [b for b in out.split(only_watertight=False) if len(b.faces) > 12 and abs(b.volume) > 1.0]
    out = trimesh.util.concatenate(keep)
    out.merge_vertices()
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("model"); ap.add_argument("out")
    ap.add_argument("--width", type=float, default=200.0)
    ap.add_argument("--y-scale", type=float, default=None, help="depth scale; default = same as the width scale (designer's proportions)")
    ap.add_argument("--z-stretch", type=float, default=1.0, help="1.0 = as the designer made it (owner's choice); 1.3 = taller")
    ap.add_argument("--band", type=float, default=40.0, help="base band height (mm)")
    ap.add_argument("--band-depth", type=float, default=36.0, help="base band depth from the wall (mm)")
    ap.add_argument("--rail-z", type=float, default=18.0, help="rail centre height in the band (mm): low = room for keys under the plaza")
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    stone, metal, one, info = build(a.model, a.width, a.y_scale, a.band, a.band_depth, z_stretch=a.z_stretch, rail_z=a.rail_z)
    stone.export(out / "petra_stone.stl"); metal.export(out / "petra_metal.stl")
    one.export(out / "petra_keyholder.stl")
    for n, t in (("stone", stone), ("metal", metal), ("one colour", one)):
        print(n, "size", np.round(t.extents, 1), "watertight", t.is_watertight, "bodies", len(t.split(only_watertight=False)),
              "volume cm3", round(t.volume / 1000, 1))
    print(info)


if __name__ == "__main__":
    main()
