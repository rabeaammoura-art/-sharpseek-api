#!/usr/bin/env python3
"""Where does the print time go? Breaks a sliced Bambu Studio file down by feature, object, height band and layer.

Usage: python cad/gcode_time.py out.3mf [--plate N] [--bands 0.2,1.32,3.28] [--json out.json]
       (out.3mf = a sliced project from cad/bambu_slice.py, e.g. cad/out/bambu/<name>/out.3mf; a plain .gcode works too)

Model: the slicer's own kind of estimate (trapezoid moves, classic jerk at the corners, M204 accelerations, machine limits)
plus nozzle switch / filament load times and dwells. Our total is compared with the slicer's and every share is scaled
by that factor, so the parts add up to the slicer's time. Good for "which part costs the time", not for the exact minute.
"""
import argparse
import json
import math
import re
import sys
import zipfile
from collections import defaultdict
from pathlib import Path

import numpy as np

try:
    import numba as nb
    _jit = nb.njit(cache=True)
except ImportError:                     # works without numba, only slower
    def _jit(f):
        return f


def hms(s):
    s = int(round(s)); return f"{s // 3600}h{(s % 3600) // 60:02d}m" if s >= 3600 else f"{s // 60}m{s % 60:02d}s"


def cfg_values(text):
    out = {}
    for m in re.finditer(r"^; ([a-z_0-9]+) = (.*)$", text, re.M):
        out.setdefault(m.group(1), m.group(2))
    return out


def first_num(cfg, key, default):
    try:
        return float(str(cfg.get(key, default)).split(",")[0])
    except ValueError:
        return default


