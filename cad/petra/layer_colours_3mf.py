"""Bambu 3MF whose colour changes at print heights (one filament swap per change, no per-layer swapping: cheap in time).
Usage: python layer_colours_3mf.py piece.stl out.3mf '#c1' 'z:#c2' ['z:#c3' ...]   (env NMAP="1 2 2 1" = nozzle per slot)
z = the height above which the next colour is used (0.28 layers, 0.2 first layer). Writes Metadata/custom_gcode_per_layer.xml
(type 2 = tool change) and maps every slot on the plate (else the CLI stops: "filament slot 2 is not present in filament_map").
Slice: bambu_slice.py out.3mf with 4 --filament and --nozzle-map matching NMAP."""
import sys, json, math, zipfile, numpy as np, trimesh
from pathlib import Path
CAD = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CAD))
from threemf import build_project_settings, write_bambu_3mf
stl, out, first, *changes = sys.argv[1:]
m = trimesh.load(stl)
c = (m.bounds[0] + m.bounds[1]) / 2
m.apply_translation([-c[0], -c[1], 0])
cols = [first] + [ch.split(":")[1] for ch in changes]
tpl = open(CAD / "config" / "bambu_project_4fil_pla.config", "rb").read()
cfg = json.loads(build_project_settings(tpl, cols))
cfg.update(layer_height="0.28", sparse_infill_density="10%", sparse_infill_pattern="lightning", top_shell_layers="4")
import os
NMAP = os.environ.get("NMAP", "1 2 1 1").split()                             # nozzle per filament slot (1 left, 2 right)
cfg["filament_map"] = NMAP[:len(cols)]
tmp = out + ".tmp"
write_bambu_3mf(tmp, [("petra_keyholder", m, 1)], center=(160, 160), name="petra_keyholder", project_settings=json.dumps(cfg, indent=4).encode())
layers = []
for i, ch in enumerate(changes):
    z = float(ch.split(":")[0])
    k = math.floor((z - 0.2) / 0.28 + 1e-9) + 1                               # last layer whose top <= z
    top = round(0.2 + 0.28 * k, 2)                                            # first layer above z gets the new colour
    layers.append(f'<layer top_z="{top}" type="2" extruder="{i + 2}" color="{cols[i + 1]}" extra="" gcode="tool_change"/>')
    print(f"swap to colour {i + 2} ({cols[i + 1]}) at layer {k + 1} (top z {top})")
xml = ('<?xml version="1.0" encoding="utf-8"?>\n<custom_gcodes_per_layer>\n<plate>\n<plate_info id="1"/>\n' + "\n".join(layers) +
       '\n<mode value="MultiAsSingle"/>\n</plate>\n</custom_gcodes_per_layer>\n')
with zipfile.ZipFile(tmp) as zin, zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename == "Metadata/model_settings.config":            # the plate must map every filament slot to a nozzle
            data = data.decode().replace('key="filament_maps" value="1"', f'key="filament_maps" value="{" ".join(NMAP)}"') \
                                .replace('key="filament_volume_maps" value="0"', 'key="filament_volume_maps" value="0 0 0 0"').encode()
        zout.writestr(item, data)
    zout.writestr("Metadata/custom_gcode_per_layer.xml", xml)
import os; os.remove(tmp)
print("wrote", out)
