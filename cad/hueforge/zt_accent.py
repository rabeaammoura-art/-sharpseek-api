"""ZT-Forge painting + an ACCENT colour on the H2D's second nozzle, packed as a ready Bambu Studio 3MF.

* The stack (AMS, left nozzle) is cut into one part per filament band (z ranges), so the file needs no manual swaps.
* The accent (e.g. pink blossoms) = 1-3 layers of a 5th filament on top of the painting where the picture has that hue,
  printed by the right nozzle (external spool). Per pixel the best "base level + accent layers" is chosen in Lab.
* --margin adds a plain border (base level only) to hide under a frame lip; --crop cuts a test patch from the final fields
  (same swaps / levels as the full painting, so the patch shows exactly how that region will print).

Usage:
  python cad/hueforge/zt_accent.py IMAGE OUT [--width 200] [--filaments JSON] [--accent JSON] [--margin 4]
                                   [--crop x,y,w,h]   (mm, from the image's top-left corner)
Outputs: OUT.3mf, OUT_preview.png, OUT_stl/*.stl, OUT_info.json
"""
import argparse
import json
import sys
from pathlib import Path

import manifold3d as mf
import numpy as np
import trimesh
from PIL import Image
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
import zt_forge as Z  # noqa: E402
from threemf import build_project_settings, widen_filaments, write_bambu_3mf  # noqa: E402

PROCESS = "0.08mm Extra Fine @BBL H2D"
OVERRIDES = {"layer_height": "0.08", "initial_layer_print_height": "0.16", "sparse_infill_density": "100%",
             "sparse_infill_pattern": "zig-zag"}


def accent_mask(lab, hue_max=58.0, c_min=8.0, l_min=45.0, open_px=2, min_px=12):
    """Pixels whose colour is the accent's (default: pink = Lab hue < 58 deg, chroma > 8, L > 45), cleaned so the
    accent part has no specks thinner than ~2 x 0.3 mm."""
    L, A, B = lab[..., 0], lab[..., 1], lab[..., 2]
    m = (np.degrees(np.arctan2(B, A)) < hue_max) & (np.hypot(A, B) > c_min) & (L > l_min)
    st = nd.generate_binary_structure(2, 1)
    m = nd.binary_closing(nd.binary_opening(m, st, iterations=open_px), st, iterations=open_px)
    lbl, n = nd.label(m)
    if n:
        sz = nd.sum(m, lbl, range(1, n + 1))
        m = np.isin(lbl, np.where(sz >= min_px)[0] + 1)
    return m


def fields(rgb, fil, accent, base, top, first, lh, tmax=3):
    """H0 = painting height per pixel, T = accent thickness (0 outside the accent mask)."""
    tops = Z.layer_tops(first, lh, top)
    levels = tops[tops >= base - 1e-6]
    err, starts, H = Z.color_match(rgb, fil, levels, 0)
    lab = Z.to_lab(rgb)
    m = accent_mask(lab)
    col, td = accent
    base_lin = Z.lin(Z.level_colors(levels, fil, starts))
    cand, hc = [], []
    for k in range(1, tmax + 1):
        a = 1 - 10 ** (-(k * lh) / (td * Z.K_TD))
        cand.append(base_lin * (1 - a) + Z.lin(Z.hexrgb(col)) * a)
        hc.append(np.c_[levels, np.full_like(levels, k * lh)])
    cand, hc = np.concatenate(cand), np.concatenate(hc)
    labC = Z.to_lab(Z.srgb(cand))
    H0, T = H.copy(), np.zeros_like(H)
    if m.any():
        idx = np.linalg.norm(lab[m][:, None] - labC[None], axis=-1).argmin(1)
        H0[m], T[m] = hc[idx, 0], hc[idx, 1]
    return H0, T, m, list(starts), float(err), levels


def preview(H0, T, fil, starts, accent):
    col, td = accent
    p = Z.lin(Z.simulate(H0, fil, starts))
    a = (1 - 10 ** (-T / (td * Z.K_TD)))[..., None]
    return Z.srgb(p * (1 - a) + Z.lin(Z.hexrgb(col)) * a)


