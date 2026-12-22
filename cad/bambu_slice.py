"""Slice STLs with Bambu Studio using the official Bambu Lab system profiles.

Usage: python bambu_slice.py [--support] [--printer NAME] [--process NAME]
                             [--filament NAME] [--plate TYPE] [--price-kg N] [--kwh-price N]
                             [--watts N] part.stl ...

Defaults: Bambu Lab H2D 0.4 nozzle, 0.20mm Standard, Bambu ASA, Textured PEI Plate.
Each part is sliced on its own plate; prints time, filament weight and cost per part and in total.
"""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT))
from prices import DEFAULT_FILE, load_prices, price_for  # noqa: E402
OUT = ROOT / "out" / "bambu"
WINDOWS = os.name == "nt"


def windows_install() -> Path:
    """Folder of the installed Bambu Studio on Windows: $BAMBU_STUDIO_DIR, PATH, common folders, registry."""
    import shutil
    cands = []
    if os.environ.get("BAMBU_STUDIO_DIR"):
        cands.append(Path(os.environ["BAMBU_STUDIO_DIR"]))
    on_path = shutil.which("bambu-studio.exe")
    if on_path:
        cands.append(Path(on_path).parent)
    for var in ("ProgramFiles", "ProgramFiles(x86)", "LOCALAPPDATA"):
        if os.environ.get(var):
            cands.append(Path(os.environ[var]) / "Bambu Studio")
    try:
        import winreg
        uninstall = r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall"
        for hive in (winreg.HKEY_LOCAL_MACHINE, winreg.HKEY_CURRENT_USER):
            for sub in (uninstall, uninstall.replace("SOFTWARE\\", "SOFTWARE\\WOW6432Node\\")):
                try:
                    with winreg.OpenKey(hive, sub) as k:
                        for i in range(winreg.QueryInfoKey(k)[0]):
                            with winreg.OpenKey(k, winreg.EnumKey(k, i)) as app:
                                try:
                                    if "bambu studio" in winreg.QueryValueEx(app, "DisplayName")[0].lower():
                                        cands.append(Path(winreg.QueryValueEx(app, "InstallLocation")[0]))
                                except OSError:
                                    pass
                except OSError:
                    pass
    except ImportError:
        pass
    for c in cands:
        if (c / "bambu-studio.exe").exists():
            return c
    raise SystemExit("bambu-studio.exe not found; install Bambu Studio or set BAMBU_STUDIO_DIR")


INSTALL = windows_install() if WINDOWS else None
CLI = str(INSTALL / "bambu-studio.exe") if WINDOWS else str(ROOT / "bambu-studio")


def profiles_dir() -> Path:
    if WINDOWS:
        return INSTALL / "resources" / "profiles" / "BBL"
    loc = subprocess.check_output(
        ["flatpak", "info", "--user", "--show-location", "com.bambulab.BambuStudio"], text=True).strip()
    return Path(loc) / "files/share/BambuStudio/profiles/BBL"

def flatten(kind: str, name: str) -> dict:
    """Resolve the `inherits` chain; the CLI does not do it for loaded files."""
    index = {}
    for f in (profiles_dir() / kind).rglob("*.json"):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except ValueError:
            continue
        if "name" in d:
            index[d["name"]] = d

    def resolve(n):
        d = index[n]
        merged = dict(resolve(d["inherits"])) if d.get("inherits") else {}
        merged.update(d)
        return merged

    d = resolve(name)
    d.pop("inherits", None)
    d["from"] = "system"
    return d


def plate_center(machine: dict) -> tuple:
    """Centre of the first extruder's area (an object must fit one nozzle's area on H2D)."""
    area = machine.get("extruder_printable_area", [",".join(machine["printable_area"])])[0]
    pts = [tuple(map(float, p.split("x"))) for p in area.split(",")]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2


PER_FILAMENT_SINGLES = ("filament_colour", "filament_map", "filament_map_2", "filament_is_mixed", "filament_nozzle_map",
                        "filament_volume_map", "filament_change_length_nc", "default_filament_colour",
                        "default_filament_profile")