def parse(text):
    """-> moves (arrays), extras [(seconds, category, object, z)], config, slicer total seconds."""
    cfg = cfg_values(text)
    m = re.search(r"model printing time: ([^;\n]+)", text)
    slicer_s = None
    if m:
        t = m.group(1); slicer_s = sum(float(v) * {"d": 86400, "h": 3600, "m": 60, "s": 1}[u] for v, u in re.findall(r"([\d.]+)([dhms])", t))
    fmap = [int(v) for v in str(cfg.get("filament_map", "1")).split(",")] or [1]
    t_switch = first_num(cfg, "machine_switch_extruder_time", 0.0)
    t_load = first_num(cfg, "machine_load_filament_time", 0.0)
    t_unload = first_num(cfg, "machine_unload_filament_time", 0.0)
    acc_travel_max = first_num(cfg, "machine_max_acceleration_travel", 1e9)
    acc_extr_max = first_num(cfg, "machine_max_acceleration_extruding", 1e9)
    acc_retr_max = first_num(cfg, "machine_max_acceleration_retracting", 1e9)

    x = y = z = 0.0; F = 3000.0; acc = 10000.0; feat = "Start/end"; obj = -1; zh = 0.0; started = False
    abs_xyz, abs_e = True, False; e_pos = 0.0
    in_tc = False; cur_fil = -1; loaded = {}
    rows = []          # dx, dy, dz, de, v, acc, cat, obj, z
    extras = []        # seconds, cat, obj, z
    cats = {}

    def cat_id(name):
        return cats.setdefault(name, len(cats))
    for raw in text.splitlines():
        if not raw:
            continue
        if raw[0] == ";":
            if raw.startswith("; FEATURE: "):
                feat = raw[11:].strip()
            elif raw.startswith("; Z_HEIGHT: "):
                zh = float(raw[12:]); started = True
            elif raw.startswith("; start printing object, unique label id: "):
                obj = int(raw.rsplit(":", 1)[1])
            elif raw.startswith("; stop printing object"):
                obj = -1
            elif raw.startswith("; MACHINE_END_GCODE_START") or raw.startswith("; filament end gcode"):
                feat = "Start/end"
            continue
        line = raw.split(";", 1)[0].strip()
        if not line:
            continue
        p = line.split()
        c = p[0]
        if c in ("G1", "G0", "G2", "G3"):
            q = {}
            for tok in p[1:]:
                if len(tok) > 1 and tok[0] in "XYZEFIJP":
                    try:
                        q[tok[0]] = float(tok[1:])
                    except ValueError:
                        pass
            if "F" in q:
                F = q["F"]
            nx = q.get("X", x if abs_xyz else 0.0); ny = q.get("Y", y if abs_xyz else 0.0); nz = q.get("Z", z if abs_xyz else 0.0)
            if not abs_xyz:
                nx, ny, nz = x + nx, y + ny, z + nz
            de = q.get("E", 0.0) if not abs_e else q.get("E", e_pos) - e_pos
            if abs_e and "E" in q:
                e_pos = q["E"]
            dx, dy, dz = nx - x, ny - y, nz - z
            if c in ("G2", "G3") and ("I" in q or "J" in q):          # arc: use the arc length along the chord direction
                cx, cy = x + q.get("I", 0.0), y + q.get("J", 0.0)
                r = math.hypot(x - cx, y - cy)
                a0, a1 = math.atan2(y - cy, x - cx), math.atan2(ny - cy, nx - cx)
                sweep = (a1 - a0) if c == "G3" else (a0 - a1)
                sweep %= 2 * math.pi
                if sweep < 1e-9:
                    sweep = 2 * math.pi * max(1.0, q.get("P", 1.0))
                lxy = r * sweep
                ch = math.hypot(dx, dy)
                if ch > 1e-9:
                    dx, dy = dx / ch * lxy, dy / ch * lxy
                else:
                    dx, dy = lxy, 0.0
            if dx == 0.0 and dy == 0.0 and dz == 0.0 and de == 0.0:
                continue
            moving = abs(dx) + abs(dy) > 1e-9
            if in_tc:
                cat = "Colour change"
            elif not started:
                cat = "Start/end"
            elif not moving and dz == 0.0:
                cat = "Retract/unretract"
            elif de <= 1e-9:
                cat = "Travel"
            else:
                cat = feat
            if de > 1e-9 and moving:
                a = min(acc, acc_extr_max)
            elif moving or dz:
                a = min(acc, acc_travel_max)
            else:
                a = min(acc, acc_retr_max)
            rows.append((dx, dy, dz, de, F / 60.0, a, cat_id(cat), obj, zh))
            x, y, z = nx, ny, nz
        elif c == "M204":
            for tok in p[1:]:
                if tok[0] == "S":
                    acc = float(tok[1:])
        elif c == "G4":
            for tok in p[1:]:
                if tok[0] == "P":
                    extras.append((float(tok[1:]) / 1000.0, "Colour change" if in_tc else ("Start/end" if not started else "Dwell"), obj, zh))
                elif tok[0] == "S":
                    extras.append((float(tok[1:]), "Colour change" if in_tc else ("Start/end" if not started else "Dwell"), obj, zh))
        elif c.startswith("M620"):
            in_tc = len(p) > 1 and not p[1].startswith("S255")
        elif c.startswith("M621"):
            in_tc = False
        elif c[0] == "T" and c[1:].isdigit():
            t = int(c[1:])
            if t >= len(fmap) or t > 64:
                continue
            nz_new = fmap[t]
            tc = 0.0
            if cur_fil >= 0 and fmap[cur_fil] != nz_new:
                tc += t_switch
            if loaded.get(nz_new) != t:
                tc += t_load + (t_unload if nz_new in loaded else 0.0)
                loaded[nz_new] = t
            if tc:
                extras.append((tc, "Colour change" if started else "Start/end", obj, zh))
            cur_fil = t
        elif c == "G90":
            abs_xyz = True
        elif c == "G91":
            abs_xyz = False
        elif c == "M82":
            abs_e = True
        elif c == "M83":
            abs_e = False
        elif c == "G92":
            for tok in p[1:]:
                if tok[0] == "E":
                    e_pos = float(tok[1:])
                elif tok[0] == "X":
                    x = float(tok[1:])
                elif tok[0] == "Y":
                    y = float(tok[1:])
                elif tok[0] == "Z":
                    z = float(tok[1:])
    arr = np.array(rows, dtype=np.float64) if rows else np.zeros((0, 9))
    lim = dict(vmax=np.array([first_num(cfg, f"machine_max_speed_{a}", 1e9) for a in "xyze"]),
               jerk=np.array([first_num(cfg, f"machine_max_jerk_{a}", 1e9) for a in "xyze"]))
    names = {v: k for k, v in cats.items()}
    return arr, extras, names, cfg, slicer_s, lim


