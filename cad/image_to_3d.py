"""Picture -> printable 3D model (free replacement for Meshy).

Uses the free TRELLIS Hugging Face space (ZeroGPU, owner's HF account; in a cloud
session the token is injected by the network proxy, so do NOT pass a token here),
then makes the mesh printable: Z-up, scaled to the height asked, voxel remesh to a
single watertight body, dropped on z=0. Writes <out>.stl, <out>.glb (raw) and
<out>_preview.png.

    python cad/image_to_3d.py picture.png out/name --height 80 [--seed 1] [--voxel 0.35]

Then run /3d-print-test and /3d-cost on the STL. Keep customer pictures and results
out of git (public repo).
"""
import argparse
import shutil

import numpy as np
import trimesh


def generate(image, out, seed):
    from gradio_client import Client, handle_file
    c = Client("trellis-community/TRELLIS")
    c.predict(api_name="/start_session")
    img = c.predict(image=handle_file(image), api_name="/preprocess_image")
    r = c.predict(image=handle_file(img), multiimages=[], seed=seed,
                  ss_guidance_strength=7.5, ss_sampling_steps=12,
                  slat_guidance_strength=3, slat_sampling_steps=12,
                  multiimage_algo="stochastic", mesh_simplify=0.95,
                  texture_size=1024, api_name="/generate_and_extract_glb")
    shutil.copy(r[2], out + ".glb")
    return out + ".glb"


def make_printable(glb, height, voxel):
    s = trimesh.load(glb, force="mesh")
    s.merge_vertices()
    s.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))  # Y-up -> Z-up
    s.apply_scale(height / s.extents[2])
    v = s.voxelized(voxel).fill()
    m = v.marching_cubes
    m.apply_transform(v.transform)
    parts = m.split(only_watertight=False)
    if len(parts) > 1:
        m = max(parts, key=lambda b: abs(b.volume))
    trimesh.smoothing.filter_taubin(m, lamb=0.5, nu=-0.53, iterations=15)  # remove voxel steps, keeps volume
    m.apply_translation([-m.centroid[0], -m.centroid[1], -m.bounds[0][2]])
    return m


def preview(m, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    f = plt.figure(figsize=(10, 5))
    for i, az in enumerate([-60, 120]):
        ax = f.add_subplot(1, 2, i + 1, projection="3d")
        sh = 0.35 + 0.65 * np.clip(m.face_normals @ np.array([0.4, -0.5, 0.77]), 0, 1)
        ax.add_collection3d(Poly3DCollection(m.triangles, facecolors=np.c_[sh * .55, sh * .65, sh * .8], edgecolor="none"))
        r, c = m.extents.max() / 2, m.bounds.mean(0)
        ax.set_xlim(c[0] - r, c[0] + r); ax.set_ylim(c[1] - r, c[1] + r); ax.set_zlim(c[2] - r, c[2] + r)
        ax.view_init(15, az); ax.axis("off")
    plt.tight_layout(); plt.savefig(path, dpi=110)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("image"); p.add_argument("out")
    p.add_argument("--height", type=float, default=80, help="model height in mm")
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--voxel", type=float, default=0.25, help="remesh detail in mm (smaller = finer, slower)")
    p.add_argument("--glb", help="skip generation, use this GLB")
    a = p.parse_args()
    glb = a.glb or generate(a.image, a.out, a.seed)
    m = make_printable(glb, a.height, a.voxel)
    m.export(a.out + ".stl")
    preview(m, a.out + "_preview.png")
    print(f"{a.out}.stl  watertight={m.is_watertight}  size={np.round(m.extents, 1)} mm  volume={m.volume / 1000:.1f} cm3")
