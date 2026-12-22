# H2D slicing notes (measured with the Bambu Studio CLI) — for Claude

- Nozzle areas in the profile: left x 0-325, right x 25-350, y 0-320. **Effective** limit is smaller: a 14 mm prime tower
  works at x=290 (ends 304) but fails at x=306 (ends 320) on the left nozzle ("G-code in unprintable area").
  On the right nozzle a tower at x=334-348 is rejected ("outside the printable area").
- => **A 300 mm multi-colour plate + prime tower does not fit.** 280 mm + 14 mm tower fits (plate x 3-283, tower x=288).
  Measured 280 mm, PETG (AD-PETG white + 3 translucent), tower on: 5h30m, 204 g, 1.52 JOD.
- A narrow tower (14 mm) costs ~+12 min vs a 40 mm tower on the 150 mm plate (2h09 vs 1h55).
- Slices **without** a prime tower are unreliable for multi-colour (one run gave 21 million g). Always pass `--tower-x`.
- Useful `bambu_slice.py` flags: `--tower-x/--tower-y/--tower-width`, `--nozzle 1|2`. For 3MF input the wrapper sets
  all colours on one nozzle (Manual map), skirt off, brim off (they leave the bed beside a big plate), tower brim 0.
- JSON keys of the generator: `plate_x`, `plate_y` position the plate on the bed (default 162.5, 160).
- The GUI may place the tower differently from the CLI: re-check in Bambu Studio when the printer arrives.

- **Decision: largest size is now 280 mm** (300 + tower does not fit). Sizes 150 / 200 / 280. Rails need a frame band >= ~11 mm (280+).

## Estimates are noisy (measured)
- The same multi-colour 3MF sliced twice with identical flags gave 2h47m/62.0 g and 2h36m/59.8 g; an earlier run of the same
  geometry gave 2h02m/56.7 g. Treat multi-colour times as **ranges of about +-20 %**, not exact numbers. Single-colour parts are stable.
- Bambu Studio (GUI) is the reference once the printer is there.
- The generated 3MF now carries 4 filaments + slot colours + prime tower (templates `config/bambu_project_4fil_{pla,petg}.config`).
  Sliced directly with only its embedded settings (CLI): 150 mm standard, PLA, 1h49m / 62.5 g, no warnings.
- Windows: `bambu_slice.py` works with the installed Bambu Studio (commit eef8ef5 from the laptop session): 150 mm test 2h07m / 60.6 g vs ~2h09m on Linux.

## Largest coloured plaque (measured, CLI)
- One nozzle reaches about x=305 for the prime tower. The generator now places the plaque 4 mm from the left edge and the
  tower 3 mm right of it, as wide as the room allows (8-14 mm). `TOWER_LIMIT = 305` in `newborn_plaque.py`.
- 285 mm (tower 12 mm): 4h24m / 199.5 g (PLA). 290 mm (tower 8 mm): 4h37m / 207.6 g (PLA). 300 mm: no room (tried in Bambu Studio, failed).
- Bigger coloured plaques would need: two half-plates joined, or a single-colour print (no tower).

- **100 % infill through the CLI:** `--set sparse_infill_density=100%` alone fails ("Invalid parameter value(s)", 0h00m); add `--set sparse_infill_pattern=zig-zag`.

## Scarf seam for smooth round parts (owner 2026-12-11, use by default on spheres / cylinders)
- Bambu Studio: Process > Quality > Seam: Scarf joint seam = **External** (outer wall only), Conditional scarf joint = **off**,
  Scarf start height = **30%**. Same idea in the filament settings (from the owner's video): scarf seam type "Contour and hole",
  start height 30%, slope gap 40%, length 2 mm.
- CLI keys: `seam_slope_type=external seam_slope_conditional=0 seam_slope_start_height=30% seam_slope_inner_walls=0`.
- Cost: +3 min on a 7h20m sphere, same grams.

## Slicer sometimes prints a whole multi-colour layer in one slot (CLI, measured 2026-12-22)
- Same file, same settings: with 4 slicers running at once, 2 of 8 runs of one 4-colour plate put all of layer 2 in the blue slot; the
  other 6 were right. A second 4-colour plate failed once in 12 runs, a 3-colour plate 0 of 8. Not caused by equal slot colours (it also happened with 4 different colours).
- Slicing again fixes it. `bambu_slice.py` prints a WARNING when it sees it. Not known if the GUI does it too: always look at the
  first colour layers in the Preview before printing.

## Same preset in every slot = no prime tower (CLI 02.09, measured 2026-12-17)
- When every filament slot loads the same preset (e.g. 4 x PETG Basic), the CLI merges them ("map all the filaments to the
  same one"), logs "disable prime tower for only one filament" and slices WITHOUT a tower, even with `--tower-x`.
  Earlier runs with different presets per slot were not affected; same-preset multi-colour estimates before this date had no tower.
- Fixed in `bambu_slice.py`: a repeated preset gets a unique name per slot (`... slot2`), and it warns when the G-code has no tower.
- With the tower really on, the H2D rib-wall tower came out about 30 x 30 mm although 14 mm was asked: keep x + ~32 <= 305.
- If each nozzle keeps one filament for the whole plate the tower adds only 1-2 min; with swaps on one nozzle more (+4 min on a small plate).

## Where the time goes: `cad/gcode_time.py` (2026-12-17)
- `python cad/gcode_time.py cad/out/bambu/<name>/out.3mf [--plate N] [--bands z1,z2,...]`: time by feature, by object and by
  height band. Own planner (trapezoids, classic jerk, M204, nozzle switch / load times) was within 1-2 % of the CLI total on 5 plates;
  the shares are scaled to the CLI total.
- Thin solid plates dominate: one solid 260 x 228 mm layer at 0.28 takes ~15-18 min, the first layer ~25-31 min
  (50 / 105 mm/s, accel 500). Colour swaps between the two nozzles cost about a minute per plate.
- Settings-only test on four such plates (CLI): first layer 80 / 160 mm/s + accel 2000 saved 39 min of 7h19m; hidden top surfaces
  300 mm/s + accel 6000 saved ~10 min more. Not tried on the printer yet (first-layer adhesion).
- Small separate columns (posts, screw tubes) cost about 1 s each per layer (travel, retract, short perimeters):
  17 posts over 80 layers came to ~23 min. Use few of them, keep them short, or join them to a wall.
## Second-material letters on flexing TPU (real print, 2026-12)
Gold PETG letters 1 mm proud on a 2 mm TPU 95A strap (bonded only, no anchor) printed fine but fell off within two days of wear.
Rule: anchor them mechanically - letter base 0.4 mm wider per side, buried ~0.8 mm in the TPU, TPU printed over the base rim.

## 3MF settings that Bambu Studio keeps (2026-12-19)
- Studio rebuilds the process from the system preset named in `print_settings_id` and keeps only the process keys listed in
  `different_settings_to_system[0]` (semicolon list). A 3MF with layer_height 0.28 opened at 0.20 until the key was listed;
  listed, it opened as "* 0.20mm Standard" with 0.28. `threemf.mark_changed(cfg, keys)` does it; the CLI does not care.
- Filament presets matter for time: the same plates sliced with "PETG Translucent" for two slots took much longer in the GUI
  than with PETG Basic (lower flow in that preset).