@_jit
def _plan(d, v_nom_in, acc, vmax, jerk):
    """Trapezoid times with classic-jerk junctions and forward/backward passes (like the slicer's estimator)."""
    n = d.shape[0]
    L = np.zeros(n); cruise = np.zeros(n); safe = np.zeros(n); vmj = np.zeros(n); entry = np.zeros(n)
    ax = np.zeros((n, 4))
    for i in range(n):
        lxyz = math.sqrt(d[i, 0] ** 2 + d[i, 1] ** 2 + d[i, 2] ** 2)
        L[i] = lxyz if lxyz > 1e-9 else abs(d[i, 3])
        v = v_nom_in[i]
        for k in range(4):
            u = abs(d[i, k]) / L[i]
            if u * v > vmax[k]:
                v = vmax[k] / u
        cruise[i] = v
        s = v
        for k in range(4):
            ax[i, k] = d[i, k] / L[i] * v
            if abs(ax[i, k]) > jerk[k]:
                s = min(s, jerk[k])
        safe[i] = s
    for i in range(n):
        vj = safe[i]
        if i > 0:
            prev_larger = cruise[i - 1] > cruise[i]
            f = cruise[i] / cruise[i - 1] if prev_larger else cruise[i - 1] / cruise[i]
            vj = cruise[i] if prev_larger else cruise[i - 1]
            vf = 1.0
            lim = False
            for k in range(4):
                vx = ax[i - 1, k]; ve = ax[i, k]
                if prev_larger:
                    vx *= f
                if lim:
                    vx *= vf; ve *= vf
                if vx > ve:
                    j = (vx - ve) if (ve > 0.0 or vx < 0.0) else max(vx, -ve)
                else:
                    j = (ve - vx) if (ve < 0.0 or vx > 0.0) else max(-vx, ve)
                if j > jerk[k]:
                    vf *= jerk[k] / j
                    lim = True
            if lim:
                vj *= vf
            if safe[i - 1] > vj * 0.99 and safe[i] > vj * 0.99:
                vj = safe[i]
        vmj[i] = vj
        entry[i] = min(vj, math.sqrt(safe[i] ** 2 + 2.0 * acc[i] * L[i]))
    # backward pass
    nxt = safe[n - 1] if n else 0.0
    for i in range(n - 1, -1, -1):
        entry[i] = min(vmj[i], math.sqrt(nxt * nxt + 2.0 * acc[i] * L[i]), cruise[i])
        nxt = entry[i]
    # forward pass
    for i in range(n - 1):
        entry[i + 1] = min(entry[i + 1], math.sqrt(entry[i] ** 2 + 2.0 * acc[i] * L[i]))
    t = np.zeros(n)
    for i in range(n):
        v0 = entry[i]; v1 = entry[i + 1] if i + 1 < n else safe[i]; a = acc[i]; vc = cruise[i]
        da = (vc * vc - v0 * v0) / (2 * a); dd = (vc * vc - v1 * v1) / (2 * a)
        if da + dd > L[i]:
            vc = math.sqrt(max((2 * a * L[i] + v0 * v0 + v1 * v1) / 2.0, max(v0, v1) ** 2))
            da = max((vc * vc - v0 * v0) / (2 * a), 0.0); dd = max((vc * vc - v1 * v1) / (2 * a), 0.0)
        cr = max(L[i] - da - dd, 0.0)
        t[i] = max(vc - v0, 0.0) / a + max(vc - v1, 0.0) / a + (cr / vc if vc > 0 else 0.0)
    return t


def analyse(text, bands=None):
    arr, extras, names, cfg, slicer_s, lim = parse(text)
    t = _plan(arr[:, :4].copy(), arr[:, 4].copy(), np.maximum(arr[:, 5], 1.0).copy(), lim["vmax"], lim["jerk"]) if len(arr) else np.zeros(0)
    ours = float(t.sum() + sum(e[0] for e in extras))
    k = (slicer_s / ours) if (slicer_s and ours) else 1.0
    by_cat, by_obj, by_z = defaultdict(float), defaultdict(float), defaultdict(float)
    for ci in np.unique(arr[:, 6]).astype(int) if len(arr) else []:
        by_cat[names[int(ci)]] += float(t[arr[:, 6] == ci].sum())
    for oi in np.unique(arr[:, 7]).astype(int) if len(arr) else []:
        by_obj[int(oi)] += float(t[arr[:, 7] == oi].sum())
    for zv in np.unique(arr[:, 8]) if len(arr) else []:
        by_z[round(float(zv), 3)] += float(t[arr[:, 8] == zv].sum())
    for s, cat, obj, zh in extras:
        by_cat[cat] += s; by_obj[obj] += s; by_z[round(zh, 3)] += s
    sc = lambda d: {key: v * k for key, v in d.items()}
    return dict(slicer_s=slicer_s, ours_s=ours, factor=k, by_cat=sc(by_cat), by_obj=sc(by_obj), by_z=sc(by_z), cfg=cfg)


