#!/usr/bin/env python3
"""STL -> Bambu Studio project 3MF with the print settings already inside, so the owner opens it and only presses Slice.

  python cad/project_3mf.py part.stl out.3mf --name my_part --filament "Bambu PETG HF @BBL H2D 0.4 nozzle" \
         --process "0.24mm Standard @BBL H2D" --set wall_generator=arachne --check

--check slices the finished file with nothing but its own settings and prints the time (Linux, same CLI as bambu_slice.py).
"""
import argparse
import json
import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path

import bambu_slice as B


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("stl", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--name", help="object name shown in Bambu Studio (default: file name)")
    ap.add_argument("--printer", default="Bambu Lab H2D 0.4 nozzle")
    ap.add_argument("--process", default="0.20mm Standard @BBL H2D")
    ap.add_argument("--filament", default="Bambu PETG HF @BBL H2D 0.4 nozzle")
    ap.add_argument("--plate", default="Textured PEI Plate")
    ap.add_argument("--colour", default="#FFF4DC", help="filament colour shown on screen")
    ap.add_argument("--set", action="append", default=[], metavar="KEY=VALUE")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    name = a.name or a.stl.stem
    changes = dict(kv.split("=", 1) for kv in a.set)
    machine, process = B.flatten("machine", a.printer), B.flatten("process", a.process)
    stock = dict(process)
    # speeds are lists with one value per nozzle variant: fill the whole list
    changes = {k: [v] * len(stock[k]) if isinstance(stock.get(k), list) else v for k, v in changes.items()}
    process.update(changes, curr_bed_type=a.plate)
    tmp = Path(tempfile.mkdtemp(prefix="project3mf_"))
    try:
        for n, d in (("machine", machine), ("process", process), ("filament", B.flatten("filament", a.filament))):
            (tmp / f"{n}.json").write_text(json.dumps(d), encoding="utf-8")
        import trimesh
        mesh = trimesh.load(a.stl, force="mesh")
        (x0, y0, z0), (x1, y1, _) = mesh.bounds
        cx, cy = B.plate_center(machine)
        mesh.apply_translation([cx - (x0 + x1) / 2, cy - (y0 + y1) / 2, -z0])
        mesh.export(tmp / f"{name}.stl")
        run = subprocess.run([B.CLI, "--load-settings", f"{tmp / 'machine.json'};{tmp / 'process.json'}",
                              "--load-filaments", str(tmp / "filament.json"), "--arrange", "0", "--orient", "0",
                              "--outputdir", str(tmp), "--export-3mf", "raw.3mf", str(tmp / f"{name}.stl")],
                             capture_output=True, text=True)
        if run.returncode:
            raise SystemExit((run.stdout + run.stderr)[-600:])
        changed = sorted(k for k, v in changes.items() if stock.get(k) != v)
        with zipfile.ZipFile(tmp / "raw.3mf") as src, zipfile.ZipFile(a.out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as dst:
            for item in src.infolist():
                data = src.read(item)
                if item.filename.endswith("project_settings.config"):
                    cfg = json.loads(data)
                    noz = list(cfg["nozzle_diameter"])
                    n = len(noz)
                    # Bambu Studio keeps only the changed keys that are listed here; the CLI leaves the list empty.
                    cfg["different_settings_to_system"] = [";".join(changed), "", ""]
                    cfg["filament_colour"] = [a.colour]
                    # the CLI writes one nozzle for the two-nozzle H2D ("No valid nozzle found" when sliced again)
                    cfg.update(extruder_nozzle_count=["1"] * n, extruder_nozzle_diameter=noz,
                               extruder_nozzle_slot=[str(i) for i in range(n)], extruder_nozzle_stats=["Standard#1"] * n,
                               extruder_nozzle_stats_new=["Standard#1"] * n, extruder_nozzle_volume_type=["Standard"] * n)
                    data = json.dumps(cfg, indent=4, ensure_ascii=False).encode("utf-8")
                elif item.filename.endswith("model_settings.config"):
                    data = data.decode("utf-8").replace(f'value="{name}.stl"', f'value="{name}"').encode("utf-8")
                dst.writestr(item.filename, data)
        print(f"{a.out}: {a.out.stat().st_size / 1e6:.1f} MB, settings changed from the stock profile: {', '.join(changed) or 'none'}")
        if a.check:
            with open(tmp / "log.txt", "w", encoding="utf-8") as log:
                subprocess.run([B.CLI, "--slice", "0", "--outputdir", str(tmp), "--export-3mf", "check.3mf",
                                str(a.out.resolve())], stdout=log, stderr=log)
            res = json.loads((tmp / "result.json").read_text(encoding="utf-8"))
            if res["return_code"]:
                raise SystemExit(f"CHECK FAILED: {res['error_string']}")
            plate = res["sliced_plates"][0]
            print(f"check: {B.hm(int(plate['total_predication']))}  {sum(f['total_used_g'] for f in plate['filaments']):.1f} g"
                  f"  warning: {plate['warning_message'] or 'none'}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
