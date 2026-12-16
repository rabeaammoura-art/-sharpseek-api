# ZT-Forge: image -> layered filament painting (HueForge-style)

Our own tool (no HueForge licence needed). Brought in from a chat session of 2026-11-09 (handoff zip).

```
python cad/hueforge/zt_forge.py IMAGE OUT --px 0.3 --mode color --smooth 0 --base 0.64 --top 2.4 \
  --filaments '[["#111111",0.4],["#1E4FB4",2.5],["#D4A017",4],["#F2F2F2",5]]'
python cad/hueforge/check_stl.py OUT.stl
```

Outputs `OUT.stl` (watertight heightfield), `OUT_preview.png` (simulated print), `OUT_swaps.txt` (layers to swap filament).

* Filaments are `[hex, TD]`, ordered dark -> light. Seen colour = Beer-Lambert stack, `a = 1 - 10^(-t / (TD * 0.2))`.
* `--mode luma`: height from lightness (classic). `--mode color`: per pixel, the height whose stacked colour is nearest in Lab
  (keeps a gold area gold when it has the same lightness as a white-lit area).
* Print: 0.08 mm layers, 0.16 mm first layer, 100 % infill, no supports, never scale Z (X/Y together only). All filaments the same
  material (all PLA).
* TD values of our own filaments are **estimates** until a printed sample is photographed and fitted.
* Images, STLs and previews stay out of git (`cad/out/`); only use images we may sell (customer's / owner's / own AI images).

## zt_accent.py: 5th colour on the second nozzle + a ready 3MF (2026-12-16)
`python cad/hueforge/zt_accent.py IMAGE OUT --width 200 [--margin 4] [--crop x,y,w,h]`
* Same painting as `zt_forge.py --mode color`, plus an **accent** filament (default pink `#E8AFCF`, TD 5) laid as 1-3 layers on
  top where the picture has that hue (Lab hue < 58 deg, chroma > 8, L > 45; cleaned). Printed by the **right nozzle**
  (external spool), the 4-filament stack by the AMS on the left nozzle (nozzle map 1,1,1,1,2).
* The 3MF needs **no manual swaps**: the stack is cut into one part per filament band; 0.08 Extra Fine preset, first layer
  0.16, 100 % zig-zag and the prime tower are written into the file.
* `--crop` (mm from the picture's top-left) = test patch from the final fields (same swaps); `--margin` = plain border to
  hide under a frame lip. Outputs `OUT.3mf`, `OUT_preview.png`, `OUT_stl/`, `OUT_info.json`.
