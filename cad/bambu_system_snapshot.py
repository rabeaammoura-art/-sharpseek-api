"""Write cad/config/bambu_system_h2d.json: the Bambu system preset values (H2D process, printer, some filaments) and
which keys belong to the process / filament / printer preset.

threemf.py compares a project against it to fill `different_settings_to_system`. Bambu Studio (GUI) opens a 3MF whose
print/printer/filament_settings_id names a system preset by taking the system preset and keeping ONLY the keys listed
there; everything else falls back to the system value (layer height, supports, raft, brim ... were lost that way).

Linux only (needs the Bambu Studio CLI from cad/setup.sh) and internet for the key lists from Bambu Studio's source.
Re-run after a Bambu Studio update:  python cad/bambu_system_snapshot.py
"""
import json
import re
import subprocess
import sys
import tempfile
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT))
from bambu_slice import CLI, flatten  # noqa: E402

PRINTER = "Bambu Lab H2D 0.4 nozzle"
PROCESS = "0.20mm Standard @BBL H2D"
FILAMENTS = ["Bambu PLA Basic @BBL H2D", "Bambu PLA Matte @BBL H2D", "Bambu PETG Basic @BBL H2D 0.4 nozzle",
             "Bambu PETG HF @BBL H2D 0.4 nozzle", "Bambu PETG Translucent @BBL H2D 0.4 nozzle",
             "Bambu TPU 95A HF @BBL H2D 0.4 nozzle", "Bambu ASA @BBL H2D 0.4 nozzle"]
SRC = "https://raw.githubusercontent.com/bambulab/BambuStudio/master/src/libslic3r/"
OUT = ROOT / "config" / "bambu_system_h2d.json"


def _block(src, name):
    """String literals of a C++ `name { ... };` initialiser, comments removed."""
    body = src[src.index(name):]
    body = body[body.index("{") + 1:body.index("};")]
    body = re.sub(r"/\*.*?\*/", "", body, flags=re.S)
    body = re.sub(r"//[^\n]*", "", body)
    return re.findall(r'"([^"]+)"', body)


def key_lists():
    get = lambda f: urllib.request.urlopen(SRC + f, timeout=60).read().decode("utf-8")  # noqa: E731
    preset, pconf = get("Preset.cpp"), get("PrintConfig.cpp")
    printer = (_block(preset, "s_Preset_printer_options") + _block(preset, "s_Preset_machine_limits_options")
               + _block(pconf, "m_extruder_option_keys ="))
    return {"print": _block(preset, "s_Preset_print_options"), "filament": _block(preset, "s_Preset_filament_options"),
            "printer": sorted(set(printer))}


def system_project(tmp, filament):
    """Full project config the CLI writes for the untouched system presets (fills every default)."""
    files = []
    for kind, name in (("machine", PRINTER), ("process", PROCESS), ("filament", filament)):
        f = tmp / f"{kind}.json"
        f.write_text(json.dumps(flatten(kind, name)), encoding="utf-8")
        files.append(f)
    cube = tmp / "cube.stl"
    import trimesh
    trimesh.creation.box((10, 10, 10)).export(cube)
    subprocess.run([CLI, "--load-settings", f"{files[0]};{files[1]}", "--load-filaments", str(files[2]),
                    "--arrange", "1", "--outputdir", str(tmp), "--export-3mf", "sys.3mf", str(cube)],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return json.loads(zipfile.ZipFile(tmp / "sys.3mf").read("Metadata/project_settings.config"))


def main():
    keys = key_lists()
    snap = {"printer": PRINTER, "process": PROCESS, "keys": keys, "filaments": {}}
    with tempfile.TemporaryDirectory() as t:
        for i, fil in enumerate(FILAMENTS):
            cfg = system_project(Path(t), fil)
            if i == 0:
                snap["version"] = cfg.get("version")
                snap["print_values"] = {k: cfg[k] for k in keys["print"] if k in cfg}
                snap["printer_values"] = {k: cfg[k] for k in keys["printer"] if k in cfg}
            snap["filaments"][fil] = {k: cfg[k] for k in keys["filament"] if k in cfg}
    OUT.write_text(json.dumps(snap, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"{OUT}: Bambu {snap['version']}, {len(snap['print_values'])} process / {len(snap['printer_values'])} printer keys, "
          f"filaments: {', '.join(snap['filaments'])}")


if __name__ == "__main__":
    main()
