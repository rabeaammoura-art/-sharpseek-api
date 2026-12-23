"""Letter hearts (heart35_*.3mf, clear TPU + PETG) -> 2-colour PLA (owner 2026-12-21: drop the slow clear TPU).

Body (background) in one colour, letter + small hearts in the second colour, on the FACE (z 0..DEPTH, face down on the
plate) since an opaque body would hide a drawing buried in the middle. Same outlines as the TPU file.

python cad/coaster/letters_pla.py cad/print_files/coaster/heart35_AZ.3mf cad/print_files/coaster/heart35_AZ_pla.3mf
"""
import argparse, json, re, sys, zipfile
from pathlib import Path
import numpy as np
import trimesh

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from threemf import write_bambu_3mf_multi, mark_changed  # noqa: E402

BODY, ART = "#161616", "#D4AF37"          # default: black PLA+ body, silk gold letter (any 2 PLA colours work)


def read_objects(path):
    z = zipfile.ZipFile(path)
    cfg = z.read("Metadata/model_settings.config").decode()
    objs = []
    for k, blk in enumerate(re.findall(r'<object id="\d+">(.*?)</object>', cfg, re.S), start=1):
        name = re.search(r'key="name" value="([^"]+)"', blk).group(1)
        parts = re.findall(r'<part .*?key="name" value="([^"]+)".*?key="matrix" value="([^"]+)"', blk, re.S)
        xml = z.read(f"3D/Objects/object_{k}.model").decode()
        meshes = []
        for ob in re.findall(r"<mesh>(.*?)</mesh>", xml, re.S):
            v = np.array(re.findall(r'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"', ob), float)
            f = np.array(re.findall(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"', ob), int)
            meshes.append(trimesh.Trimesh(v, f, process=True))
        m = [float(x) for x in parts[0][1].split()]
        objs.append((name, dict(zip([p[0] for p in parts], meshes)), (m[3], m[7])))
    return objs


def convert(parts, depth):
    art_names = [n for n in parts if n != "clear_tpu"]
    shell = max(parts["clear_tpu"].split(only_watertight=False), key=lambda s: s.volume)   # outer skin = full heart (TPU pockets filled)
    art = trimesh.boolean.union([parts[n] for n in art_names], engine="manifold")
    art.apply_translation((0, 0, -art.bounds[0][2]))         # drawing moved down onto the face
    if depth < art.bounds[1][2]:
        art = trimesh.boolean.intersection([art, trimesh.creation.box(bounds=[art.bounds[0] - 1, [*(art.bounds[1][:2] + 1), depth]])], engine="manifold")
    body = trimesh.boolean.difference([shell, art], engine="manifold")
    return [("body", body, 1), ("letter", art, 2)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("out")
    ap.add_argument("--depth", type=float, default=0.6, help="colour depth on the face (mm)")
    ap.add_argument("--body", default=BODY); ap.add_argument("--art", default=ART)
    a = ap.parse_args()
    objs = []
    for name, parts, pos in read_objects(a.src):
        p = convert(parts, a.depth)
        for n, m, _ in p:
            assert m.is_watertight, (name, n)
        objs.append((name, p, pos))
        print(name, "ok")
    cfg = json.loads((HERE.parent / "config" / "bambu_project_4fil_pla.config").read_text())
    # keep the 4-slot template (the CLI crashes on smaller ones); only slots 1-2 are used
    cfg["filament_colour"] = [a.body.upper(), a.art.upper(), "#F4F4F0", "#D61F26"]
    cfg["filament_map_mode"], cfg["filament_map"] = "Manual", ["1"] * 4
    cfg["enable_prime_tower"], cfg["wipe_tower_x"], cfg["wipe_tower_y"] = "1", ["160"], ["230"]
    mark_changed(cfg, ["enable_prime_tower", "wipe_tower_x", "wipe_tower_y"])
    write_bambu_3mf_multi(Path(a.out), objs, json.dumps(cfg, indent=4))
    print("->", a.out)


if __name__ == "__main__":
    main()