def heightfield(Hg, px, z0, tol=0.005):
    """Closed manifold between z = z0 and the surface Hg (rows top->bottom) sampled at pixel centres; flat areas are
    merged (simplify within tol mm, far below a layer) so the 3MF stays small."""
    ny, nx = Hg.shape
    X, Y = np.meshgrid((np.arange(nx) + 0.5) * px, (ny - 0.5 - np.arange(ny)) * px)
    n = nx * ny
    V = np.vstack([np.c_[X.ravel(), Y.ravel(), Hg.ravel()], np.c_[X.ravel(), Y.ravel(), np.full(n, z0)]])
    i = np.arange(n).reshape(ny, nx)
    a, b, c, d = i[:-1, :-1].ravel(), i[:-1, 1:].ravel(), i[1:, :-1].ravel(), i[1:, 1:].ravel()
    F = [np.c_[a, c, b], np.c_[b, c, d], np.c_[a, b, c] + n, np.c_[b, d, c] + n]
    loop = np.r_[i[0, :], i[1:, -1], i[-1, -2::-1], i[-2:0:-1, 0]]          # clockwise seen from +z
    p, q = loop, np.roll(loop, -1)
    F += [np.c_[p, q, p + n], np.c_[q, q + n, p + n]]
    M = mf.Manifold(mf.Mesh(vert_properties=V.astype(np.float32), tri_verts=np.vstack(F).astype(np.uint32)))
    if M.status() != mf.Error.NoError:
        raise RuntimeError(f"height field is not a manifold: {M.status()}")
    return M.simplify(tol) if tol else M


def to_trimesh(M):
    m = M.to_mesh()
    return trimesh.Trimesh(np.asarray(m.vert_properties)[:, :3], np.asarray(m.tri_verts), process=False)


