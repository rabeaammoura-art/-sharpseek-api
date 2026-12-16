"""Pack the swallows key holder STLs into a Bambu Studio 3MF: slot 1 gold (birds), slot 2 bronze (branch + hooks),
slots 3-4 spare. Prime tower above the piece. Gold on the left nozzle, bronze on the right (no AMS swaps).
Usage: python cad/swallows/make_3mf.py <outdir_with_stl> <out.3mf> [--tower-x 155 --tower-y 235 --tower-w 40]"""
import argparse
import json
import sys
from pathlib import Path

import trimesh

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from threemf import build_project_settings, write_bambu_3mf  # noqa: E402

ap = argparse.ArgumentParser(); ap.add_argument("src"); ap.add_argument("out")
ap.add_argument("--tower-x", type=float, default=155.0); ap.add_argument("--tower-y", type=float, default=235.0)
ap.add_argument("--tower-w", type=float, default=40.0)
ap.add_argument("--center", default="175,110", help="plate position of the piece centre (x,y mm)")
ap.add_argument("--layer", type=float, default=0.24, help="layer height (0.24 = the chosen speed/quality)")
a = ap.parse_args()
src = Path(a.src)
parts = {n: trimesh.load(src / "stl" / f"swallows__{n}.stl") for n in ("gold", "bronze")}
b = trimesh.util.concatenate(list(parts.values())).bounds
mid = ((b[0][0] + b[1][0]) / 2, (b[0][1] + b[1][1]) / 2)
for m in parts.values():
    m.apply_translation([-mid[0], -mid[1], 0])
template = (Path(__file__).resolve().parents[1] / "config" / "bambu_project_4fil_pla.config").read_bytes()
colours = ["#D4AF37", "#6B4423", "#F2F2F2", "#1A1A1A"]
cx, cy = map(float, a.center.split(","))
ps = json.loads(build_project_settings(template, colours, (a.tower_x, a.tower_y, a.tower_w)))
ps["layer_height"] = f"{a.layer:g}"
write_bambu_3mf(a.out, [("birds_gold", parts["gold"], 1), ("branch_bronze", parts["bronze"], 2)], center=(cx, cy),
                name=Path(a.out).stem, project_settings=json.dumps(ps, indent=4), nozzle_map=[1, 2, 1, 1])
print("wrote", a.out, "piece", (b[1] - b[0]).round(1).tolist())