def prepare_3mf(src: Path, filament_files: list, part_dir: Path, base_cmd: list, tower=None, nozzle=1) -> Path:
    """Give a multi-colour 3MF a project_settings.config that matches the loaded filaments.

    The CLI expands most per-filament arrays when --load-filaments is used, but leaves a few
    (colour, map, ...) at length 1, which makes it crash with more than two filaments. We let the
    CLI write a project from a tiny cube, fix those arrays, and swap it into a copy of the 3MF."""
    import zipfile
    import trimesh
    n = len(filament_files)
    cube = part_dir / "cube.stl"
    trimesh.creation.box((10, 10, 10)).export(cube)
    with open(part_dir / "prep.log", "w", encoding="utf-8") as log:
        subprocess.run(base_cmd + ["--arrange", "1", "--orient", "0", "--slice", "0", "--outputdir", str(part_dir),
                                   "--export-3mf", "prep.3mf", str(cube)], stdout=log, stderr=log)
    cfg = json.loads(zipfile.ZipFile(part_dir / "prep.3mf").read("Metadata/project_settings.config").decode("utf-8"))
    for k in PER_FILAMENT_SINGLES:
        if isinstance(cfg.get(k), list) and len(cfg[k]) == 1:
            cfg[k] = cfg[k] * n
    # more filaments than the CLI default (4): rebuild the flush matrix n x n per nozzle (else "Flush volumes matrix do not match")
    fm = cfg.get("flush_volumes_matrix") or []
    if len(fm) not in (n * n, 2 * n * n):
        off = next((x for x in fm if str(x) != "0"), "280")
        cfg["flush_volumes_matrix"] = [("0" if i == j else str(off)) for i in range(n) for j in range(n)]
        fv = cfg.get("flush_volumes_vector") or ["1", "1"]
        cfg["flush_volumes_vector"] = [fv[0], fv[1]] * n
    # nozzle: one number = every colour on that nozzle (1 left, 2 right); a list = one nozzle per filament slot, e.g. [1, 1, 2, 2]
    nz = [str(v) for v in nozzle] if isinstance(nozzle, (list, tuple)) else [str(nozzle)] * n
    cfg["filament_map_mode"], cfg["filament_map"] = "Manual", nz
    cfg["skirt_loops"], cfg["brim_type"] = "0", "no_brim"                 # skirt/brim would leave the printable area beside a 300 mm plate
    # prime tower: explicit either way (the Bambu default adds one for multi-colour prints)
    cfg["enable_prime_tower"] = "1" if tower else "0"
    if tower:
        cfg["wipe_tower_x"], cfg["wipe_tower_y"], cfg["prime_tower_width"] = [str(tower[0])], [str(tower[1])], str(tower[2])
        cfg["prime_tower_brim_width"] = "0"   # the tower brim would not fit in the strip beside a 300 mm plate
    out = part_dir / "input.3mf"
    with zipfile.ZipFile(src) as zin, zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "Metadata/project_settings.config":
                data = json.dumps(cfg, indent=4, ensure_ascii=False).encode("utf-8")
            zout.writestr(item, data)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("stl", nargs="+")
    ap.add_argument("--printer", default="Bambu Lab H2D 0.4 nozzle")
    ap.add_argument("--process", default="0.20mm Standard @BBL H2D")
    ap.add_argument("--set", action="append", default=[], metavar="KEY=VALUE", help="override a process setting, e.g. --set layer_height=0.28 --set sparse_infill_density=8%% (repeatable)")
    ap.add_argument("--filament", action="append",
                    help="filament profile name; repeat once per filament slot of a multi-colour 3MF "
                         "(default: Bambu ASA @BBL H2D 0.4 nozzle)")
    ap.add_argument("--plate", default="Textured PEI Plate")
    ap.add_argument("--tower-x", type=float, help="enable the prime tower at this x (mm) for multi-colour 3MF files; "
                    "without it NO tower is used, which under-estimates time and filament")
    ap.add_argument("--tower-y", type=float, default=140.0)
    ap.add_argument("--nozzle-map", help="one nozzle per filament slot for a multi-colour 3MF, e.g. 1,1,2,2 (overrides --nozzle; both nozzles then need the plate inside x 25-325)")
    ap.add_argument("--nozzle", type=int, default=1, choices=(1, 2), help="H2D nozzle for every colour: 1 = left (x 0-325), 2 = right (x 25-350)")
    ap.add_argument("--tower-width", type=float, default=40.0)
    ap.add_argument("--support", action="store_true", help="enable tree(auto) supports")
    ap.add_argument("--price-kg", type=float, default=None,
                    help="override: one filament price per kg (JOD) for every slot; "
                         "default: landed prices from config/filament_prices.xlsx")
    ap.add_argument("--prices-file", default=str(DEFAULT_FILE))
    ap.add_argument("--kwh-price", type=float, default=0.10, help="electricity price per kWh (JOD)")
    ap.add_argument("--watts", type=float, default=350.0, help="average printer power draw")
    a = ap.parse_args()

    OUT.mkdir(parents=True, exist_ok=True)
    machine = flatten("machine", a.printer)
    process = flatten("process", a.process)
    process["curr_bed_type"] = a.plate
    for kv in a.set:
        k, _, v = kv.partition("="); v = v.strip()
        process[k.strip()] = json.loads(v) if v.startswith("[") else v   # lists, e.g. filament_map=["2"]
    if a.support:
        process.update(enable_support="1", support_type="tree(auto)")
    # "profile name=Sheet type" prices a slot with another stock-sheet type, e.g.
    # "Bambu PLA Basic @BBL H2D=Walnut PLA" (printed with the PLA profile, priced as Walnut PLA)
    parsed = [(f.partition("=")[0].strip(), f.partition("=")[2].strip() or None)
              for f in (a.filament or ["Bambu ASA @BBL H2D 0.4 nozzle"])]
    filaments = [p for p, _ in parsed]
    overrides = [t for _, t in parsed]
    if a.price_kg is not None:
        slot_prices = [a.price_kg] * len(filaments)
        print(f"prices: {a.price_kg:.3f} JOD/kg (--price-kg)")
    else:
        sheet = load_prices(a.prices_file)
        resolved = []
        for fname, override in zip(filaments, overrides):
            if override is None:
                resolved.append(price_for(fname, sheet))
            elif override in sheet:
                resolved.append((override, sheet[override]))
            else:
                raise SystemExit(f"'{override}' is not in the price sheet (have: {', '.join(sheet)})")
        slot_prices = [p for _, p in resolved]
        print("prices (landed, from stock sheet): " + ", ".join(sorted({f"{t} {p:.3f} JOD/kg" for t, p in resolved})))
    for name, d in (("machine", machine), ("process", process)):
        (OUT / f"{name}.json").write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")
    filament_files = []
    for i, fname in enumerate(filaments):
        f = OUT / f"filament{i}.json"
        d = flatten("filament", fname)
        if fname in filaments[:i]:
            # The CLI (02.09) merges slots that load the same preset ("map all the filaments to the same one") and then
            # silently drops the prime tower of a multi-colour plate. A unique name per repeated slot keeps them apart.
            d["name"] = f"{fname} slot{i + 1}"
            if isinstance(d.get("filament_settings_id"), list):
                d["filament_settings_id"] = [d["name"]]
        if len(filaments) > 1:
            # One distinct colour per slot, so previews of out.3mf show the slots apart.
            d["filament_colour"] = [("#F6F1E4", "#B8892A", "#8FBCE3", "#0B4A2B", "#C12E1F", "#808080")[i % 6]]
        f.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")
        filament_files.append(str(f))
    cx, cy = plate_center(machine)
    total_s = total_g = total_fil = 0.0

    for stl in map(Path, a.stl):
        part_dir = OUT / stl.stem
        part_dir.mkdir(exist_ok=True)
        base_cmd = [CLI, "--load-settings", f"{OUT / 'machine.json'};{OUT / 'process.json'}",
                    "--load-filaments", ";".join(filament_files)]
        if stl.suffix.lower() == ".3mf":
            # already positioned, parts carry their filament slots
            tower = (a.tower_x, a.tower_y, a.tower_width) if a.tower_x is not None else None
            centred = prepare_3mf(stl.resolve(), filament_files, part_dir, base_cmd, tower, [int(v) for v in a.nozzle_map.split(",")] if a.nozzle_map else a.nozzle) if len(filament_files) > 2 \
                else stl.resolve()
            print("prime tower: " + (f"ON at x={tower[0]:.0f} y={tower[1]:.0f} width={tower[2]:.0f}" if tower else "OFF (estimate excludes purge)"))
        else:
            centred = part_dir / "centred.stl"
            # The CLI does not move objects onto the plate; put the model at the nozzle-area centre.
            import trimesh
            mesh = trimesh.load(stl.resolve(), force="mesh")
            lo, hi = mesh.bounds
            mesh.apply_translation([cx - (lo[0] + hi[0]) / 2, cy - (lo[1] + hi[1]) / 2, -lo[2]])
            mesh.export(centred)
        with open(part_dir / "log.txt", "w", encoding="utf-8") as log:
            subprocess.run([CLI, "--load-settings", f"{OUT / 'machine.json'};{OUT / 'process.json'}",
                            "--load-filaments", ";".join(filament_files), "--arrange", "0", "--orient", "0",
                            "--slice", "0", "--outputdir", str(part_dir), "--export-3mf", "out.3mf",
                            str(centred)], stdout=log, stderr=log)
        res = json.loads((part_dir / "result.json").read_text(encoding="utf-8"))
        if res["return_code"] != 0:
            print(f"{stl.stem}: FAILED - {res['error_string']} (see {part_dir / 'log.txt'})")
            continue
        bad = lost_colours(part_dir / "out.3mf") if len(filament_files) > 1 else []
        if bad:
            print(f"WARNING {stl.stem}: layer(s) {', '.join(bad)} are printed in one slot only (slicer glitch?) - slice again and check the preview")
        changed = [kv.partition("=")[0].strip() for kv in a.set] + (["enable_support", "support_type"] if a.support else [])
        if changed:
            keep_process_keys(part_dir / "out.3mf", changed)
        plate = res["sliced_plates"][0]
        s = int(plate["total_predication"])
        grams = sum(f["total_used_g"] for f in plate["filaments"])
        fil_cost = sum(f["total_used_g"] / 1000 * slot_prices[min(int(f.get("id", i + 1)) - 1, len(slot_prices) - 1)]
                       for i, f in enumerate(plate["filaments"]))
        total_s += s
        total_g += grams
        total_fil += fil_cost
        print(f"{stl.stem}: {hm(s)}  {grams:.1f} g  {fil_cost + s / 3600 * a.watts / 1000 * a.kwh_price:.2f}"
              f"  -> {part_dir / 'out.3mf'}")
        if len(plate["filaments"]) > 1:
            print("  per filament: " + ", ".join(f"#{f.get('filament_id', i)} {f['total_used_g']:.1f} g"
                                                 for i, f in enumerate(plate["filaments"])))
        if plate["warning_message"]:
            print(f"  warning: {plate['warning_message']}")
        if stl.suffix.lower() == ".3mf" and a.tower_x is not None:     # report what the slicer really did with the tower
            import zipfile
            with zipfile.ZipFile(part_dir / "out.3mf") as z:
                gname = next((n for n in z.namelist() if n.endswith(".gcode")), None)
                gc = z.read(gname).decode("utf-8", "ignore") if gname else ""
            if "; FEATURE: Prime tower" not in gc:
                print("  warning: the slicer left the prime tower out (estimate excludes purge)")
    filament = total_fil
    power = total_s / 3600 * a.watts / 1000 * a.kwh_price
    print(f"TOTAL: {hm(total_s)}  {total_g:.1f} g  filament {filament:.2f} + electricity {power:.2f}"
          f" = {filament + power:.2f}")