def project_settings(colours, tower, nozzle_map):
    cfg_dir = HERE.parent / "config"
    ps = json.loads(build_project_settings((cfg_dir / "bambu_project_4fil_pla.config").read_bytes(), colours, tower))
    if len(colours) != 4:
        ps = widen_filaments(ps, len(colours), (cfg_dir / "bambu_project_settings.config").read_bytes())
    try:  # the real 0.08 process preset, so the file prints like the estimate (needs Bambu Studio installed)
        from bambu_slice import flatten
        proc = flatten("process", PROCESS)
        for k, v in proc.items():
            if k in ps and k not in ("name", "from", "type", "instantiation", "setting_id", "inherits"):
                ps[k] = v
        ps["print_settings_id"] = PROCESS
    except Exception as e:  # noqa: BLE001
        print("note: process preset not merged:", e)
    ps.update(OVERRIDES)
    ps["filament_map"] = [str(n) for n in nozzle_map]
    return ps


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image"); ap.add_argument("out")
    ap.add_argument("--width", type=float, default=200.0, help="painting width in mm (without margin)")
    ap.add_argument("--px", type=float, default=0.3)
    ap.add_argument("--base", type=float, default=0.64); ap.add_argument("--top", type=float, default=1.6)
    ap.add_argument("--first", type=float, default=0.16); ap.add_argument("--lh", type=float, default=0.08)
    ap.add_argument("--filaments", default='[["#5C4033",1.0],["#6B7B3A",2.0],["#C9A877",2.0],["#F2F2F2",5]]')
    ap.add_argument("--accent", default='["#E8AFCF",5]')
    ap.add_argument("--names", default="walnut,olive,wood,white,pink")
    ap.add_argument("--margin", type=float, default=0.0, help="plain base border (mm) around the picture")
    ap.add_argument("--crop", help="x,y,w,h in mm from the picture's top-left: a test patch")
    ap.add_argument("--center", default="150,160"); ap.add_argument("--tower-w", type=float, default=40.0)
    a = ap.parse_args()
    fil, acc = json.loads(a.filaments), json.loads(a.accent)
    names = a.names.split(",")
    out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)

    im = Image.open(a.image).convert("RGB")
    s = a.width / im.width
    nx, ny = int(round(im.width * s / a.px)), int(round(im.height * s / a.px))
    rgb = np.asarray(im.resize((nx, ny), Image.LANCZOS)) / 255.0
    H0, T, m, starts, err, levels = fields(rgb, fil, acc, a.base, a.top, a.first, a.lh)
    prev = preview(H0, T, fil, starts, acc)
    dE = np.linalg.norm(Z.to_lab(prev) - Z.to_lab(rgb), axis=-1)
    dE_mean, dE_acc = float(dE.mean()), (float(dE[m].mean()) if m.any() else None)
    if a.crop:
        x, y, w, h = (int(round(float(v) / a.px)) for v in a.crop.split(","))
        H0, T, m, prev = H0[y:y + h, x:x + w], T[y:y + h, x:x + w], m[y:y + h, x:x + w], prev[y:y + h, x:x + w]
    Image.fromarray((np.clip(prev, 0, 1) * 255).astype(np.uint8)).save(f"{out}_preview.png")
    if a.margin > 0:
        k = int(round(a.margin / a.px))
        H0 = np.pad(H0, k, constant_values=levels[0]); T = np.pad(T, k); m = np.pad(m, k)

    # solids: painting B, cut into filament bands; accent = (raised surface over the mask) - B
    B = heightfield(H0, a.px, 0.0)
    W, Hh = H0.shape[1] * a.px, H0.shape[0] * a.px
    cuts = [-1.0] + [z + 0.02 for z in starts] + [a.top + 1.0]   # between layer mid-planes: each layer in one band
    parts = []
    for k in range(len(fil)):
        band = B ^ mf.Manifold.cube([W + 2, Hh + 2, cuts[k + 1] - cuts[k]]).translate([-1, -1, cuts[k]])
        if band.volume() > 1e-3:
            parts.append((names[k], to_trimesh(band), k + 1))
    acc_vol = 0.0
    if m.any():
        r, c = np.where(m)
        r0, r1, c0, c1 = max(r.min() - 2, 0), min(r.max() + 3, m.shape[0]), max(c.min() - 2, 0), min(c.max() + 3, m.shape[1])
        top = np.where(m, H0 + T, H0 - 0.2)[r0:r1, c0:c1]
        A = heightfield(top, a.px, 0.3).translate([c0 * a.px, (m.shape[0] - r1) * a.px, 0])
        Acc = A - B
        acc_vol = Acc.volume()
        parts.append((names[len(fil)], to_trimesh(Acc), len(fil) + 1))

    stl_dir = Path(f"{out}_stl"); stl_dir.mkdir(exist_ok=True)
    for n_, t, _ in parts:
        t.export(stl_dir / f"{n_}.stl")
    allb = trimesh.util.concatenate([t for _, t, _ in parts]).bounds
    mid = (allb[0] + allb[1]) / 2
    for _, t, _ in parts:
        t.apply_translation([-mid[0], -mid[1], 0])
    cx, cy = map(float, a.center.split(","))
    tower = (round(min(cx + W / 2 + 15, 285.0), 1), 140.0, a.tower_w)
    colours = [f[0] for f in fil] + [acc[0]]
    nozzle_map = [1] * len(fil) + [2]
    write_bambu_3mf(f"{out}.3mf", parts, (cx, cy), out.name, json.dumps(project_settings(colours, tower, nozzle_map), indent=4),
                    nozzle_map=nozzle_map)
    zs = H0[m] if m.any() else np.array([0.0])
    info = dict(size_mm=[round(W, 1), round(Hh, 1)], swaps=[
        dict(filament=names[k + 1], colour=fil[k + 1][0], from_z=round(z, 2), layer=int(round((z - a.first) / a.lh)) + 2)
        for k, z in enumerate(starts)],
        accent=dict(colour=acc[0], nozzle=2, area_pct=round(100 * float(m.mean()), 2), volume_mm3=round(acc_vol, 1),
                    z=[round(float(zs.min()), 2), round(float((H0 + T)[m].max() if m.any() else 0), 2)]),
        dE_mean_full=round(dE_mean, 2), dE_accent_full=None if dE_acc is None else round(dE_acc, 2),
        parts={n_: dict(slot=sl, nozzle=nozzle_map[sl - 1], volume_mm3=round(float(t.volume), 1),
                        watertight=bool(t.is_watertight)) for n_, t, sl in parts},
        tower_xyw=list(tower), process=PROCESS, overrides=OVERRIDES)
    json.dump(info, open(f"{out}_info.json", "w"), indent=1)
    print(json.dumps(info, indent=1))


if __name__ == "__main__":
    main()