def object_names(z, plate):
    try:
        xml = z.read("Metadata/slice_info.config").decode("utf-8")
    except KeyError:
        return {}
    blocks = xml.split("<plate>")[1:]
    if plate - 1 >= len(blocks):
        return {}
    return {int(i): n for i, n in re.findall(r'<object identify_id="(\d+)" name="([^"]*)"', blocks[plate - 1])}


def report(res, names, bands):
    tot = sum(res["by_cat"].values())
    print(f"  slicer {hms(res['slicer_s'] or 0)}, own model {hms(res['ours_s'])} (shares scaled x{res['factor']:.2f})")
    print("  by feature:")
    for kname, v in sorted(res["by_cat"].items(), key=lambda kv: -kv[1]):
        if v >= 30:
            print(f"    {kname:<26} {hms(v):>7}  {100 * v / tot:4.1f} %")
    groups = defaultdict(float)
    for oi, v in res["by_obj"].items():
        nm = names.get(oi, "travel / changes / start" if oi < 0 else f"object {oi}")
        nm = re.sub(r"\s+\d+$", "", nm)           # door_R 3 -> door_R
        groups[nm] += v
    if len(groups) > 1:
        print("  by object:")
        for nm, v in sorted(groups.items(), key=lambda kv: -kv[1]):
            print(f"    {nm:<26} {hms(v):>7}  {100 * v / tot:4.1f} %")
    zs = sorted(res["by_z"])
    if zs:
        edges = sorted(set([zs[0]] + [b for b in bands if zs[0] < b < zs[-1]] + [zs[-1]]))
        print("  by height (layer top z, mm):")
        lo = -1.0
        for e in edges:
            v = sum(val for zz, val in res["by_z"].items() if lo < zz <= e + 1e-6)
            n = sum(1 for zz in zs if lo < zz <= e + 1e-6)
            if v and e <= 0.0:
                print(f"    before layer 1              {hms(v):>7}  {100 * v / tot:4.1f} %")
            elif v:
                print(f"    z {max(lo, 0):5.2f} - {e:5.2f}  ({n:3d} layers)  {hms(v):>7}  {100 * v / tot:4.1f} %")
            lo = e


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--plate", type=int, default=0, help="plate number in a multi-plate 3MF (default: all)")
    ap.add_argument("--bands", default="", help="height band edges in mm, e.g. 0.2,1.32,3.28")
    ap.add_argument("--json", help="also write the numbers to this JSON file")
    a = ap.parse_args()
    bands = [float(v) for v in a.bands.split(",") if v.strip()] or [0.2]
    out = {}
    path = Path(a.file)
    if path.suffix.lower() == ".3mf":
        z = zipfile.ZipFile(path)
        gnames = sorted((n for n in z.namelist() if re.match(r"Metadata/plate_\d+\.gcode$", n)), key=lambda n: int(re.findall(r"\d+", n)[0]))
        for gname in gnames:
            pn = int(re.findall(r"\d+", gname)[0])
            if a.plate and pn != a.plate:
                continue
            res = analyse(z.read(gname).decode("utf-8", "ignore"), bands)
            print(f"== plate {pn}")
            report(res, object_names(z, pn), bands)
            out[pn] = {k: v for k, v in res.items() if k != "cfg"}
    else:
        res = analyse(path.read_text(encoding="utf-8", errors="ignore"), bands)
        print(f"== {path.name}")
        report(res, {}, bands)
        out[1] = {k: v for k, v in res.items() if k != "cfg"}
    if a.json:
        Path(a.json).write_text(json.dumps(out, indent=1, default=str), encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main())
