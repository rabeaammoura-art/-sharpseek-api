# AI CAD head-to-head test (same prompt for every model)

Copy everything below the line and paste it into the model's chat (e.g. build.nvidia.com, Nemotron 3 Ultra).
Send back the Python script it gives, as-is (paste it in the chat or save it as `cad/ai_test/nemotron.py`).

---

You are a CAD engineer for FDM 3D printing (Bambu Lab H2D, 0.4 mm nozzle, PLA).
Write ONE complete Python 3 script that builds a desk phone stand and saves it as `phone_stand.stl`
in the current folder. Use only: numpy, shapely, trimesh, manifold3d (or build123d 0.13). No other libraries,
no internet, no user input. The script must run as-is with `python script.py`.

Requirements:
1. One single solid piece, watertight mesh, units in millimetres.
2. Holds a phone in landscape or portrait; phone thickness with case up to 12 mm.
   The back rest leans back 65 degrees from the desk (25 degrees from vertical).
3. Front lip in front of the phone, 10 mm high, so the phone does not slide.
4. A cable hole/slot (at least 12 mm wide) at the bottom of the phone slot so a charger plug fits from behind.
5. Stable: footprint at least 80 mm wide and 75 mm deep; the phone's weight must not tip it backwards or forwards.
6. Must print with NO supports, lying in the orientation you choose (the STL must already be in that
   orientation, flat face on z = 0). No overhangs steeper than 45 degrees from vertical, no bridges longer than 10 mm.
7. Minimum wall thickness 2 mm. Rounded or chamfered outer edges are a bonus.
8. Total size must fit within 100 x 100 x 120 mm. Use as little plastic and print time as reasonable.

At the end print the bounding box size and the volume in cm^3.
Explain in 3 lines which orientation it prints in and why it needs no supports.