def keep_process_keys(path: Path, keys: list):
    """Bambu Studio GUI rebuilds the process from the system preset and keeps only the keys listed in
    different_settings_to_system[0]: without this a CLI 3MF sliced at 0.28 opens at 0.20 (seen 2026-12-19)."""
    import zipfile
    from threemf import mark_changed
    with zipfile.ZipFile(path) as z:
        items = [(i, z.read(i.filename)) for i in z.infolist()]
    tmp = path.with_suffix(".tmp")
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as z:
        for info, data in items:
            if info.filename == "Metadata/project_settings.config":
                cfg = json.loads(data.decode("utf-8"))
                mark_changed(cfg, keys)
                data = json.dumps(cfg, indent=4).encode("utf-8")
            z.writestr(info, data)
    tmp.replace(path)


def lost_colours(path: Path) -> list:
    """Layer ranges printed in one slot that is not the slot of the upper layers. The slicer sometimes (mostly on a busy
    machine) puts a whole multi-colour layer in one slot (seen 2026-12-22); slicing again fixes it."""
    import re
    import zipfile
    with zipfile.ZipFile(path) as z:
        if "Metadata/slice_info.config" not in z.namelist():
            return []
        info = z.read("Metadata/slice_info.config").decode("utf-8")
    rows = []
    for slots, ranges in re.findall(r'filament_list="([^"]*)" layer_ranges="([^"]*)"', info):
        nums = [int(n) for n in ranges.split()]
        rows += [(first, last, slots.split()) for first, last in zip(nums[::2], nums[1::2])]
    rows.sort()
    return [f"{first}-{last}" for first, last, slots in rows[:-1] if len(slots) == 1 and slots != rows[-1][2]]


def hm(seconds) -> str:
    seconds = int(seconds)
    return f"{seconds // 3600}h{seconds % 3600 // 60:02d}m"


if __name__ == "__main__":
    sys.exit(main())
