# Work log (shared by cloud and laptop sessions)

Every session — cloud or laptop — appends a short entry here at the end of each task and commits it, so the others can
read what happened. Newest first. Keep it factual and short; this repo is public (no prices, no private data).

## 2026-12-30 (cloud) — owner's magnets + first fridge magnet file
- **Owner's magnets (two types): D6 x 2.5 and D5 x 0.75 (20 pcs).** Fridge magnets use 2 x D6 x 2.5.
- Pocket from the back, no glue: D6.2 x 2.6 deep, 4 crush ribs to D5.9, 0.3 lead-in; base 3.4 (0.8 mm above the pocket) + 0.8 raised lines. Fit NOT tested yet.
- 56 x 66 x 4.2 mm, 3 colours PLA; print_test 0 problems; CLI 23 min / 10.9 g with tower. Files and generator are in the private repo (`magnet/`).
- Left: owner test print (magnet fit, hold on the fridge, dots of the text).
- Second file: two magnets on one plate. Owner's spools: black = external spool (right nozzle, slot 1), white = AMS 2, blue = AMS 3 (left nozzle). CLI ~34 min / 18.9 g. CLI stats lump the first filament (white) into slot 1 when slot 1 is not the starting filament; the header still lists 1,2,3.

Entry format: `## 2026-12-23 (cloud) — Arabic name on the cat charm + one-file set
- charm16.py now shapes Arabic names (rtl). Cat charm "فيروز" made.
- Set in one file: cat charm (PLA purple+gold, left nozzle) + slim strap + sliding loop (TPU, right nozzle). Layer-by-layer = 57 min (nozzle swap every layer); **print by object = 27 min / 7.8 g** (objects spread far apart, otherwise the slicer refuses). Use by-object for mixed TPU+PLA sets. Not printed yet.

## 2026-12-23 (cloud) — cat-face pet charm, whiskers like the Snow White tag
- Owner rejected whiskers sticking out; wants them like the Snow White tag: 3 purple lines per side through the gold, outer ends spread, inner ends converge. Built on the owner's own cat picture (shapes16/charm16.py, `python charm16.py NAME cat`), 32 x 41 mm, rounded loop for the slim strap. CLI 16 min / 4.9 g. Print test: only the known touching-parts note + loop roof bridge. Not printed.

## 2026-12-23 (cloud) — cost of one bracelet + charm
- Owner uploaded the price sheet (copied to the git-ignored cad/config/filament_prices.xlsx; no prices in git). Strap + sliding loop (TPU): 10 min / 3.2 g. Pet charm (2-colour PLA, with tower): 14-16 min / 4.1-4.7 g. Cost told to the owner in chat only.
- Note: the filament price set in the owner's Bambu Studio differs from the sheet.
- Round-cord + sliding bead idea still waiting for the owner's OK.
Entry format: `## 2026-12-21 (cloud) - 3D ZONE TECH logo saved
- Owner's logo (blue 3D with orange top layers + nozzle, ZONE blue / TECH orange, black background) saved as `brand/3dzt_logo.png` (+ .webp original). Not a CAD model yet.
- Left: owner decides whether to make a printable relief/sign from it.

## 2026-12-22 (cloud) - Ramadan dial calendar: GPT Mecca text -> "رمضان مبارك"
- designs.MECCA_TEXT replaces GPT's traced lettering in the bottom band (same place/width, thickened to match). Everything else unchanged.
- File now carries base v3 (bar + legs). Print test 0 problems. Sent as mecca_gpt_mubarak.3mf.

## 2026-12-22 (cloud) - Ramadan dial calendar: base v3 (v2 took 37 min in Studio)
- Base v3: slotted bar 50 x 21 x 12 (slot 10 deep, 5 deg, ribs) + two 7 mm legs 3 mm high reaching 65 mm back. Same footprint, 8 g, ~11 min CLI.
- Print test 0 problems. Left: owner test-prints base_v3_test.3mf on his plate; then rebuild the 5 design files.

## 2026-12-22 (cloud) - Ramadan dial calendar: base v2 (the plate tipped back and lifted out)
- Cause: 10 deg tilt + 8 mm slot with 0.35 play + base only 44 deep -> centre of mass over the back edge.
- Base v2 (fast mode): 80 x 70 x 15, slot 12 deep, 5 deg tilt, 0.25 clearance + 3 crush ribs per wall (0.4 high, lead-in ramp; gap at a rib 2.1 for a 2.4 plate).
- Print test 0 problems; base alone ~27 min (CLI). Generator also writes out/<shape>/base_only.3mf.
- Left: owner prints base_only first and tests it on his plate; then rebuild the 5 design files with the new base.

## 2026-12-21 (cloud) - Ramadan cut-out triptych ("A Ramadan night in old Amman", owner's GPT picture, NOT in git) + bambu_slice 3MF fix
- Picture from the new creative prompt (grandfather + child with lantern, crescent with lantern, window with cat and dallah, old Amman roofs). Added "رمضان" / "كريم" in two lines (Baloo Bhaijaan 2 ExtraBold, raqm shaping) in the empty band of the centre panel, then `cutout_panels.py` (315 high, 2 mm): 157 x 315 x 2 mm each, islands bridged (5 / 11 / 5), print_test 0 problems.
- CLI PLA 0.25 + 1 wall + no skirt/brim: 2h08m / 1h57m / 2h16m = 6h22m / 155 g. Sliced 3MFs + preview sent.
- `bambu_slice.py`: out.3mf now lists every --set key in different_settings_to_system (keep_process_keys), so the GUI keeps 0.28 / 1 wall instead of reopening at 0.20 Standard. Earlier 3MFs of this session (mountain mid, fjord, horse frames) patched and re-sent.
- Time cuts (CLI, PLA, 1 wall): 0.28 layer -10 %; first-layer speed: no change; sparse core: little. Panel 1.6 mm thick @0.28 = set 5h07m / 127 g; 0.6 nozzle 0.30 Standard + 1.6 mm = set 3h37m / 119 g (centre 1h06m). print_test 0 on the 1.6 mm panels. Both 3MF sets sent.
- Left: owner OK on text, says whether he has a 0.6 nozzle; real print of the centre panel; dot bridges are 1.2 mm (check they survive).

## 2026-12-21 (cloud) - Ramadan dial calendar: Mecca A3 (opt8)
- Owner: "improve" A2. opt8: light arcade behind so the black Kaaba stands out, door off-centre like the real one,
  gold Hizam with calligraphy blocks, Hijr Ismail + Maqam Ibrahim (gold) on the Mataf, Abraj al-Bait with podium, windows, big gold clock.
- Print test 0 problems; CLI PLA whole set 1h57m, 73.4 g. opt5/opt7 kept. Left: owner OK, Studio time, test print.

## 2026-12-21 (cloud) - Ramadan dial calendar: Mecca from the owner's GPT picture, date in the clock (opt9)
- Traced the owner's GPT picture (private ref/) into opt9; generator WIN_UP mode (windows at the top of the wheel) + LAYOUT_OVERRIDE (AXLE_Y 106).
  Number in the clock face, moon in a medallion under it; reference-photo moons; finger notches.
- Print test 0 problems; CLI PLA whole set 2h08m, 75.7 g. Sent as mecca_gpt_clock.3mf.

## 2026-12-21 (cloud) - Ramadan dial calendar: final set 1 / 3 / 4 / Mecca (opt8)
- Owner sent a moon-phase photo as the reference: moons are now white lit parts on a black sky band (no outline ring),
  night 1 thin crescent lit on the right, full mid-month, night 30 thin crescent lit on the left.
- Finger notches on every opt design at axle height (wheel shows ~6 mm each side; before it stuck out < 1 mm).
- Print test 0 problems on all. CLI PLA whole set: 1 = 1h59m, 3 = 1h57m, 4 = 2h12m, Mecca = 2h04m.
- Owner wants ONE file per design and no extra files (sent: 1_qaws, 3_sama_nakheel, 4_mashrabiya, mecca + one preview).

## 2026-12-21 (cloud) - Ramadan dial calendar: night 1 moon is now a crescent
- Owner saw in the slicer that night 1's moon printed fully black (the crescent was ~0.3 mm and vanished).
  moon_dark(): night 1 = crescent with >= 1.0 mm lit inside a 0.6 mm outline ring, growing evenly to full mid-month, night 30 mirrored.
- Rebuilt opt1/3/4/5/8 (private). Wheel print test 0 problems.

## 2026-12-21 (cloud) - Ramadan dial calendar: Mecca A2 (opt7)
- Owner: clearer Kaaba + Mataf (tawaf court) + clock tower behind. New opt7 (opt5 kept): Kaaba in perspective with gold Hizam,
  door = date windows; Mataf ellipse with ring lines and pilgrim dots; clock tower centred behind; arcade + minarets.
- Print test 0 problems; CLI PLA whole set 1h56m, 73.5 g. Left: owner feedback, Studio time, test print.

## 2026-12-21 (cloud) - Ramadan dial calendar: Mecca A (opt5) CAD
- Owner chose A (cusped arch + clock tower). Built with --fast (k=0.85): one 3MF with plate, wheel, pin, base (private cad/out/ramadan/dial/out/opt5).
- Print test: 0 problems. CLI PLA whole set 1h54m, 74 g.
- Left: owner's Bambu Studio time and a test print.

## 2026-12-21 (cloud) - Ramadan dial calendar: Mecca concepts (A/B)
- Owner asked for the same dial idea themed on Mecca. Two flat concepts (private, cad/out/ramadan/dial/designs.py opt5/opt6):
  A = cusped arch, sky + clock tower, Haram arcade, Kaaba with its door framing the windows (~121x195 at k=0.85);
  B = plate outline is the skyline (clock tower + 4 minarets), dot pattern, Kaaba (~114x229).
- Left: owner picks A or B, then CAD + print test + time (target ~2 h, same wheel/pin/base).

## 2026-12-21 (cloud) - Ramadan dial calendar: cut to about 2 h (private)
- Owner's GUI showed all three over 3 h; target about 2 h. Breakdown (gcode_time): half the time in layers 1-2, wheel 50 min, base 21 min.
- Changes (`--fast`): wheel cut through between 6 spokes inside the number/moon ring (hidden); base 70 x 44 x 11, slot 8; layout scaled 0.85 (`--k`, mechanism unscaled: digits 8.5 mm, plate about 121 x 196 mm); 3MF carries first layer 80/150 mm/s + accel 2000 and 3 top layers; opt4 lattice pitch 14.
- Bug found and fixed: `cyl()` default y was bound to the old axle at import, so a scaled layout put post/pin off the wheel axis. Fit re-checked (0 clash, click overlap as before, bayonet OK); print test 0 for all parts.
- CLI whole set: opt1 1h59m / 74 g, opt3 1h57m, opt4 2h12m. Faster first layer not yet tried on the printer. Left: owner's GUI time + test print.

## 2026-12-21 (cloud) - Ramadan dial calendar: one file per design (private)
- Owner: too many files. Generator now writes ONE 3MF per design (`out/<shape>/ramadan_dial_<shape>.3mf`): plate left, wheel top right, base + pin bottom right, prime tower between; old split files removed. Base (90 x 48 x 13 slot stand) is in every file.
- CLI PLA, whole set in one print: opt1 2h53m / 109 g, opt3 2h50m, opt4 3h27m. Left: owner's GUI time + test print.

Entry format: `## 2026-12-21 (cloud) — letter hearts without TPU (2-colour PLA)
- Owner: drop the clear TPU, body one colour + letter/hearts another; uploaded the filament sheet (installed as cad/config/filament_prices.xlsx, git-ignored).
- New `cad/coaster/letters_pla.py`: reads heart35_*.3mf, keeps the outer TPU skin as the full heart, moves letter + small hearts onto the face (0-0.6 mm, face down). 4-slot PLA template kept (CLI crashes on 2). `heart35_AZ_pla.3mf`: print_test 0 problems.
- Chosen colours: black PLA+ body + Silk Gold letter (alternatives shown: white + red, pink + white). CLI 1h35m / 40 g / 0.34 JOD for 26 (TPU version: CLI 1h51m, GUI ~3h20m). Not printed.

## 2026-12-21 (cloud) - Ramadan dial calendar: designs 1, 3, 4 in CAD + times (private)
- Owner picked options 1, 3, 4. New private `cad/out/ramadan/dial/designs.py` (outlines + inlays); generator `--shape opt1|opt3|opt4` makes a 3-colour plate (base + metal + light inlay in the first 2 layers). Owner has both scripts.
- Print test 0 problems for all three (fixed a point-touch between column stars and diamonds in opt1).
- CLI PLA, plate file = plate + pin + base, all on the left nozzle: opt1 1h59m, opt3 1h55m, opt4 2h29m; wheel 54m. Layers 1-2 take about half of the plate time (fine inlay + slow first layer). Faster first layer (80/160 mm/s, accel 2000) gave opt1 1h44m in the CLI, not tested on the printer.
- Left: owner's GUI times and a test print; decide on the faster first layer after a test.

## 2026-12-21 (cloud) - Ramadan dial calendar: 4 design options
- Owner: colours not fixed, design matters; give options that suit us. Sent 4 flat concepts (chat only), stock colours: 1 cusped arch like his picture (PLA+ red / white / Silk Bronze), 2 onion arch with star column + text band (black / white / Silk Copper), 3 sky with crescent and palms over a dot pattern (Walnut / white / Silk Silver), 4 printed mashrabiya lattice + text cartouche (black / white / Silk Bronze). All keep the windows in an 8-point star; same wheel/pin/base.
- Recommended 1 as the main product, 3 as the second. Left: owner's pick, then CAD.

## 2026-12-21 (cloud) - Ramadan dial calendar: new look concept (maroon / cream / gold)
- Owner sent a lamp picture (maroon arch with star column + dot pattern, wavy cream side with palm and "رمضان مبارك", gold scalloped rim) and asked to change the dial's look.
- Sent a flat concept (chat only, scratch script): cusped arch 142 x 230 mm, gold rim + dotted line, maroon side with dots and star column, the windows inside a big 8-point star, cream side with text + palm; wheel cream with maroon numbers. Same wheel/pin/base.
- Not taken from the picture: the cut-out lattice back panel and the light (the wheel sits behind the plate). Left: owner's yes + which PLA colours he has, then CAD.

## 2026-12-20 (cloud) — flag hearts (Jordan / Palestine / Syria) with a cord tube
- From the owner's picture. New `cad/flag_heart/flag_heart.py`: heart 40 x 40.5 (with tube) x 3 mm, flag in the first 1.0 mm (face down, mirrored), body + tube in the top-stripe colour (black / black / green), 4 PLA slots black-white-green-red.
- Loop: owner chose option B = tube on top, cord runs left-right (face always forward); tube 10 long, OD 6, teardrop hole 2.8 (no support), flat on the bed.
- print_test 0 problems (note: thin bits at z 1.8). CLI PLA, tower x160 y230: 3 on a plate 1h21m / 26.2 g; one alone 27 min / 5.4 g. Files in `cad/print_files/flag_heart/`. Not printed.
- Star check in the sliced G-code: with 2 walls the stars printed as hollow outlines with gaps. Files now carry wall_loops = 1 (marked changed): stars fill solid from layer 2, small gaps only in layer 1; 3 on a plate 1h11m / 17 g. Tips round off ~0.2 mm (nozzle).
- Owner: 3 mm not needed -> heart 2 mm (flag 1.0 + body 1.0); tube kept OD 6 / hole 2.8 (sticks out 4 mm at the back). print_test 0 problems; 3 on a plate 1h09m / 15.9 g (time is mostly the colour swaps in the 5 face layers).
- Owner: flag layer 0.6 mm (3 layers). Found: bambu_slice CLI ignores the 3MF's wall_loops (uses its own process) -> earlier 1h11m / 1h09m were 2-wall numbers. With --set wall_loops=1: stars solid in layers 2-3; 3 on a plate 1h03m / 15.1 g, one heart 19 min / 4.1 g. Studio GUI reads wall_loops=1 from the file. Not printed.
- Owner: 10 of each on one plate. `flag_heart.py --count 10` -> `flag_hearts_30.3mf` (5 per row, 2 rows per flag, x 15-239 y 27-297, tower x285 y150). print_test 0 problems. CLI (wall_loops 1): 3h05m / 76.5 g = ~6 min per heart (single heart 19 min). First CLI run gave a bogus 11619 h; re-run fine.
- Owner: one plate per country instead. `--count 10` now also writes `flag_hearts_<flag>_10.3mf` (5 x 2, tower x285 y150). print_test 0 each. CLI (1 wall): Jordan 58 min / 24.6 g, Palestine 55 min / 24.5 g, Syria 1h03m / 25.6 g. Not printed.

## 2026-12-20 (cloud) — slim strap fixed in the repo; round-profile options
- Owner: keep the slim strap + sliding loop as the fixed design. Added `cad/bracelet/tpu_strap.py` (own parametric code) and `cad/print_files/bracelet/` (test 1+1 and 20+20 plate, H2D-ready) with README.
- Owner asked for a cylindrical variant: sent 3 cross-sections (D half-round 8x3, near-round d5.5, flat with rounded edges 8x2.2). Waiting for the pick. Note: holes d3.5 in a round cord need wider pads.

## 2026-12-20 (cloud) — sliding keeper loop
- Owner's GUI: 20 straps = 2h58m / 63.1 g (cost 2.46 in his GUI), so the CLI time matched for this TPU job.
- Owner wanted the keeper movable and holding BOTH strap layers: fixed keeper removed; separate TPU loop, opening 8.9 x 3.8 (2 x 1.6 + 0.6), walls 1.2, 4 mm long, rounded, printed flat. Slides on from the hole end.
- Files (scratch): strap_ring_test_H2D.3mf (1 strap + 1 loop, CLI 10 min / 3.2 g), straps_rings_x20_H2D.3mf (20 + 20, CLI 2h53m / 63.1 g). Print test 0 problems. Not printed.

## 2026-12-20 (cloud) — heart35_AZ print time
- CLI slice of `heart35_AZ.3mf` (26 hearts): TPU 95A HF nozzle 2 + 3 PETG Translucent nozzle 1, tower x160 y230: 1h51m / 40.6 g (TPU 35.9 g). With the ~1.8x GUI factor seen on the heart65 -> expect ~3h20m in Studio (~8 min per heart). Not printed. Price sheet missing in this session.

## 2026-12-20 (cloud) — 20 slim straps on one plate
- 20 plain slim TPU straps (199 x 13.3) in one column on the H2D plate (x=175, y 14..306, step 15.4), TPU on nozzle 2. CLI 2h53m / 63.2 g (0.2 layer, 2 walls, 15%) -> expect ~4.5-5 h in the GUI. Single strap was 11 min CLI (x20 = 3h40), so the full plate saves ~45 min. Not printed.

## 2026-12-20 (cloud) — 6 pet charms in 3D
- Owner marked star/moon/crown tops as wrong (ring removal blunted them): rebuilt pointed tips (star, crown) and a spline bridge for the moon arc; tapered neck for pointed tips.
- Owner picked: fish, paw, bone, butterfly, crown, bow. Scratch shapes16/charm16.py `python charm16.py NAME [list]` -> pet_<shape>.3mf (32 mm, purple + gold PLA, name purple, rounded loop 10 x 3.6 for the 8 x 1.6 strap). Name placed by grid search; small names thickened 0.15 mm (bow 3.0 mm, paw 3.6 mm caps).
- Print test: only the known touching-parts "not watertight" + loop roof bridge note. CLI 14-16 min / 4.1-4.7 g each. Not printed yet.

## 2026-12-20 (cloud) — 16 pet charm shapes from the owner's pictures
- Web research on pet tags (flush inlaid text face-down, QR/phone on back, PETG over PLA, slide-on vs hanging, $4-15 on Etsy) told to the owner.
- Owner sent 2 pictures with 16 pastel shapes (cat, heart, star, fish, paw, moon, flower, cloud, bone, butterfly, crown, bow, bell, strawberry, planet, shield). Traced silhouettes (scratch shapes16/: trace16.py, dering16.py removes the picture's hang ring by a local opening, preview16.py), scaled to 32 mm, gold inset + name, our rounded loop on top. Flat preview only, no 3D yet. Weak: paw / moon / bow (name only 2.2-2.5 mm).
- Left: owner picks shapes; then 3D + print test per shape.

## 2026-12-20 (cloud) — pet charm with loose rounded loop
- Owner: charm back to 30 mm, for pets, must move freely on the strap, name and shape changeable.
- Scratch charm.py: `python charm.py SHAPE_INDEX "TEXT" [width] [out]` (shapes from the owner's PLACAS file, index 5 = cat face; mesh not in git). Loop = rounded stadium, opening 10 x 3.6 for the 8 x 1.6 strap (1 mm play each side), walls 1.4, flat on the bed. Purple + gold PLA, text purple. CLI 16 min / 4.8 g, no slicer warnings (print_test "not watertight" = touching parts, known).
- Left: first real print of slim strap + charm.

## 2026-12-20 (cloud) — slim plain TPU strap for selling
- Owner has the designer's permission to modify and sell the TPU strap. Wants it thinner and narrower, plain (no text).
- Rebuilt clean: 8 mm wide x 1.6 mm thick x 199 long, same 7 holes d3.5 and stud (neck d3, head d4), buckle slot 2.2 x 9, keeper opening 8.9 x 2.2. Single TPU, CLI 12 min / 3.3 g, print test 0 problems (scratch slim.py / slim_plain.py, mesh not in git).
- Owner: the buckle slot frame is not needed -> removed (strap 199 x 8, only holes + keeper + stud). CLI 11 min / 3.2 g, 0 problems.
- Left: untested print.

## 2026-12-19 (cloud) — cat charm 40 mm
- Owner scaled the charm in Bambu Studio (133% XY, 80% Z): that would make the loop opening ~14.5 x 2.1 mm (strap 10 x 2) -> too tight. Made a 40 mm wide version with the loop kept at 10.9 x 2.6 (WIDTH=40 in scratch cat_tag.py). CLI 18 min / 6.2 g, no slicer warnings.
- Rule: never scale a part with a fitted loop/slot in the slicer; regenerate it.

## YYYY-MM-DD (cloud|laptop) — title` then 2-5 bullets: what was done, results, what is left.

## 2026-12-19 (cloud) - Simple calendar: one white layer behind the numbers (owner's call)
- Owner wants one white diffuser layer instead of two (brighter). Private generator option `num_white` (default 2 unchanged; middle set = 1); the face rim and the box posts follow the thinner plate. Fit checks pass, print test same as before.
- CLI: number plate about 7 min faster and lighter; new full + test 3MFs sent.
- Left: owner prints the test piece (slide, click A/B, light, door hides number).

## 2026-12-19 (cloud) - 3MF settings fix confirmed; number-plate inlay idea tested
- Owner reopened the fixed 3MF: Studio now shows "* 0.20mm Standard" with layer 0.28 (listed keys are kept). Same fix added to the shared `cad/threemf.py` (`mark_changed`); note in `PRINTING_NOTES.md`. Plaque generator still runs.
- Owner asked for one-layer number plate (navy with white digits inlaid). Prototype sliced: same time at 4 layers, slower at the full 5 layers (colour swap every layer), so the current dark front + white back stays.
- Left: owner sets PETG Basic for gold/white if those spools are not translucent, prints the test piece.

## 2026-12-19 (cloud) - Simple calendar: GUI opened the 3MF at 0.20 mm layers
- Owner's Bambu Studio screenshot: the middle set opened with the system "0.20mm Standard" process (layer 0.2, default first layer), not the 0.28 / faster first layer written in project_settings, and slots 2-3 as "PETG Translucent". GUI time was much longer than the CLI estimate at 0.28.
- CLI at 0.2 / default came close to the GUI on the navy plates; the two-colour plates were slower in the GUI (translucent preset).
- Likely cause (unverified): Studio rebuilds the process from the system preset and only keeps keys named in `different_settings_to_system`. Private generator now lists every process key it changes there; new 3MFs sent. If the owner confirms it opens at 0.28, apply the same to `cad/threemf.py` (it also changes tower / skirt / brim keys without listing them).
- Left: owner reopens the new 3MF and checks layer height + time; picks PETG Basic for gold/white if those spools are not translucent.

## 2026-12-19 (cloud) — cat-face charm for the TPU strap bracelet
- Owner's MakerWorld file "Placas para mascota" (DJony, Community Use licence; not in git). Chosen: cat face. Old hang ring removed without cutting the shape (hole filled), a keeper-style loop (opening 10.9 x 2.6, roof 1.2, 5 mm long) added on the head so it slides on the strap.
- Fix (owner): the loop was open underneath (copied from the strap keeper, where the strap is the floor). Now a closed frame: floor 0-1.2, opening 1.2-3.8, roof 3.8-5.0. Loop on a separate charm must always be closed. CLI 16 min / 4.8 g.
- Outside whiskers dropped (would break), whisker lines on the face kept. Text SNOW WHITE in Baloo Bhaijaan 2 ExtraBold (rounded), purple; 2 colours only (purple + gold PLA). Head 30 x 28, total 30 x 44 x 4 mm. CLI 15 min / 4.7 g, no slicer warnings (print_test 'not watertight' = touching colour parts, known).

## 2026-12-19 (cloud) — rule: anchor second-material letters on TPU
- Owner: the PETG letters on the TPU strap fell off within 2 days. Proposed anchor (base 0.4 mm wider per side, buried 0.8 mm, TPU over the rim; section drawing sent). Owner: not now, but use it on every future bracelet. Saved in CLAUDE.md and PRINTING_NOTES.md.

## 2026-12-16 (cloud) — TPU strap printed OK; v2: keeper loop + "SNOW WHITE"
- Owner: the TPU strap bracelet printed fine. Asked for a raised keeper loop (watch-strap style) for the spare tail, and the text "SNOW WHITE" instead of TALEEN ♥ U GOT THIS.
- Keeper: TPU, 5 mm long at x 165-170 of the 199 mm strap (between the text and the slot tab), pillars on the strap edges, roof 1.2 mm, opening 10.9 x 2.6 mm over a 10 x 2 strap (bridge 11 mm, no support). Tail lands under it at the 15 cm holes.
- print_test 0 problems (keeper roof = bridge note). TPU nozzle 2 + gold PETG nozzle 1, tower x160 y220; CLI 29 min / 7.9 g. Sent snow_white_strap_H2D.3mf (scratch, not in git: third-party mesh).

## 2026-11-28 (cloud) — niece's bracelet, final direction: TPU strap (owner's MakerWorld file) + gold PETG text
- Flexi link bracelet failed twice (links stuck, layers came loose). Owner refused a PLA cuff (drawn), then chose TPU after all: Aaron's "Custom TPU Name Bracelet" (Standard Digital File License, gift ok; not in git).
- Sample "Name" cut away, TALEEN ♥ U GOT THIS raised 1 mm (Noto Sans Bold, cap 6), slot 2. Strap 199 mm, 7 holes = 15.3-18.9 cm. print_test 0 problems; TPU 95A HF nozzle 2 + PETG nozzle 1, tower x160 y220 (x300 put G-code in the unprintable area); CLI 26 min / 7.7 g. File prepared via bambu_slice input.3mf + clear_tpu_settings --purge-only.
- Left: owner prints; check the PETG letters stay on when the strap bends.

## 2026-11-27 (cloud) — gift bracelet for the owner's niece (Tawjihi): TALEEN ♥ U GOT THIS
- Tried: closed TPU bangle (ID 63, 12 high, Arabic text embossed) and a TPU strap with stud + holes (drawing only). Owner then brought two MakerWorld files (FlexLink, Customizable Flexi Bracelet by 3dMayor, Standard Digital File License: gift ok, NOT for sale; files not in git).
- Chosen: Flexi Bracelet, purple PLA + gold letters, 2 letters per link (cap 4.6 mm, condensed, +0.15 mm stroke, 0.5 mm proud), 2 middle links removed for a ~15 cm wrist (flat 174.8 mm). Built with a scratch script from the owner's 3MF (4-slot PLA template; the 1-slot template fails in the CLI: "filament_extruder_variant").
- print_test: one overhang at the clasp socket roof + slicer "floating cantilever": both identical in the designer's original (prints without support). CLI 21 min / 6.3 g (GUI usually ~1.8x).
- First print: 8 links stuck; owner removed it while the plate was HOT (designer warns against this). Link clearance in the file is 0.4 mm (normal), our settings ~ designer's. Reprint same file, remove only when the plate is cold.
- Owner: male clip needs support. Its two prongs start 1.15 mm above the bed with nothing under them (= the slicer's 'floating cantilever'). v2 adds two built-in pads under the prongs only (z 0-1.0, 0.2 mm inset, one empty layer gap), slot 1; global support stays OFF (it would fuse the links). CLI 21 min / 6.4 g.
- Left: owner prints it (suggest 3-link test for letter size first); wrist size is a guess (15 cm).
## 2026-12-18 (cloud) - Simple calendar: middle size with thin box, files sent (private)
- Owner has COB strips (5 and 3 mm). Private generator got options (defaults unchanged, all default STLs identical): box depth, faster first layer written into the 3MF, kickstand height, LED guide grooves (cost ~11 min of top-layer work, so left off).
- New private set `cad/out/ramadan_simple/middle_thin/` (+ `middle_thin.json`): middle size, 16 mm box, closed back, kickstand raised so the top-row LED strip clears its pad. Fit checks pass; print test per plate = same known kickstand flag only.
- CLI with the faster first layer: full set about 4h46m, test piece 52 min. Sent: full 3MF, test 3MF, LED placement picture.
- Left: owner prints the test piece (slide, click, light at 16 mm, door hides number), GUI time, then the full set.

## 2026-12-18 (cloud) - Simple calendar: shallow box drawing + sales teaser video (private)
- Drawing sent: middle size with a shallower box, closed back vs open-frame back. The open frame saved only minutes (extra perimeters around the holes), so my pick is the closed back. Private generator NOT changed yet.
- Made a 25 s square teaser video (rendered from the real meshes: doors opening, lit numbers, close-up, end card) for the owner to show family. Private (`cad/out/ramadan_simple/`).
- Left: owner's OK to update the files (middle size, shallow box, closed back) and which LED the owner has (owner said "5 mm and 3 mm": strip width or round LEDs, to confirm).

## 2026-12-18 (cloud) - Simple calendar: ways to cut print time (private study)
- Owner rejected stickers / swivel covers, liked "one flexible TPU band per row" instead of 30 doors, then asked how to cut the time overall.
- Sliced (CLI, private): faster first-layer/hidden-top settings and a shallower box both cut real time; the box back sheet is now about half of the box plate. Numbers in the chat only.
- Ideas still estimates only: open-frame box back (light halo on the wall), TPU row bands, 0.6 nozzle for the box plate.
- Left: owner picks which levers to apply; perspective drawing before any CAD change.

## 2026-12-18 (cloud) - AI CAD head-to-head test (Nemotron vs Claude)
- Owner heard NVIDIA Nemotron may be a stronger CAD designer. Search found no Nemotron CAD model (only Nemotron 3 Ultra on a 3D-code board, and NVIDIA's open CAD kernel, Oct 2026, which is not AI).
- Agreed test: same prompt for both (`cad/ai_test/prompt.md`, a support-free phone stand). Claude's answer `cad/ai_test/claude.py`: print test clean after 3 fixes found by the test (V underside tip floating, overlapping cutters, rounding slivers); CLI 1h36m, 67 g PLA.
- Left: owner pastes the prompt into build.nvidia.com (Nemotron 3 Ultra) and sends back the script; then run it through print_test and compare.

## 2026-12-17 (cloud) - Ramadan dial calendar: switched to PLA (private)
- Owner has no gold PETG: everything in PLA. 3MFs now use the PLA template, all slots Bambu PLA Basic, 0.2 + 0.28 layers, 10 % infill, tower on, left nozzle.
- The snap pin would strain PLA too much: replaced by a quarter-turn bayonet pin (two lugs, keyways down to an undercut ring, wing head). Fit checked (inserted, turned, held by the ledge); print test clean.
- CLI in PLA: lantern plate file 1h25m, crescent 1h30m, wheel 54m. Left: owner's GUI time + test print; landmark shapes wait for the owner's answers.

## 2026-12-17 (cloud) - Ramadan dial calendar: 3MF settings fixed after owner's Studio screenshot
- Owner's Studio showed slots 2-4 as PETG Translucent (template default), 0.2 layers and a purge warning. The private generator now writes the 3MF ready to print:
  all slots PETG Basic, 0.2 first layer + 0.28 layers (inlay = 2 layers), 10 % infill, prime tower at 265/220, all colours on the left nozzle (AMS).
- Explained: the plate prints face down, so Studio shows the back; the gold/colours are only in layers 1-2.
- CLI with left nozzle only: lantern plate file 1h34m, wheel 58m. Left: owner's GUI time.

## 2026-12-17 (cloud) - Simple calendar middle size: does everything print clearly (private) + print_test fix
- Owner asked if everything comes out clear at the middle size. Measured the visible details (numbers, gold text, door moons): the thin strokes are about 1 mm (2+ nozzle lines); the slide, click and tracks keep the full-size dimensions. Print test per plate: same result as the full size.
- `print_test.py`: a layer cut exactly on a flat step of the model (here the kickstand pocket at z 4.9 with 0.28 layers) gave a broken section and a false "floating island" over the whole box. Samples now step 0.002 mm off such levels.
- Left: owner's go for the middle-size files (full set + a test piece at the same size).

## 2026-12-17 (cloud) - Ramadan dial calendar: Mecca / Prophet's Mosque / Al-Aqsa concepts
- Owner asked for three landmark shapes on the same wheel/pin/base. Sent a flat concept (chat only): Mecca (haram arcade, 2 minarets, clock tower, Kaaba drawn round the windows), Prophet's Mosque (dome on a drum, 2 minarets), Al-Aqsa (Dome of the Rock, gold dome). All 134 mm wide; heights about 303 / 278 / 258 mm.
- Left: owner's marks and choices (Mecca height, green dome = 3rd colour, which Aqsa building), then CAD.

## 2026-12-17 (cloud) - Simpler Ramadan calendar: how small can it go (private)
- Owner asked the current size and how far the parked simple calendar can shrink. Sliced 3 smaller sizes and sent a to-scale picture (private, `cad/out/ramadan_simple/`).
- Private generator: the handle, door moon and digits now scale with the window size (default output unchanged, all STLs identical).
- On the smallest size the box plate is the biggest item: mostly the back sheet, the walls and the small posts. A shallower box would need a COB LED strip (not tested).
- Left: owner's decision (bring it back at a smaller size, or stay with the other calendars).

## 2026-12-17 (cloud) - Ramadan dial calendar: crescent shape v1 (private)
- A true crescent would show the 144 mm wheel through its gap, so the crescent plate = round-top tablet that hides the wheel (sides stick out 5 mm) + crescent and star crown, one piece, hanging hole in the crescent. Default text "رمضان مبارك".
- Same wheel, pin and table base. Generator: `--shape hilal`, output per shape in `out/<shape>/`. Print test clean, fit checks pass.
- CLI (re-checked with the tower fix, tower really on): lantern plate file 1h33m, crescent plate file 1h37m, wheel 58m. Left: owner's look check, GUI time, test print.

## 2026-12-17 (cloud) - Where the print time goes + slicer tower bug fixed
- Owner asked where the time of the parked simple calendar goes. New `cad/gcode_time.py` (time by feature / object / height of a sliced 3MF, within 1-2 % of the CLI total). Result: about 70 % is thin solid flat plates, colour swaps only minutes; details in the chat.
- Found and fixed in `bambu_slice.py`: with the same filament preset in every slot the CLI silently dropped the prime tower, so such multi-colour estimates had no tower. Notes in `PRINTING_NOTES.md`.
- Private generator: number-plate tower moved to x 250 / y 258 (the copy sent earlier has x 286 and may need dragging in Studio).
- Left: owner's decision; for the same breakdown on the moon calendar, ask the owner for `moon_calendar.py`.

## 2026-12-17 (cloud) - Ramadan dial calendar: table base (private)
- Owner wanted a small table base. Added it to the private generator: 90 x 48 x 13 mm block, 10 mm slot leaning 10 degrees back, 0.35 clearance, no screws.
- Print test clean. CLI: base alone 23 min; the plate 3MF now holds plate + pin + base: 1h33m. Wheel file unchanged (57 min).
- Left: owner checks GUI time and prints; then the crescent shape.

## 2026-12-17 (cloud) - Ramadan dial calendar: lantern v1 CAD (private)
- Owner chose lantern + crescent shapes, Arabic digits, no name. Built the lantern v1 (private, git-ignored `cad/out/ramadan/dial/`, owner has the script + 3MFs).
- Plate printed face down (2-colour inlay in the first layers), rear wheel with numbers + moon phases, 30-step click detent, printed snap pin. Fit checks + print test clean.
- Fast version (--fast): CLI time about 1h12m plate + 57m wheel, PETG. GUI time not checked yet.
- Left: owner checks GUI time / prints, then the crescent shape (same wheel and pin).

## 2026-12-17 (cloud) - Simpler Ramadan calendar parked (owner: print time too long)
- Owner saw the full-set print time and decided to stay with the moon calendar. The simple calendar is parked: files stay private in `cad/out/ramadan_simple/` (owner has copies); do not develop it further unless the owner asks.
- Left (moon calendar): owner picks the moon size, prints the v2 test plates, then the base is designed for time. Its private files are not in this container: ask the owner for `moon_calendar.py`. Prototype + photos needed by about 7 Jan.

## 2026-12-17 (cloud) - Simpler Ramadan calendar: full design + test piece built (private files)
- Owner asked for the full design in one file and a test piece in another (no separate approval round for the test first).
- Built a private generator in git-ignored `cad/out/ramadan_simple/`: one 4-plate 3MF for the full set and a 1-plate 3MF for a 2-window test piece (two click strengths). Doors got 2 navy back layers so the lit number cannot show through.
- Checks: layout/kinematic checks pass, `print_test` 0 problems (only the known kickstand module bridge), no supports needed (supports would fill the nut slots), the 4-plate 3MF slices in the CLI without warnings. Files and renders sent in the chat only.
- Left: owner prints the test piece first (slide, click A vs B, light, door opacity), Studio GUI time, price sheet for the cost, then the full set.

## 2026-12-17 (cloud) - Third Ramadan calendar: thin plate + date wheel (concept)
- Owner idea: thin plate, window low on the front, wheel behind with the day numbers. Owner: no child's name; sell on plate shape + optional text.
- Sent a flat concept sheet (chat only): 4 shapes (lantern, mosque, crescent, arch) with swappable text, number window + moon-phase window on one wheel, detent click, snap pin.
- Left: owner picks shapes/texts and digit style, then CAD + print test + slicing.

## 2026-12-17 (cloud) - Second, simpler Ramadan calendar: concept (private)
- Owner wants a second, simpler calendar next to the moon one: plaque on a closed lit box, 30 covered day numbers, open one a day.
- Owner chose: the cover slides inside the plaque; show the day number only. Asked me to propose how.
- Proposed: a thin door per day sliding sideways in a hidden track behind the solid face (sideways so it does not drop by gravity), a small handle that stays visible and stops it at both ends, cut-out numbers in a dark plate with a white sheet behind it to spread the light, every part one colour (no prime tower), the existing removable kickstand. About 25 x 20 cm. Concept sketch sent in the chat only (not in git).
- Left: owner's yes, then a 2-window test piece to check the slide, then the full CAD in a git-ignored folder.

## 2026-12-18 (cloud) - Ramadan calendar: printed screw test piece (private)
- Owner prefers printed screws over metal ones. Made a small test piece (column with a printed thread, floor coupon, coarse-thread screw); fit check, print test and slicing are clean.
- Left: owner prints it and reports; if it holds, the base columns switch to the printed thread.

## 2026-12-18 (cloud) - Ramadan calendar: base box and floor CAD (private)
- Designed the base box and the floor in the private CAD; fit checks clean, print test clean apart from small bridges; sliced as three colour plates.
- Left: owner decides how the name and decorations go on the front; then final print files. Needs 4 M3 x 10 countersunk self-tapping screws.

## 2026-12-18 (cloud) - Ramadan calendar: preview video for feedback (private)
- Made a short render video from the private design for the owner to show close people (file not in git).
- Left: owner collects feedback; base box and floor still to design.

## 2026-12-18 (cloud) - Ramadan calendar: size chosen, plates per unit (private)
- Owner chose a size option and asked how many plates a unit needs. Grouped the parts by colour on plates and sliced them with the Bambu CLI (numbers in the chat only).
- Regenerated the private moon print files for the chosen size; fit checks and print test are clean (the inner dome needs the supports set in the file).
- Left: owner prints the test piece and the moon parts; design the base box and floor (base and floor plate times are still from rough blocks).

## 2026-12-16 (cloud) - Ramadan calendar: total print time per unit (private)
- Owner asked for the total print time. Sliced every part with the Bambu CLI; the base box and floor are not designed yet, so they were sliced as rough blocks.
- Numbers and the two size options are in the chat only (private). Left: owner picks the size options, then design the base for time.

## 2026-12-16 (cloud) - Ramadan calendar: bigger date window + first moon CAD (private)
- Owner approved the bigger date window and asked to start the moon. Both are in the private CAD (`cad/out/ramadan/`, git-ignored).
- New private parts with fit checks, print test and Bambu CLI time estimates. Refreshed test plates (v2) with the new date window.
- Sent the owner a render sheet: how it goes together, print orientation, and a smaller-moon option that prints faster.
- Left: owner picks the moon size, then moon print files; base box and lamp parts still to design; owner prints the test plates.

## 2026-12-16 (cloud) - Ramadan calendar: updated full render (private)
- Owner asked for a render before more CAD. They also confirmed: no Eid money drawer (so no drawer lock or key either).
- Sent a private render of the whole piece, updated to the CAD. The drawer is removed, so the base is 19 mm lower (80 -> 61 mm).
  It also shows the moon phases day by day, by day and at night. Not in git.
- Owner: the dark part must be curved so the moon shows phases. It is a half sphere, and the render shows the curved edge.
- Left: owner's OK on the look, then CAD for the moon; owner prints the test plates.

## 2026-12-16 (cloud) - Ramadan calendar: first mechanism test piece (private)
- Owner said yes; built the parametric CAD and the first test piece (button mechanism + number drum). Private: `cad/out/ramadan/` is git-ignored.
  The owner has copies of the script (`moon_calendar.py`) and both 3MF plates: ask them for the script before continuing in a new session.
- Checks: kinematics simulation passes, no part clashes, print test OK (only tiny bridged spots at the number tops).
- Sliced with the CLI (PETG, 0.28, no supports): 2 one-colour plates, about 50 min each, about 48 g in total.
- Left: owner prints both plates and sends a video of 10 presses + day/dark photos of the window; then the full version.

## 2026-12-16 (cloud) - Ramadan calendar: one filament, faster settings (private)
- Owner: no glow filament; save print time with thick layers and lighter parts, all in AD-PETG (what they stock most).
- Sent a private render of a one-colour lit-number variant (light through thin areas, nothing else added). Not in git.
- Owner then asked for fully cut-out numbers: sent a private render (cut-out on a dark drum, small fixed white plate behind; only the digits 5 and 9 have closed loops and need thin bridges).
- Left: owner's yes, then CAD in a private folder (button mechanism test piece first), print test, slicing at 0.28.

## 2026-12-16 (cloud) - Petra relief: owner "still doesn't feel real" -> 3 options shown, owner chose 1 (as is)
- Diagnosis: one flat colour reads as plastic; the rock frame is smooth with straight sharp edges; the Treasury is a little soft.
- New experimental `cad/petra/petra_realism.py` (relief pipeline + Treasury zone 3 mm deeper, rock lifted >= 24.2 mm, chipped/worn edges, optional sandstone strata) and `cad/petra/layer_colours_3mf.py` (colour changes by print height via custom_gcode_per_layer.xml; plate filament_maps must list every slot).
- Colours by height: dark brown < 12.5 mm < beige (Treasury) < 22.6 mm < terracotta (rock, band, hooks); only 2 swaps (layers 45 and 82), dark L nozzle, beige + terracotta R nozzle. Swaps cost ~0 min in the CLI estimate (tower off, purge not counted).
- CLI PLA 0.28 + lightning + 4 top: option 1 current 5h33m / 187 g; option 2 three colours, smooth rock 5h47m / 185 g; option 3 + half strata 6h20m / 189 g. Texture costs time (full strata 6h51m, strata + pits + cracks 7h19m: many small islands per layer).
- Owner chose **1** = the current relief as it is (one colour, `petra_relief.py` defaults, the 3MF already sent: 0.28, lightning 10 %, 4 top, 5h33m / 187 g, print_test 0 problems). Options 2/3 stay parked in `petra_realism.py` / `layer_colours_3mf.py`.
- Left: first print (hook strength, look), owner's photo; cost needs the price sheet (`3D_ZONE_TECH_Filament.xlsx`).

## 2026-12-16 (cloud) - Petra key holder from the generated Treasury: relief, no rail, hooks out of the stone
- Owner accepted the generated Treasury (#2) and said no rail ("ما في داعي مسطرة"): the 5 hooks come straight out of the stone.
- New `cad/petra/depthmap.py` (vectorised z-buffer, 4.6 M faces in seconds) and `cad/petra/petra_relief.py <slab.glb> <out>`: front heightmap at 0.3 mm -> face-up relief, no undercuts/supports. Depth: rock frame front = 24 mm, niche depth x0.49, rock sticking out x0.4, floor 3 mm. The generated slab's last 3.5 mm (base-plate lip + groove) are cut off. Under it a 36 mm stone band with synthetic sandstone strata, 5 J hooks (`hook_profile`, pitch 36, root 8 mm in the stone), 2 keyholes HIGH in the side frames (y 148, x 21/178, the piece hangs below the screws).
- Result 199 x 216 x 42 mm (hooks), one watertight body, 0.96 M faces. print_test 0 problems (only thin-terrace notes). CLI PLA 0.28: grid 10% 6h13m / 273 g; lightning infill + 4 top layers 5h33m / 187 g (chosen); frame 20 mm instead of 24 saves only 17 min (not worth the flatter look).
- Generated mesh, picture and the 3MF stay out of git. Left: owner's yes on the look, then the first print (hooks untested).

## 2026-12-16 (cloud) - Ramadan calendar: owner OK on the renders with changes (private)
- Owner said OK, dropped one optional feature and asked for lit day numbers. Sent a private render of the lit-number variant (numbers lit with the light on, still glowing after it is off).
- Left: owner's yes on that variant -> CAD (run cad/setup.sh first) -> mechanism test print first.

## 2026-12-16 (cloud) - Ramadan calendar: 3D concept renders sent (private, not in git)
- Owner let me choose the input option and asked for the perspective drawing. Made a throwaway three.js concept model (scratchpad only, not in git) and sent 4 renders (night lit, day, inside view with labels, Eid) with first sizes.
- Found while drawing: the date window only reads from an angle if the number ring sits about 1-2 mm behind the front wall; sizes changed for that.
- Left: owner's yes or marks on the renders -> CAD (run cad/setup.sh first) -> print the mechanism alone first -> slice the sphere both ways.

## 2026-12-16 (cloud) - Ramadan calendar: date input options on the private page
- Owner asked for a mechanical way to advance the date (one action a day, the moon follows). Updated the private concept page (claude.ai artifact, NOT in git): two input options, animated, each with a top view of its mechanism; my pick is marked there.
- Checked on the drawings that the moon turns the right way for Jordan (waxing lit on the right) and that the date numbers stay readable.
- Left: owner picks the input option + upgrades -> 3D perspective drawing -> owner's yes -> CAD -> mechanism test print first.

## 2026-12-16 (cloud) - Ramadan calendar: owner picked one idea, development page sent (private)
- Owner chose one of the ideas and asked for development ideas. Sent a second private concept page (claude.ai artifact, NOT in git): 8 upgrades the owner can switch on/off on the drawing, 7 marked for the first version, 1 for later.
- Plan reuses the owner's proven USB LED (round D50 board, warm + white, switch) for the lit version.
- Left: owner sends the chosen set (Copy button on the page) -> 3D perspective drawing -> owner's yes -> CAD -> small mechanism test print first; prototype + photos by about 7 Jan.

## 2026-12-16 (cloud) - Ramadan calendar: ideas for the owner (no CAD yet)
- Owner asked for creative Ramadan calendar ideas (the day changes daily, lit or not). Sent a private interactive concept page (claude.ai artifact, NOT in git) with 6 ideas, each in plain / glow / LED; details and my pick stay there, not in this public repo.
- Ramadan 1448 starts about 8 Feb 2027 (astronomical estimate): prototype and photos are needed by about 7 Jan to sell in time.
- Left: owner picks 1-2 ideas -> perspective drawing -> owner's yes -> CAD -> first print + slicing.

## 2026-12-16 (cloud) - Petra: owner says the Treasury itself is wrong (too plain) -> 3D generated from his picture
- Owner marked only "2 = the Treasury itself" (outline, plaza, base were not his complaint). The designer's model is a 5 cm souvenir: blocky, no statues/capitals; scaling it up shows that.
- Tried the connected image-to-3D services on the owner's picture (picture and outputs NOT in git): Hunyuan3D-2 (`/shape_generation`, octree 512, 50 steps, own alpha mask of the slab without rail/keys, rembg off) gives a recognisable Treasury with round columns, capitals, statues, urn, lintel and rock frame (seed 77 best; 4.6 M faces, a deep block). Facade-only crop and auto background removal were bad (left rock lost). TRELLIS output was coarser (70 k faces).
- Left: owner's yes on the generated look; then cut it to a relief (heightmap, face up), 200 mm wide, add base + rail + hooks, print test, slice.

## 2026-12-16 (cloud) - Petra key holder v4: back to the designer's proportions
- Owner: "the Treasury drawing doesn't feel right, why didn't you use the same file" -> the depth squash (x2) and the 30% stretch of v3 are REJECTED. Rule: keep the designer's Treasury exactly (uniform scale); only cut the back flat, fill the hidden voids, add the base.
- `petra_keyholder.py` defaults now = uniform x4: 200 x 182 x 66 mm deep (the plaza in front sticks out 66 mm). Base 40 x 36 mm deep, rail low (centre 18 mm) so keys fit under the plaza; J hooks, rivets, keyholes as v3; writes stone/metal/one-colour STLs (all watertight).
- print_test 0 problems (one and two colours). CLI PLA 0.28 + 10%: one colour 5h07m / 247 g; bronze rail + hooks on the 2nd nozzle 6h24m / 263 g.
- Left: owner's verdict on v4 (comparison: original x4 | ours | ours with bronze) and colour choice; time is long, a smaller width would cut it.

## 2026-12-16 (cloud) - Petra key holder v3: owner felt "something is wrong with the overall look" of v2
- My diagnosis (owner could not name it): the designer's Treasury is squat (facade W/H ~0.89, the real one and the owner's picture ~0.65), the base was a plain box, and in one colour the rail and hooks disappear.
- `petra_keyholder.py` now: `--z-stretch 1.3` (taller Treasury, piece 200 x 220 as the owner first asked), base 35 mm with 45 deg bevels, J-like hooks (rounded notch, 45 deg ramp = face-up limit), writes stone + metal STLs for an optional bronze rail/hooks (2nd colour on the 2nd nozzle).
- CLI PLA 0.28 + 10%: one colour 4h27m / 196 g; two colours (tower) 5h24m / 206 g. v2 was 3h51m.
- Slicer gotcha: a 2-colour 3MF from the 4-filament template fails ("Flush volumes matrix do not match") unless bambu_slice gets 4 --filament (then prepare_3mf fixes the arrays) + --nozzle-map 1,2,1,1.
- Left: owner picks 1 / 2 / 3 (numbered comparison image). Still different from his picture: the arched, stepped rock outline vs a rectangular stone slab.

## 2026-12-15 (cloud) - Petra Treasury key holder from the owner's third-party model (petra_1.3mf, NOT in git)
- My own flat drawing (petra_flat.py) was REJECTED by the owner ("بتخزي") and removed. He brought a third-party standing Petra model (50 mm wide, designer printed it upright WITH tree supports) and has the designer's OK to edit it.
- New `cad/petra/petra_keyholder.py <model.3mf> <out>`: X/Z x4 (200 mm wide), depth x2, back cut flat at the model's Y 82, every hidden void behind the front surface filled (relief) -> prints FACE UP, no supports. Added: base band 200 x 38 x 20 mm, rail with 2 rivets, 5 hooks (peg + lip with 45 deg back), 2 keyhole slots in the back. Result 200 x 180 x 37 mm, one body, watertight.
- print_test 0 problems. CLI PLA: 0.20 = 4h27m / 176 g; 0.28 + 10% infill = 3h51m / 168 g. No price sheet in this session.
- Left: owner's OK on the look (size 200 x 180, not 220; plain base band), then first print; hook strength untested.

## 2026-12-15 (cloud) - more wall-art triptych ideas: GPT prompts
- `cad/wallart/GPT_PROMPTS.md`: base prompt with cut-out rules (bold lines, everything joined to the frame, 3 panels 1:2) + 8 scenes (Petra, Wadi Rum, Al-Aqsa, Ramadan, Arabian horses, olive grove, Aqaba, Roman theatre).
- Left: owner makes the pictures in GPT and sends them; trace each with `cutout_panels.py`. Ramadan 2027 (~8 Feb) is the nearest season.

## 2026-12-15 (cloud) - cabin triptych wall art (owner's picture, not in git): one-colour cut-out panels
- New `cad/wallart/cutout_panels.py`: line-art picture -> traced cut-out panels (thin lines thickened to 0.8 mm, islands bridged to the frame, STL per panel + flat preview). Owner chose cut-out, one colour, max size.
- 3 panels 162-164 x 315 x 2.0 mm (315 = max height on the H2D bed). print_test 0 problems on all 3.
- CLI PLA, 0.25 layer, 1 wall, no skirt/brim: 3h42m / 4h09m / 3h59m (about 70 g each, ~12 h total). 3 mm thick was 7h36m per panel. Speed settings changed nothing; wall_loops=1 saved 37 min.
- Left: owner's test print of one panel (check stiffness at 2 mm); hang on nails through the frame gaps.

## 2026-12-15 (cloud) - fjord / horse / cabin triptych 3MF (owner's file, NOT in git): print test
- 3 panels ~170 x 240 x 3 mm placed side by side (538 mm: one panel per plate). Each body connected, only 6 non-manifold edges + 4 specks < 1 mm2 on the right panel.
- Cheap repair: 2D section re-extruded 3 mm -> watertight; print_test 0 problems on all 3.
- CLI PLA 0.28 + 1 wall: left 2h12m / 46 g, centre 1h29m / 32 g, right 2h08m / 45 g (total 5h51m / 122 g). Sliced 3MFs sent to the owner.
- Max size (owner asked): XY x1.30, thickness 3 mm kept -> ~220-228 x 312 mm (diagonal gives no gain). CLI 0.28 + 1 wall: 3h11m / 2h08m / 3h03m = 8h22m / 202 g; print_test 0 problems.
- Left: real print; mountain set still waits for the owner's first panel test.

## 2026-12-15 (cloud) - mountain line-art wall triptych (owner's picture, files NOT in git)
- Traced the 3 panels from the owner's picture (low-res 1774 px), each 240 x 315 x 3 mm, frame 4.5 mm, thin lines thickened to ~2 mm, loose pieces joined (new 2 mm hill line under the left tree row). Each panel = one piece.
- Owner rejected the two-colour version (trees green): single colour black only.
- print_test: 0 problems on all 3. CLI PLA 0.20: 5h02m / 5h45m / 5h13m (~71-81 g each). 0.28 layers + 1 wall: mid 3h58m.
- STLs sent to the owner (scratch only). Left: owner picks speed settings (0.28 / thinner 2 mm), first print of one panel, hanging = top frame bar on 2 nails (no holes added).

## 2026-12-15 (cloud) - wolf logo ("wolf.3mf", owner's file, not in git): print test
- Flat wolf-head logo, 0.4 mm thick (2 layers at 0.2), slot 6 = TPU 95A HF in the file. print_test: 0 problems, 1 note: thin details (< 0.7 mm: teeth, eye, fur tips) may vanish.
- CLI (TPU 95A HF): about 2 min / 0.3 g. Price sheet missing in this session. Left: owner decides on thicker / bigger if the details matter.

## 2026-12-15 (cloud) - E36 air scoop ("E36_air_maker.3mf", third-party file, not in git): fit on the H2D
- File = air-only version (scoop replaces the left headlight), 5 plates: scoop housing L/R, 2 turn-signal brackets + small clip, 3.5" hose adapter. print_test: small parts clean; housing 208 x 222 x 333 mm is taller than the H2D (325 right / 320 left nozzle), 12 non-manifold edges (no holes, slicer copes), big internal overhangs.
- Orientations sliced (CLI, ASA-CF, tree supports): on its back 48h11m / 750 g (slim trees; normal trees leave the nozzle area), on its front 54h13m / 820 g, **tilted 19 deg standing 25h33m / 568 g** (302 x 222 x 316, left nozzle) -> recommended.
- bambu_slice.py: --set now parses JSON lists. Single-STL jobs still ignore filament_map (CLI auto-maps), so keep parts under 320 mm high for the left nozzle.
- Speed-ups on the tilted scoop (CLI, ASA-CF): 0.24 layers + 2 walls + 10% = 22h22m / 514 g (best with 0.4); 0.28 was slower (25h46m). 0.6 nozzle 0.30 Standard = 19h13m / 713 g, with 2 walls + 10% = 18h12m / 677 g. The part itself is ~1.2 L of thick walls: a thinner shell is the only big saving (needs owner OK, third-party design).
- Supports were the main cost (no supports = 14h18m). Searched all tilt directions: best = tilt 37 deg (phi 0) 271 x 314 x 315 + tree_slim + support_threshold_angle=20, 0.24 / 2 walls / 10% = **17h50m / 470 g** (5% infill 16h43m). Bound for thinning: no supports + 0% infill + no skins = 7h40m, so hollowing the thick walls would save only ~1-2 h more and risks unsupported roofs -> not done.
- Bigger nozzle on the same tilt 37 deg (tree_slim, threshold 20, 2 walls, 10%): 0.6 + 0.30 Standard ASA-CF = 14h30m / 567 g; 0.8 + 0.40 Standard = 12h26m / 778 g but Bambu has NO ASA-CF profile for 0.8 (plain ASA used).
- Left: owner decides; first print in cheap filament to check the tilted print and fit on the car.

## 2026-12-15 (cloud) - log of an older long session: E30/E36 cupholder v10b, E30 vent v5, promo video (files NOT in git)
- Cupholder v10b (CadQuery, open tray slots, ribbed grip, folding support arm, stop clip): all checks passed on computer; H2D ASA one plate 0.20 = 3h03m / 66 g (CLI). Not printed yet.
- Open risks: duct depth unknown (tray goes 144 mm inside), housing can rotate on the original vent pivot -> needs an anti-rotation lock. Owner must measure the duct first.
- E30 centre vent v5 print-in-place (2 prints, 2h12m / 40 g ASA CLI), untested; pivot gap 0.25 is the main risk.
- Promo video 24 s (16:9 + 9:16) from the real STLs, plus a version with original synthesized music.
- All files live only in the handoff zips sent to the owner (HANDOFF_CUPHOLDER_E30 part1/part2, HANDOFF_VENT_E30_v5, HANDOFF_VIDEO_promo); the cloud container that made them is gone. Left: first print of the housing alone (~1 h) to test fit and rotation.

## 2026-12-07 (cloud) - lamp v7: owner's proven printed turntable as the bearing (private files)
- Owner asked for a real bearing and for proven designs (no inventing). He supplied a turntable 3MF (D120 x 12, 6 barrel rollers D10 x 12 on cage spokes, about 2 h on H2D). Its rollers and cage are reused (cage hub opened to ring ID 39.6 for our hub); our base got its roller pocket (r 58, floor at z 25) + hub D38; new disk D120 x 2 (hole 38.8, sphere centring ring 60, 3 keys into 3 holes in the sphere floor).
- Assembly check 0 overlap; print_test: only the known cable-slot bridge and post cone. CLI: base 1h49m, disk 32m, post 36m, diffuser 26m, cage 4m, rollers 11m; sphere about 7h17m. Total height 165 mm.
- Left: owner's test print. Lesson: use proven designs first, ask before replacing a requested mechanism.

## 2026-12-07 (cloud) - lamp v6: all photos cleaned for the lithophane (private files)
- Same treatment as photo 5 on photos 1-4 (person sharpened and lifted, background blurred and darkened); photo 3 cropped tighter. Before/after lit comparison made. print_test 0 problems, CLI 0.20 fast 7h17m / 166 g.
- Left: owner's test print.

## 2026-12-07 (cloud) - lamp v5: last photo enlarged and cleaned (private files)
- Owner asked to enlarge and improve the sunglasses photo: tighter crop (head + shoulders), face sharpened and lifted, background blurred and darkened, blue clothes lighter in grey. print_test 0 problems, CLI 0.20 fast 7h35m / 167 g.
- Left: owner's test print.

## 2026-12-07 (cloud) - lamp v4: owner's 5 photos on the sphere (photos and files private, cad/out)
- 5 photos (owner's order), crops with a feather overlap so the joins crossfade real pixels (no smear). Flat lit preview made; print_test 0 problems.
- Real photos made the slice much slower than the test cards (CLI 0.16: 10h27m; ~2M tiny wall segments, acceleration bound). Best found: 0.20 layer + accel 10000 + smooth 150 + no overhang slow-down = 7h40m / 168 g; 0.16 same settings 9h17m. Pitch 0.6 / resolution / classic walls did not help.
- Left: owner's test print (dome inside, lower band brightness, face detail at 0.20).

## 2026-12-07 (cloud) - lamp v3: one-piece closed sphere (files private, cad/out)
- Owner: print the sphere closed in one piece like the ones he has seen; if the top sags inside, add a cap later (cap code kept, flag top_closed=False).
- Plain 2.0 mm dome above +45 deg printed with the photo belt; cap, lugs and notches removed. Watertight, print_test 0 problems, slicer no warning. CLI PLA 0.16: 4h39m / 156 g (was belt 3h48m + cap 56m). Set total about 7h11m.
- Left: real photos, test print (look at the inside of the dome and the lower photo band).

## 2026-12-07 (cloud) - lamp v2: owner's own LED board instead of a strip (files private, cad/out)
- Owner uses the same USB LED as the Dome of the Rock lamp (D50 round board, warm + white, inline switch). Post top = holder ring ID 51 + pin 4.8 + open cable slot (post, holder, under the base) so the plug never passes a hole; diffuser D57; bore 60.6 on boss 60.
- Assembly check: 0 overlap between all 5 parts, lift-off clear. CLI PLA: base 1h32m, post 34m, diffuser 26m (belt 3h48m at 0.16, cap 56m unchanged).
- Left: owner OK on flat bottom, real photos, test print (check that the lower photo band is bright enough).

## 2026-12-07 (cloud) - lamp: first 150 mm parametric set (files private, cad/out)
- Owner approved the concept at 150 mm. Generator + 5 parts built in git-ignored cad/out (STEP for the CAD parts, STL for all), all watertight, print_test with no blocking problems.
- CLI PLA: main printed part 3h48m at 0.16 (4h43m at 0.12); other four parts about 3h30m total. Price sheet missing in cloud.
- Left: owner OK on one geometry change (flat bottom instead of a separate bottom cap), real photos, test print.

## 2026-12-07 (cloud) - new lamp idea: architecture proposal only
- Owner asked for a rotating photo lamp concept; engineering analysis and recommended architecture given in chat (details kept out of git).
- Nothing modelled yet. Left: owner approval of the architecture and open choices (size, photo count, power), then perspective drawing, then CAD.

## 2026-12-06 (cloud) - E30 wall art as ONE coloured piece
- Car line art coloured in M3 style via a GPT image (traced locally, art and 3MF kept out of git). 372x175 mm, 2.4 mm thick, tilted 127 deg, 4 parts, prime tower at x=25,y=0, 13 bridges join loose islands.
- Print test: 0 problems (claw tips thinner than 0.7 mm only warn). Slice PLA 4 colours: 3h29m, 59.4 g (45 g black); about 37 min of it is flush.
- Left: owner OK on the file, real print test, PETG estimate.

## 2026-12-04 (cloud) — owner's flowers 3MF -> red/black like the photo (file not committed)
- Owner's single-colour 3MF (174x243 mm, 2 mm filled base + 3 mm outlines, 104k faces) split into 2 parts: black (lines, stems, leaves) + red (flower/bud fills only). Fills found exactly by slicing at Z=1 minus Z=2.5; 154 pieces classified leaf/flower by shape + hand overrides.
- Red only from Z=1.2 to 2.0 (below that black) so colour changes start at layer 7 only. Both parts watertight. Flat 2D preview matched to the photo.
- Left: owner OK on leaf/flower split, print_test + /3d-cost, test print. Third-party design: kept out of git.

## 2026-12-02 (cloud) — iris medallion: 3 colours like the owner's reference (file not committed)
- Time options (CLI, single colour): 0.28 layer 3h42m; 0.20 + infill 8% + 3 top layers 3h55m; 0.24 + same 3h35m (recommended); 150 mm only 3h12m (height, not area, drives time). Owner GUI said 4h50m for the default 0.2 file.
- Owner picked: brown frame, green leaves, whole flower purple (reference picture). Flower/leaves split from the frame with hand-tuned polygons on the height map (owner marked the bad spots once, fixed). Colour starts above the 2 mm back (back all brown).
- FIX: first 3-colour 3MF was mirrored top-to-bottom (flower upside down, caught in the owner's plate preview); v2 fixed + fast settings and nozzle map saved in the file. Owner's saved copy had all colours on nozzle 1, 0.2/15%/5 top.
- 3MF: 4 parts (frame + base brown on nozzle 1, leaves + iris on nozzle 2), tower x270 y230. CLI 0.24/8%/3 top: 4h29m 75.6 g (brown 58.7, green 5.6, purple 11.2). Left: owner test print.

## 2026-12-02 (cloud) — iris medallion: owner's MakerLab relief -> openwork (file not committed)
- Owner's Relief Sculpture Maker 3MF: closed mesh, but a full 200x200 square slab, 10 mm solid base + 6 mm relief, standing upright, background flat (no openings).
- Rebuilt from its height map: kept only relief > 0.4 mm (one connected piece, background cut out), back 2 mm + relief 6 mm = 8 mm, flat on the bed, ~190x197 mm. print_test: 0 problems (some edges < 0.7 mm at Z 0.1).
- CLI PLA: 0.20 layer 4h23m 78.7 g; 0.16 layer 5h12m 80.5 g (CLI under-estimates vs GUI). Left: owner test print, wood-look PLA choice, wall hanger on the back.

## 2026-12-02 (cloud) — print test: owner's mountain-cabin relief 3MF (file not committed)
- Round 180 mm disc, base 2.2 mm + relief to 3.35 mm. Mesh: relief is an open sheet laid on the base (948 open edges at the outer rim), not a closed solid.
- print_test flagged islands/overhangs at Z 2.6-3.0, but the relief has no downward faces (pure height field) -> artifacts of the open mesh. Bambu CLI sliced it with no warnings: 2h15m, 67.8 g (default PLA). The 3MF itself fails to slice because the part sits at x/y 0,0 (off the plate); STL copy works.
- Left: owner to confirm filament/colours; optional clean rebuild as a closed solid if the rim prints badly. Price sheet missing in cloud.

## 2026-11-29 (cloud) — seasonal crescent lamp: first full print set (files kept private)
- Built from the owner's Fusion crescent outline + his two traced words: hollow crescent (1.6 mm wall, bottom LED opening, 3 slot pockets), two swappable 5 mm word plates with matching tabs, battery base (tray + lid with lip, M3 screws/nuts). Files sent to the owner only, nothing committed.
- print_test: words/lid/tray OK; crescent needs build-plate supports at the bottom curve. CLI PLA: crescent 2h54m 96 g, Eid 49m 23 g, Ramadan 37m 16 g, tray 1h09m 49 g, lid 35m 27 g. Price sheet missing in cloud.
- Left: owner test print + buy parts (18650 holder, TP4056 USB-C, KCD11 rocker, 3-5 V COB strip, 4x M3x25 + nuts).

## 2026-11-29 (cloud) — seasonal crescent lamp idea (spec kept private)
- Owner brought a third-party crescent 3MF; measured it only (nothing from it is in git). Owner chose: design our own from scratch with an LED strip + 3.7 V battery in the base and two swappable words that drop into slots.
- Wrote a from-scratch design prompt with our own sizes; sent to the owner, not committed. Left: owner to say go, then build, `/3d-print-test`, `/3d-cost`.

## 2026-11-28 (cloud) — 4 dervishes, owner's colour-walls design, thicker black back
- Owner: thicker black behind the white (+0.4 -> 1.2 mm, coaster 3.4 mm) and all 4 in one file, he picks what to print (each coaster is its own object). CLI 7h39m / 125 g for the 4 (~1h55m each, black TPU body). Advised a PETG body (+ PETG lines, never PLA lines on a PETG body) to cut time ~3x; owner to decide after the test.

## 2026-11-28 (cloud) — owner's design: black TPU, white lines wider than the groove (no bridges at all)
- Owner's idea: first 2 layers TPU with a straight groove, then the white starts WIDER than the groove (the band rests on TPU, hidden behind the face) and its inner wall slopes 45 deg (V). `--face-engraved --colour-walls 0.45 --tpu-face 0.4 --groove 1.4 --fez-groove 0.8` (V runs until it closes), black TPU body, white + red PETG. Visible line width = the picture's.
- Layer check (sections every 0.2 mm): white beyond 45 deg ~0 everywhere. Test coaster (picture 4) CLI 2h11m / 32.5 g. Render + section + file sent; waiting for the owner's test print.

## 2026-11-28 (cloud) — face-engraved print 1: black bridge failed -> V grooves
- Owner's print: the black cap over the straight 0.6 mm grooves did not hold in most places (PETG on TPU, 0.3 mm ledge). New: clear TPU walls step in 45 deg (V groove), colour cap lies on closed TPU. Owner's idea "half the slope black" checked: those black walls are < 0.4 mm everywhere (0 % printable) -> dropped (`--colour-slope`, default 0).
- Groove 0.6: 22-33 % of the black still over air (lines > 1.2 mm). Groove 0.8: 2-10 %, widest open ~0.4-1.2 mm. Plate of 4 at 0.8 (CLI ~6h35m) sent. Fez unchanged (red 45-degree walls + cap).

## 2026-11-28 (cloud) — 4 clear dervish coasters, face down, engraved 0.6 (one plate)
- Owner chose: fez = red pocket with 45-degree red walls, lines = grooves with TPU walls (coloured walls impossible: ~1 mm lines leave no room for 2 x 0.4 mm walls + a groove), groove depth 0.6. `--face-engraved --groove 0.6`, 4 pictures on one plate, clear TPU (nozzle 2) + black + red PETG.
- CLI 6h32m / 108 g for the 4 (~1h38m each). TPU layers all 45 deg (the only 135 deg bits are black PETG); 123 bridge paths = the colour caps over the grooves, as designed. File sent; not printed yet.

## 2026-11-28 (cloud) — clear coaster printed FACE DOWN with the lines engraved in the face (concept, test coaster)
- Owner wants the clear spec printed on its face but engraved. Discussed: groove depth does not limit the fez bridge, its width (~10 mm) does; support in a 0.4 mm pocket is not practical; owner's ideas: 45-degree fez walls, then RED walls.
- `coaster_lineart.py --face-engraved --groove 0.4`: open groove 0-0.4 in the face, line colour 0.4-0.8 widened 0.3 mm/side (bridges onto TPU), fez = red pocket: 0.8 mm red walls stepping in 45 deg from the face + red cap 0.4-0.8 (bridge ~7.6 mm), mirrored. Test coaster from picture 4 (black lines, clear TPU, red fez) built; face render + section sent. Not sliced / not printed yet; waiting for the owner's OK.

## 2026-11-28 (cloud) — big S block + raised name "sally": 3 mm LED groove in the name
- Owner file (not in git): serif S 88 x 103 x 25 mm + cursive name 5 mm on top; name strokes only 3.7-5.6 mm (median 4.4), 2/3 of the name hangs outside the S at z=25 (overhang, needs support; was already in his file).
- Owner chose 3 mm groove; marked gaps at the l loops and the y. `cad/name_led_groove.py`: pen-stroke chains from the name medial axis, smoothed; name grown 0.5 mm + 1.2 mm walls around the groove; groove depth 3.5 (floor 1.5).
- `sally_S_led3.3mf` 90.5 x 103.3 x 30, one body; print_test only the old overhang; CLI with support PLA 1h39m / 45 g. Sent in chat.
- Owner then split it himself (S 20 mm + 4 mm name pocket, plain 7 mm name; S was upside down = pocket roof overhang). Rebuilt: `S_body.stl` 69 x 103 x 20, pocket = grooved name x S + 0.25 mm (PETG name possible), face up; `name_led3.stl` 90.5 x 63 x 7, groove 3 x 3.5 from top. Both print_test 0, no support. CLI: S PLA 43 min / 27 g, name PETG 28 min / 10 g. `sally_S_split.3mf` (both) sent.

## 2026-11-27 (cloud) — where the mom's bookmark («بسم الله الرحمن الرحيم / أمي», purple + gold) was made
- Not logged before. It was built in the cloud session "3D cost" started 2026-11-13 (session_01WCFcZ1MkCcfT3naBfYCLSn, ~16 Nov): `cad/out/bookmark_emb/` (verse bookmark, frame 50 x 182, Gemini frame prompts). Its files were in `cad/out` (git-ignored), so they are not in git. The owner printed it and used the photo in the launch post («فواصل المصاحف والكتب»).

## 2026-11-27 (cloud) — bookmark file is the base for all tatreez bookmarks (owner)
- Owner decided: every embroidered bookmark uses this file / generator (`bookmark.py`, `bookmark_iqra.3mf`). Written into CLAUDE.md. Earlier advice on dual-colour silk (Red/Gold): no ironing, 2 walls, side light; a 4 x 4 cm test coupon was offered, not made.

## 2026-11-27 (cloud) — 4 single dervish pictures -> one plate, 5 mm black (PETG body)
- Owner sent 4 separate coaster pictures (black lines, red / dark-red outlined fez; not in git) for ONE file in the black 5 mm style. `coaster_lineart.py PIC1..PIC4 OUT --plate FILE`: one coaster per picture (resized to 836 px, ring guess 0.42 W, scaled windows/blur), fez mask now any strong red (dark-red outlines), convex hull fills outline-only fezzes; 2 x 2 grid, tower x 262.
- PETG body black + white lines + red fez, engraved 2.5 mm, 15 % infill, all nozzle 1: CLI 2h59m / 94 g for the 4 (~45 min each). Fine face details (eyes, beard) partly lost at this size. File sent in chat.

## 2026-11-27 (cloud) — dervish coasters: 5 mm black version
- Owner: one 5 mm, black body, white lines, red fez, engraved 2.5 mm from the colour to the top. `coaster_lineart.py --engraved --thick 5 --groove 2.5 --body #1A1A1A --line-colour #FFFFFF --tag _black5` (also --only N): colour 2.1-2.5, open groove 2.5-5.0. All 9 built (owner did not say which), zip sent. #1 slices 2h14m / 44.7 g. Slot 1 = TPU in black (or swap the body to PETG/PLA black).
- Two on one plate: TPU body 4h16m (2h08m each, almost no gain: time is the slow TPU, colour swaps only on 2 layers). PETG black body (normal 15 % infill, all on nozzle 1): 1h28m for two = 44 min each. `coaster_black5_x2_petg.3mf` sent.
- Told owner: 0.7-1 mm wide x 2.5 mm deep slots only show the white from straight above; at an angle the walls hide it (seen in the render).

## 2026-11-27 (cloud) — dervish coasters: saw-tooth edges fixed
- Owner: engraved walls showed saw-tooth / wavy edges (pixel burrs + rough line edges of the render). Fix in `coaster_lineart.py`: trace blur 2.6 px, close+open 0.3 mm, simplify 0.15 mm, Chaikin corner cutting (4 passes); fez = convex hull of the red blob (picture fez was shaded/occluded). Close-up render now smooth. Zip v2 sent; slices still ~1h45m, 0 crossed layers.
- Owner marked a stray green bit beside fez #1 (my sent render was stale, made before the fez fix): line pieces < 3 mm2 near the fez and < 1 mm2 anywhere are dropped. Zip v3 sent.
- Owner: groove 0.8 mm. `--groove` (default 0.8): colour 1.8-2.2, open groove 2.2-3.0. #1 slices 1h40m, 0 crossed layers. Zip sent. PLA instead of PETG for the colour is fine (just change slots 2/3; PLA softens ~55-60 C, PETG safer for hot drinks).

## 2026-11-27 (cloud) — dervish coasters ENGRAVED (owner picked option 1 for a customer test)
- `coaster_lineart.py --engraved`: face UP (not mirrored), TPU 0-2.2 | colour 2.2-2.6 | open groove 2.6-3.0 through the top (felt like the picture). Same 3 slots / clear settings. Slices: #1 1h44m, #8 1h42m, ~30 g, 0 crossed layers; all parts watertight in the 3MFs (STL round trip flags them, known). Zip of 9 sent.
- Owner's own idea for later (option 3+): clear TPU coaster with ENGRAVED lines only + a full colour layer on the BACK -> one filament change per print, much faster. To build when asked.

## 2026-11-27 (cloud) — 9 whirling-dervish line-art coasters (owner's 3 x 3 picture)
- Owner's picture (render of 9 coasters, green / gold / grey line art + red fez; not in git). New `cad/coaster/coaster_lineart.py`: circle fit per coaster, lines = darker than the local surface (median 31 px, -28) inside the ring, fez = red pixels, ring redrawn clean (r 41.5, 1.4 mm), thin strokes -> ~0.7 mm, edges smoothed, line-colour rim round the fez removed. Our spec: Ø95 x 3, TPU 0.4 | inlay 0.6 | TPU 2.0, rounded, mirrored, Textured PEI, 3 slots (TPU + line colour + red), clear settings reused from one prepared file (ensure partial, purge 18).
- Slices: #1, #5, #9 ~1h47m / 30 g each, 0 crossed layers. All parts watertight in the 3MFs (STL round trip flags 3 of them, known). 9 files sent as a zip in chat. Preview drawing fixed: polygons with holes drawn as one path.

## 2026-11-26 (cloud) — owner's Studio: "none" not accepted; filament slots swapped on open
- Owner's (older) Bambu Studio GUI replaced ensure_vertical_shell_thickness "none" with "enabled". Values in the newer CLI: none / partial / enabled. Script now writes "partial"; with 1/1 shells even "enabled" gave 0 crossed layers. `coaster_R_rose_black4_v2.3mf` sent.
- His screenshot showed slots as PLA Basic / Generic PETG (AMS sync): slot 1 must be re-set to TPU 95A HF (right nozzle) and the TPU values re-entered by hand (240 C, flow 1.05, fan 30-40 %) since re-picking the preset resets them. Suggest updating Studio.

## 2026-11-26 (cloud) — rose coaster: owner's exact rose (transparent PNG), buds black, 4 slots
- Owner sent the exact rose to use (1254 px RGBA, transparent background, not in git). `rose_template` now composites transparency onto white (transparent pixels read as black before). `--buds-black`: buds to the black slot; empty colours are dropped from the file -> 4 slots (TPU, black, olive, brown).
- print_test 0 problems, Textured PEI, ensure none, purge 32, 0 crossed layers, CLI 1h56m / 31.6 g. `coaster_R_rose_black4.3mf` sent. Tight centre lines merge into small dots at 17 mm.

## 2026-11-26 (cloud) — rose coaster: black roses
- Owner: roses black. `--rose-black`: open roses go to the letter's slot (black), clear petal lines kept, buds stay crimson. print_test 0 problems, 0 crossed layers, CLI 2h02m / 33 g. `coaster_R_rose_black.3mf` sent. Crimson is now only the 7 buds: if they go black too, the slot (and its colour swaps) can be dropped.

## 2026-11-26 (cloud) — rose coaster: sharp 1254 px rose (owner), clear lines
- The screenshot rose (185 px) printed jagged; owner sent a sharp 1254 px bold rose (thick even white lines, not in git). `rose_template` for big pictures: up=1, smooth 1.0, closing radius 3 % of the width, no sepal trim. Clear lines grown only to ~0.7 mm (+0.15 per side; +0.25 cut the petals into bits), crimson opening 0.2.
- Flat true-colour previews (STL sections) instead of the shadowed render (owner asked what the grey shadows were: render lamp only). print_test 0 problems, Textured PEI, 0 crossed layers, CLI 2h02m / 33 g. `coaster_R_rose_v2.3mf` sent.

## 2026-11-26 (cloud) — rose coaster v-final: bold stencil rose, CLEAR petal lines
- Owner picked (on my advice) the bold "Rose Black And White Vector" stencil (fewer, thicker white lines; screenshot crop, not in git) and wants the white lines CLEAR, R black. `--rose-pic head.png --rose-head-only --clear-lines`: picture padded white (a shape touching the crop edge did not close -> garbage), sepals/stem stub under the bloom cut off (looked like drips).
- print_test 0 problems, Textured PEI (owner), ensure none, purge 50, 0 crossed layers, CLI 2h02m / 33 g. `coaster_R_rose_clear.3mf` sent. Stock image licence not checked (owner told).

## 2026-11-26 (cloud) — rose coaster with the stencil rose head (owner's pick)
- Owner disliked the drawn spiral rose; marked the HEAD of a black rose stencil picture (300 px, not in git). `coaster_picture.py --rose-pic PIC [--rose-scale 1.7]`: head cut above the stem neck, all pieces kept, closed 6 px -> silhouette (crimson), white gaps -> black petal lines (thin ones grown to ~0.7 mm); each of the 4 roses replaced at 1.7x its size (~17 mm; at 13 mm the black swamped the petals); leaves/stems cleared 0.6 mm around.
- print_test 0 problems, file settings: Textured PEI (owner), ensure none, purge 50; 0 crossed layers, CLI 2h01m / 33 g. One CLI run gave a bogus 64h55m / 2941 g again (known glitch, re-run fine). `coaster_R_roses_stencil.3mf` sent.

## 2026-11-26 (cloud) — back to OUR rose coaster; clarity values now written into every file
- Owner: stop fixing the other file, work on ours (`coaster_R_roses_black`). Found our 3MFs also carried ensure_vertical_shell_thickness = enabled (CLI prep default; our CLI checks used --set, the GUI reads the file). `clear_tpu_settings.py` now writes all clarity process values into the file (aligned rectilinear everywhere, 1/1 shells, thickness 0, ensure none, ironing). `coaster_R_roses_black_v3.3mf` sent: Textured PEI kept (owner), 0 crossed layers from its own settings, CLI 1h59m.
- Older files sent before today have ensure = enabled inside: re-run them through clear_tpu_settings if reprinted.

## 2026-11-26 (cloud) — owner's rose coaster: print photo diagnosis, v4
- Owner: colours not clear vs our files. Measured: in his file 11 % of the black ink is < 0.7 mm (8 % < 0.5), ours 0 %. Printed photo (his v2): crossed grid visible (ensure_vertical_shell_thickness was on), fuzzy/lacy black edges and a hollow-looking R (thin strokes + Textured PEI frosting the 0.4 mm face), leaves came out black (olive slot probably mapped to a black spool).
- v4 (chat only): thin ink parts thickened (+0.18 mm on the thin bits only, black thin share 11 -> 5 %), rounded TPU, ensure_vertical none, purge matrix 32, Textured PEI kept as asked; slices, 0 crossed layers, CLI 1h53m. Advised Smooth PEI as the biggest clarity gain.

## 2026-11-26 (cloud) — owner's rose coaster file brought to our method (v3)
- Compared his `coaster_rania_rose_black_v2.3mf` with our method: same layers 0.4/0.6/2.0, face down, clear settings; differences: sharp TPU edge, ensure_vertical_shell_thickness enabled, Textured PEI. Owner: keep Textured PEI, fix the rest.
- v3 (chat only): TPU body rebuilt = `coaster_text.rounded_disc()` (r 0.6) minus his unchanged ink parts; ensure_vertical_shell_thickness none; purge matrix 32. Slices fine, 0 crossed layers, CLI 1h52m. The TPU mesh is watertight as written in the 3MF; an STL round trip (vertex merge) opens it, so print_test on STLs flags it.
- Owner also asked if a black rose stencil picture (300 px) prints: yes at 55-60 mm tall (40 mm: 17 gaps < 0.7 mm); a bigger/SVG version would be cleaner. Waiting for what goes with it.

## 2026-11-26 (cloud) — GUI error "Purge volumes matrix do not match to the correct size!"
- Correction: the owner's screenshot was HIS other file `coaster_rania_rose_black_v2.3mf` (laurel + roses ring, 4 filaments, made elsewhere, not in git) with the same cause (16 entries, needs 32). New `clear_tpu_settings.py --purge-only`: changes only flush_volumes_matrix + flush_multiplier (checked: nothing else differs). Fixed file sent in chat, CLI slices it (1h53m).
- Owner opened the 5-filament rose coaster in Studio: error. The 3MF had a 5x5 purge matrix; the H2D GUI wants one per nozzle (2 x n x n) and 2 flush multipliers. `clear_tpu_settings.py` now writes 2 n n entries, vector 2 n, multiplier x2. `coaster_R_roses_black_v2.3mf` sent (CLI still slices it: 1h59m). Owner's screenshot shows the Textured PEI plate selected: use the smooth plate for a glossy face.

## 2026-11-26 (cloud) — rose coaster: black R + black rose spirals
- Owner: spirals black (not clear) and the R black too. `coaster_picture.py --white --black`: spirals added to the letter's slot, colour #141414; ink outlines cleaned (buffer 0.01 + simplify) because the merged black shape was not a closed volume. print_test 0 problems, 0 crossed layers, CLI 1h57m / 30.7 g. `coaster_R_roses_black.3mf` sent in chat.

## 2026-11-26 (cloud) — rose coaster: roses must look like damask roses (جوري)
- Solid rose blobs rejected. Tracing the picture's dark swirl bands (~1 mm in a ~10 mm rose) ate the roses; arcs + spiral looked like smiley faces. Final: each open rose (4, R 4.6-5.2 mm) gets one drawn spiral (1.75 turns) cut as a 0.7 mm CLEAR line, ~1.2 mm crimson bands. Buds unchanged.
- print_test 0 problems, 0 crossed layers, CLI 1h57m / 30.5 g. `coaster_R_roses_jouri.3mf` sent in chat.

## 2026-11-26 (cloud) — R coaster with a rose wreath (owner's new flat picture)
- Owner's picture on WHITE (no circle): purple serif R, crimson roses + buds, olive leaves, brown stems. `coaster_picture.py --white`: nearest-palette colour per pixel (rose swirls -> crimson, so roses print as solid shapes), whole design fitted inside r 43.5 mm (69 mm wide), stems thickened/smoothed like before. 5 slots: TPU + purple, crimson #B0123F, olive, brown.
- print_test 0 problems, 0 crossed layers, CLI 1h56m / 30.5 g. `coaster_R_roses_final.3mf` sent in chat (picture not in git).

## 2026-11-24 (cloud) — check of a downloaded LED-strip sign ("Sally", 5 mm strip)
- Owner's downloaded 3MF (not in git): 174 x 111 x 10 mm, 2 mm back + 8 mm outline walls (~1.2-1.8 mm) = open channel for a 5 mm LED strip. Two separate bodies ("S" and "ally"), plain 3MF centred at 0,0 (Bambu CLI refused it; sliced as STL).
- print_test 0 problems. CLI 0.20 mm: PLA 59 min / 38 g, PETG 1h00 / 37 g (GUI usually longer). Price sheet missing in this session.
- Scaled to 250 mm wide in X/Y only (250 x 159 x 10, walls ~1.7-2.6 mm, height kept for the strip): print_test 0, CLI PLA 1h55m / 74 g. Sent `sally_250.3mf` in chat.
- Owner: channel must stay as it was. New `cad/scale_keep_channel.py` (medial axis, scaled centreline, original local widths, wall 1.6 re-offset): `sally_250_channel.3mf` 250 x 159 x 10, channel widths 7.2-11.6 (orig 7.4-11.5), print_test 0, CLI PLA 1h25m / 59 g. Sent in chat.
- Owner wants a constant 5.2 mm channel (neon style): script arg 4 = constant width. `sally_250_ch52.3mf` 250 x 160 x 10, channel 5.2, wall 1.6, print_test 0, CLI PLA 1h20m / 52 g. Waiting for his OK.
- Owner's printytron files: v2 identical to v1 (md5); 7021 = 220 mm, channel still 7-13; c07e (after my prompt) = 249 x 166 x 10, monoline, channel 5.2 constant, wall 1.6, one body; print_test 0 (as 3MF centred at 0 it gave a false overhang, as STL clean), CLI PLA 1h25m / 55 g. Its 'a' looks like an 'e' (reads Selly) - told the owner.
- printytron aa66 'Neon 250': 250 x 157 x 10, original letters scaled, channel back to 6-12 (median 9), S separate again, narrow spot at the y joint; print_test 0, CLI 1h27m / 60 g. Not 5.2.
- Drew S-to-a cursive swash (loop + 5.2 channel under the S); owner chose to keep the S separate. Final = `sally_250_ch52.3mf` (sent with 3D + top images). Left: wire hole if wanted, test strip fit with a small S print.
- Owner then: the look must stay like the original (fat letters). New `cad/sign_fat_groove.py`: original outline x1.439 (250 x 159 x 10), 5.2 groove on the stroke centreline, solid walls 4.4-8.3, counters open. `sally_250_fat52.3mf`: groove 5.2-5.3, print_test 0 (after STL vertex repair), CLI PLA 2h24m / 89 g. Sent with images.
- Owner marks: l1/l2 grooves must not be linked (bridge removed), junctions must follow the original flow and be smooth. New `cad/sign_branches.py` + `cad/sign_chains.py`: medial-axis branches joined into pen strokes (a stem->baseline->l1 loop->baseline->l2 loop->y), spline smoothing 0.8. `sally_250_v7.3mf`: groove 5.2, wall between l1/l2 grooves 5 mm, print_test 0, CLI 2h25m / 88 g. Owner OK.
- S joined to the a after owner marks: `cad/sign_s_join.py` (S end -> round lying loop like the l -> straight cross under the S -> into the a), outer edge near the S top kept separate, wire hole 4.5 on the y right stem. `sally_250_final.3mf` 250 x 159 x 10, one body, print_test 0, CLI PLA 2h29m / 90 g. Test piece `sally_S_test.3mf` (S only, 74 x 100) 42 min / 25 g. Both sent; owner to print the S test for strip fit.
- Left: owner decides if it becomes a product (name customisation, diffuser/cover, wire exit hole not seen in the model).

## 2026-11-23 (cloud) — HueForge horse head 150 mm (owner's new AI picture)
- Owner sent a grey/cream/rust horse-head picture (not in git). White background flood-filled to black (thin base only). `zt_forge.py --width 150 --px 0.3 --base 0.64 --top 1.6`, filaments black, grey, orange, white PLA (hex/TD guesses), swaps at layers 8 / 13 / 14, dE 6.0 (orange before grey: 7.2). STL closed, print_test 0 problems. Outputs `cad/out/hueforge/horse150*` (not in git).
- Slice at 0.08 failed here (invalid params with --set layer_height); default 0.20: 56 min / 24.8 g, so real 0.08 time is only an estimate (~2.5 h). Price sheet missing in this session.
- Left: orange is only 1 layer thick (will look weak), owner's choice; 3MF with swaps; real TD calibration.

## 2026-11-23 (cloud) — R coaster: purple R + berries, smooth stem (owner's marks)
- Owner marked: main stem rough (yellow) -> brown traced at 4x with more smoothing + close/open 0.35/0.25 mm; R and berries (magenta) -> purple. `coaster_picture.py --purple`: berries = olive pieces < 15 mm2 and round (berries 6-11 mm2, smallest leaf 21.7), 13 found. Slots: TPU, purple #7B4FA0, olive, brown.
- print_test 0 problems, 0 crossed layers, CLI 1h48m / 30 g. `coaster_R_purple_final.3mf` sent in chat.

## 2026-11-23 (cloud) — coaster: monogram R + leafy branch (owner's flat picture)
- Owner sent a gold/marble R coaster photo ("take the R and the frame"); I started a Cinzel R + rings + own laurel (`cad/coaster/coaster_monogram.py`, Cinzel Bold OFL added to cad/fonts), owner stopped it and sent a flat picture instead: black serif R, olive leaves + berries, brown stems on a tan circle.
- New `cad/coaster/coaster_picture.py`: traces the 3 ink colours (picture circle -> Ø88 so the art stays inside Ø95), stems thickened evenly (~0.65 -> ~1.1 mm). Same layers TPU 0.4 | inlay 0.6 | TPU 2.0, rounded, mirrored; 4 slots (TPU + black, olive, brown PETG).
- print_test 0 problems, clear settings: 0 crossed layers, CLI 1h48m / 30 g. `coaster_R_branch_final.3mf` sent in chat (picture not in git).

## 2026-11-23 (cloud) — coaster «رانيا» with my own olive wreath
- Owner: try a new decoration instead of his. `coaster_text.py --deco wreath`: own parametric olive wreath arc under the text (brown stem r 38.5 from 226 to 314 deg, vesica leaves both sides, 3 lavender 5-petal flowers with black outline + centre at the ends and middle). Leaves room for a bigger text: name 50 x 42, line 56 x 9.
- Same layers / colours / clear settings: 0 crossed layers, CLI 1h57m / 31 g, print_test 0 problems. `coaster_rania_wreath_final.3mf` sent in chat only.

## 2026-11-23 (cloud) — coaster «رانيا» in the style of the owner's plate3 file
- Owner: first coaster design (3 mm) + clear settings + rounded edges + face on the plate; text «رانيا» big + «تطيل النظر بمحبة وتأمل» (Tabassom, no tashkeel). Inlay stays under 0.4 TPU (owner: only the STYLE of his reference, not its flush inlay).
- His reference 3MF (plate3_duaa_islam_maimouna, his own design, not in git): Ø95 x 3 PETG plates, 1 mm flush colour inlays: black text, olive leaves, brown stems, lavender flowers with black outlines.
- New `cad/coaster/coaster_text.py`: TPU 0.4 | inlay 0.6 | TPU 2.0, rounded edges, mirrored; `--deco REF.3mf --deco-object N` takes his branches/flowers (z=0 faces, his text dropped = black bits not hugging a flower), text fitted as big as it goes 1.2 mm from them. Plate 1 (دعاء, lavender) leaves the most room: name 43 x 36, line 48 x 8. Inks merged before pocketing (touching colours had left the TPU open).
- 5 slots: TPU (nozzle 2) + black, olive, brown, lavender PETG (AMS). Clear settings + top/bottom_shell_thickness=0: 0 crossed layers in the G-code. CLI 1h55m / 31 g, print_test 0 problems. `coaster_rania_lavender.3mf` sent in chat only.

## 2026-11-23 (cloud) — bookmark v4: thicker middle card
- Owner asked for a thicker separating layer between the two verses. `bookmark_text.py --card 0.8` (was 0.4): TPU 0.4 | text 0.4 | card 0.8 | text 0.4 | TPU 0.4 = 2.4 mm. PETG, clear-TPU settings, all 12 TPU layers 45 deg (G-code), CLI 1h51m, print_test 0 problems. `bookmark_sharh_tahzan_v4.3mf` sent in chat.

## 2026-11-23 (cloud) — bookmark v3 after the owner's video
- Video: owner holds the bookmark sideways and flips it over the SHORT side -> the back verse came out upside down (I had mirrored for a flip over the long side). Now the back text is mirrored along the length; render held sideways: both verses upright.
- Unclear face: white starburst cracks in the middle of the text/card = thin PLA cracked when the bookmark was bent. v3 uses PETG Basic for text + card + hearts (more flexible; owner has PETG in the AMS).
- `bookmark_sharh_tahzan_v3.3mf` (sent in chat): all TPU lines 45 deg on every layer (G-code), clear-TPU values, CLI 1h36m, print_test 0 problems.

## 2026-11-23 (cloud) — bookmark print 1 feedback: crossed lines fixed, text issues open
- Owner printed the two-verse bookmark: TPU lines still crossed; the face-down verse half unclear; back text "should appear by turning right-left, not one up one down" (unclear, photo asked).
- Cause of crossing: Bambu turns SOLID layers 90 deg each layer (no switch); with 5 top / 3 bottom shells most of the 2 mm was solid. Fix: aligned rectilinear for sparse + internal solid + top + bottom, 1 top / 1 bottom shell, ensure_vertical_shell_thickness none. G-code check: all TPU lines 45 deg on every layer. `clear_tpu_settings.py` doc updated. File `bookmark_sharh_tahzan_clear_v2.3mf` sent in chat (CLI 1h41m).
- Left: owner's photos of both faces to diagnose the half-unclear verse (first layer / bed / squish?) and what "one up one down" means.

## 2026-11-23 (cloud) — clearer TPU settings inside the 3MF
- Owner asked to hide/soften the TPU fill lines and have it all in the file. New `cad/clear_tpu_settings.py` (after `bambu_slice.py` prepares the 3MF with the real TPU 95A HF + PLA Basic profiles and --set process options): 100 % aligned rectilinear, monotonic line top/bottom, ironing top 10 % / 20 mm/s; TPU +10 C, flow x1.05, fan 30-40 %, volumetric x0.65.
- Bookmark (two verses) with these settings slices fine from its own embedded settings: CLI 1h35m / 21 g (owner's GUI usually longer). Sent in chat only. Owner must not re-pick the TPU preset in Studio (it resets the TPU values).
- Suggested a 30 x 30 x 2 test coupon pair (old vs new settings) now that the printer is here.

## 2026-11-23 (cloud) — bookmark with a different verse on each face
- `bookmark_text.py --text-back`: front «رب اشرح لي صدري» (Taha 25), back «لا تحزن إن الله معنا» (At-Tawbah 40), same letter size on both faces (one common scale), no tashkeel (marks too small to print). Card = rim around front + mirrored back text. print_test 0 problems. 3MF sent in chat only (font outlines). Told the owner «واهدنا سبل السلام» is a dua from Al-Ma'idah 16, not the verse text.
- Idea logged: Ramadan 2027 (mid Feb) gift set of 3-4 verse bookmarks; prepare files and photos early.

## 2026-11-23 (cloud) — clear TPU bookmark, text readable from both sides
- Owner: bookmark like the coaster, text «واهدنا سبل السلام» along the strip in the owner's Tabassom font (font file kept out of git, licence unknown), blue text, red hearts; readable from both sides.
- New `cad/bookmark/bookmark_text.py`: 45 x 160 x 2.0, TPU 0.4 | mirrored back text 0.4 | red card 0.4 | front text 0.4 | TPU 0.4; card = rim 1.2 mm around front + back text (owner chose this over a plain strip; a rim around the front text only cannot hide the mirrored back text). 8 red hearts at the sides, rounded edges, face down. Strokes thickened 0.2 mm.
- print_test 0 problems, parts watertight, no overlaps. 3MF sent in chat only (contains the font outlines), not in git. Not sliced.
- PLA instead of PETG for the drawings is fine (sealed in TPU); PLA is stiffer, watch for cracking if bent a lot.

## 2026-11-23 (cloud) — round coaster v2 with the heart learnings
- Owner: make the round coaster like the last hearts. `coaster.py PIC --layers 0.6,0.6,0.6 --round 0.6 --face-down` -> `coaster_birds_v2.3mf` + `coaster_birds_v2_set4.3mf` (Ø95 x 1.8, drawing centred, rounded edges, face down mirrored, TPU = shell minus drawing). print_test 0 problems. Old v1 files kept. Not sliced (owner slices).
- Offered 2.4 mm (0.9/0.6/0.9) if 1.8 feels too soft under a glass.

## 2026-11-21 (cloud) — classic Mercedes W115 front photo -> filament painting (zt_forge)
- Owner asked for a HueForge print of a W115 photo; used our `zt_forge.py` (no HueForge licence). Car cut out with rembg (isnet-general-use, scratch venv), background black, colour boosted x1.7 (the photo is washed out by reflections).
- Chosen: black / grey #6E6E6E / olive #7C8A4E / white, base 0.64 top 2.0, 150 x 117 mm, swaps at layers 8 / 14 / 17, dE 11.2. STL closed. CLI slice (PLA Basic, one colour, 0.08, 100 % zig-zag, no tower): 2h57m / 21.6 g (0.12 layers = 2h03m but needs regenerating with `--lh 0.12`). GUI is usually longer than CLI.
- Hex / TD of grey and olive are guesses. Photo, plate and outputs stay out of git (`cad/out/hueforge/w115_*`).
- Left: owner's pick of the real green spool, slice in Studio with the 3 swaps, first test print.

## 2026-11-21 (cloud) — whole alphabet A-Z on one plate
- Owner wanted every letter, all in one file: `coaster.py --letters ABCDEFGHIJKLMNOPQRSTUVWXYZ` -> `heart35_AZ.3mf`, 26 hearts in a 7 x 4 grid inside x 25-325 (both nozzles), face down (mirrored), letters centred on their box. Build takes ~6 min.
- G, K, U first came out with an open TPU mesh (slivers when cutting the pocket per 0.1 mm slab): TPU is now the full rounded shell minus the drawing in one boolean -> all 78 parts watertight (inner shells = sealed pockets), print_test 0 problems on all 26.
- The third small heart lands inside the opening of C, O, U (closest free spot). Not sliced (owner slices).

## 2026-11-21 (cloud) — ASSY: letters exactly centred, one file per letter
- Owner: letters not exactly in the middle. Cause: centred on the glyph centroid (A, Y off by a bit). Now centred on the glyph box: offset 0.000 mm on all four. Y 98% (was 100%).
- Files: `heart35_ASSY.3mf` (all 4) + `heart35_ASSY_1_A / 2_S / 3_S / 4_Y.3mf`, all face down (mirrored). print_test 0 problems.

## 2026-11-20 (cloud) — ASSY hearts printed face down
- Owner: print them on their face (glossy smooth-plate side = front). `--face-down` mirrors every part left-right (layers are symmetric 0.6/0.6/0.6), so the letters read right after turning the piece over. `heart35_ASSY.3mf` replaced; meshes watertight, print_test 0 problems.

## 2026-11-20 (cloud) — letter hearts A S S Y (35 mm, one letter each, one plate)
- Owner: letters instead of the swallow, letter in the middle. `coaster.py --letters ASSY` (Baloo ExtraBold, real font), hearts kept around. Owner approved Y as is; asked A/S higher: letters may now go up to the notch (only the loop part outside the heart is kept clear), tops aligned to Y where possible (A/S apex at x=0 limit +2.9 vs Y +4.7).
- File `heart35_ASSY.3mf` (4 objects on one plate). print_test 0 problems each. Not sliced (owner slices).

## 2026-11-20 (cloud) — hanging heart 35 with the owner's swallow
- Owner sent a swallow picture (transparent webp, kept out of git): `--shape-pic` replaces the main shape; preset `swallow_trail` = swallow up/right + 3 red hearts trailing behind the tail (big one top-left added by owner). Shapes placed one by one at full size.
- Files `heart35_swallow.3mf` and `heart35_swallow_set4.3mf`, print_test 0 problems. Not sliced: owner slices himself in Studio (faster for him).
- Swallow tail/wing tips taper under 0.7 mm (tips print slightly shorter), left as drawn.

## 2026-11-20 (cloud) — small hanging heart 35 mm (bird + 2 hearts)
- Owner: as a hanging piece the 65 is too big, about half; worried the drawings get spoiled. Options given (1 shape / 3 shapes / letter + shape); owner chose bird + 2 hearts.
- `coaster.py --picks bird_2hearts` (blue bird + 2 red hearts from his heart picture), 35 mm, 0.6/0.6/0.6, rounded edges, small loop. print_test 0 problems. CLI: 1 = 16 min / 3.8 g; 4 on a plate = 28 min (7 min each). Files `heart35_bird_2hearts*.3mf`.
- Left: owner prints (set of 4 recommended); then letter/name version for selling.

## 2026-11-20 (cloud) — first real print feedback -> heart v2
- Owner printed `coaster_heart65.3mf`: nice overall, but from the back the drawings barely show (wrong for a hanging heart), thinner TPU = clearer, smooth-plate face came out glossy, outer edges too sharp.
- `coaster.py --layers 0.6,0.6,0.6 --round 0.6` -> `coaster_heart65_v2.3mf` (1.8 mm, drawing centred, rounded edges). `print_test` 0 problems, CLI 30 min / 7.8 g (owner's GUI was ~1.8x the CLI on v1). v1 kept.
- Stale `cad/out/bambu/<name>` folder gave bogus slice numbers twice (14h55m, 1h03m/27 g): delete it before re-slicing.
- Left: owner prints v2; idea: print v2 on the smooth plate so the back is glossy too (top stays lined unless ironed).

## 2026-11-20 (cloud) — PRINTER ARRIVED: first print = heart coaster 65
- Owner sent `coaster_heart65.3mf` from Bambu Studio to the H2D. Pre-print check asked for a cold pull before TPU and flagged unknown filaments in the AMS mapping (spools without RFID). Advised: cold pull on the right nozzle from the printer's maintenance menu, set the AMS slots to PETG + colours, dry the clear TPU. CLAUDE.md updated (printer here).

## 2026-11-20 (cloud) — heart coaster 65: owner's Studio says 1h02m (CLI said 35 min), time options
- Owner's Bambu Studio (GUI) slice of `coaster_heart65.3mf`: 1h02m / 11.66 g, TPU right nozzle, 3 PETG left. CLI says 35 min: GUI/CLI about 1.8x for this TPU + nozzle-switch job (cause not confirmed: TPU profile chosen in the GUI, start sequence, nozzle heat-up).
- CLI comparison: 1 heart 35 min; 1 colour PETG 26 min; 0.28 layers 26 min; 4 hearts on a plate 1h26m (22 min each, file `coaster_heart65_set4.3mf`); 4 hearts 1 colour 1h17m. One CLI run gave a bogus 14h55m / 526 g, re-run fine.
- Left: owner slices the set of 4 in Studio to calibrate; check his TPU profile (Bambu TPU 95A HF vs generic).

## 2026-11-20 (cloud) — heart coaster 65: upper shapes enlarged into the lobes
- Owner asked to fill the empty top. `fill_top` grows each upper shape (up to 1.6x, small ones capped at 55% of the biggest) and shifts it up/outward, gaps >= 1.3 mm. `print_test` 0 problems, slice 35 min / 11.9 g. File replaced.

## 2026-11-20 (cloud) — heart coaster 65: drawings from the owner's heart picture
- Owner: my re-packed shapes had broken edges; keep my heart + loop, take the drawings from his ChatGPT heart picture (not in git).
- `coaster.py --heart 65 --heart-art PIC`: trace without buffer passes (they made beaded edges), shapes 65% / places 85%, gaps >= 1.4 mm. `print_test` 0 problems, slice 35 min / 11.9 g. Replaced `coaster_heart65.3mf`.
- Render tip: draw the TPU as a plain slab, else the pocket walls flicker and the edges look jagged.

## 2026-11-20 (cloud) — heart coaster 65 mm with hanging loop (test size)
- Owner: smaller heart for the first test, same drawings, loop in the top notch (owner's mark) to also use it as a hanging ornament.
- `coaster.py --heart 65`: 12 shapes re-placed inside the heart at 43%, thin parts fixed (butterfly antennae merge at this size), loop hole 3.6 x 5 clear of the lobes. `print_test` 0 problems. Slice 38 min / 12.6 g. File `cad/print_files/coaster/coaster_heart65.3mf`.
- Left: owner's look; for selling, 85 mm or more (a glass base does not sit on 65).

## 2026-11-20 (cloud) — clear TPU coaster with PETG drawings inside (new product)
- Owner: Ø95 x 3.0, clear TPU + PETG drawing sealed mid-layer. My hand drawings rejected ("ugly"); owner made the art with ChatGPT from my 2D prompt (prompt in `cad/coaster/README.md`, picture kept out of git).
- `cad/coaster/coaster.py` traces the 3 colours -> 3MF: TPU 1.6 / PETG 0.6 / TPU 0.8, TPU nozzle 2, PETG nozzle 1. 12 shapes, edge margin 3.5 mm, nothing < 0.7 mm. `print_test` 0 problems.
- CLI slice (0.20, 100% infill, tower): 1 = 58 min / 29 g; 4 on a plate (`coaster_birds_set4.3mf`) 2h58m / 107 g = 45 min each. Files in `cad/print_files/coaster/`.
- Left: owner opens in Studio, set price (sheet not in this session), real print when the H2D arrives (TPU clarity, TPU-PETG bond untested).

## 2026-11-20 (cloud) — bookmark: fewer visible lines (owner's aim), ironing timed
- Hilbert top pattern rejected (+11 min, no fewer lines). Advice: smooth PEI for the back, infill_direction 0 (top lines along the weave grid), silk thread.
- `bookmark_iqra` at 0.16: infill_direction 0 = 55 min; + ironing all top surfaces = 1h25m (+30 min); ironing topmost only = 57 min (crests only, little effect).

## 2026-11-20 (cloud) — bookmark with stitched «اقرأ وارتقِ»: single file
- `bookmark.py --text` (letters in `cad/bookmark/stitch_text.py`) -> `cad/print_files/bookmark/bookmark_iqra.3mf`, one piece, 2 slots (white + red default), 0.16. Overlap 0, watertight, `print_test` 0 problems. Slice PLA + tower 20: 57 min / 14 g.
- Left: owner opens it in Studio; text not yet in the 4-options file (owner asked for one piece only).

## 2026-11-20 (cloud) — bookmark: stitched text "اقرأ وارتقِ" preview (not in the file yet)
- Owner chose the text and the stitched look. Hand-drawn one-stitch-per-cell Kufi-style letters (auto-rasterised fonts were unreadable at 11 cells), vertical, reading top -> bottom, between two stitch lines moved to cols 5 / 19; alef 16 mm tall. Preview in the 4 colours sent (scratch, not in git).
- Left: owner's OK (reading direction, kasra left out), then add to `bookmark.py` and regenerate both 3MFs.

## 2026-11-20 (cloud) — bookmark: all 4 colour options in one 3MF (0.16)
- `bookmark.py --options` -> `cad/print_files/bookmark/bookmark_4_options.3mf`: 4 separate objects, 7 slots (colours from stock), layer 0.16; owner deletes what he does not want. New `threemf.write_bambu_3mf_multi` + `widen_filaments` (more than 4 filaments).
- `bambu_slice.py`: rebuilds the flush matrix n x n when more than 4 filaments (CLI failed "Flush volumes matrix do not match"). Slice: all 4 = 4h07m / 60 g; one alone 0.16 = 54 min.
- Left: owner opens it in Studio (7-slot file not yet opened in the GUI), picks options, tassels.

## 2026-11-20 (cloud) — bookmark print times (CLI, PLA, tower 20 mm)
- 1 bookmark (2 colours): 0.12 1h14m / 15 g, 0.20 41 min / 14 g. 2 on one plate, 4 colours: 0.12 2h42m / 32 g, 0.20 1h33m / 30 g. 2 on one plate, same 2 colours: 0.12 2h24m, 0.20 1h21m. At 0.16: 1 = 54 min, 2 different = 2h02m, 2 same = 1h47m.
- Two different colour pairs on one plate is slower than two separate prints (4 colour swaps per layer): batch same colours together.

## 2026-11-20 (cloud) — bookmark: 4 colour options from stock (owner's sheet)
- From the stock sheet (PLA family only, prints together): 1 PLA+ White + Silk Red/Gold, 2 PLA+ Black + Silk Gold, 3 PLA+ White + Silk Blue/Green, 4 Wood PLA + PLA+ Red. Shaded previews sent (scratch, not in git). Rose Gold on white dropped: too pale.
- Left: owner's pick; then regenerate the 3MF with those default colours.

## 2026-11-20 (cloud) — tatreez bookmark (new product idea, owner's reference picture)
- Owner sent a picture of an embroidered thobe-shaped bookmark (third-party shop photo, kept out of git) and wants it to look like real embroidery, colours swappable.
- New `cad/bookmark/bookmark.py` (own parametric pattern, nothing traced): 50 x 170 mm, part `fabric` (slot 1, plate 1.2 + aida weave 0.16) and part `stitches` (slot 2, X stitches made of two rounded threads, top one lifted 0.25 at the crossing; crests thinner than 0.7 mm removed). File `cad/print_files/bookmark/bookmark.3mf`.
- Checks: both parts watertight, overlap 0, `print_test` 0 problems (thin-feature note = 0.02 mm2 rounding slivers). CLI slice PLA + tower: 0.20 41 min / 14 g, 0.12 1h14m / 15 g, 0.08 1h34m. The CLI needs 4 `--filament` slots for this 3MF (2 slots -> "Failed slicing").
- Left: owner's look at the 3D file in Studio, layer choice (0.12 recommended), optional name under the pattern, silk thread filament, price (sheet not in this session). Not print-tested.

## 2026-11-23 (cloud) — owner: stand without the leg module: threaded feet at the bottom corners (built, not printed)
- Owner asked whether the box can stand without the kickstand (it cannot: 14 mm deep slab, tips at about 4 degrees), then proposed feet at the corners and finally "the foot itself threaded, no separate screws". Built `cad/thread_feet.py` + `"stand": "thread_feet"` (`make_lit_box(feet=True)`): two bosses D16 (z 1-10) at (+-(size/2 - 25), outer bottom edge + 20 mm) with a threaded hole, two feet = rod D14 + ball tip (axis 60 mm perpendicular to the back, the ball's lowest point is exactly on the table) + stud M11 x 3 (45 degree flanks, 0.3 clearance, 9.5 mm engaged), printed standing (flat tip down, stud up), made with manifold3d twisted extrusions (right-hand thread).
- Checks: foot / box watertight, stud fully inside the hole tool, box vs studs 0 mm3, feet lowest point 0.001 mm above the table, `print_test` of the foot 0 problems (box: the old ledge overhang flag). Slice: box + 2 feet 2h32m / 86 g (CLI, +30 min vs the kickstand set: tall feet). Section drawing `cad/plaque/thread_feet_section.png`. Files `cad/print_files/nightcap_200_feet/`. NOT checked in Fusion (helical threads); printed M11 coarse thread unproven: print `thread_test_block.stl` + one foot first.
- Left: owner's yes / no on this variant, hardware photos (screws for the plaque fixing), first print of the coupons.

## 2026-11-23 (cloud) — nightcap plaque at 150 mm: time; nut keep centred on the real frame ring
- Owner asked how long the complete 150 set takes. Built `example_ar_gpt_nightcap_200.json` with `"size": 150`: plaque CLI 2h19m - 2h22m / 56 g, box + leg + module + pin (one plate) 1h32m / 63.6 g, total about 3h53m / 120 g (200: about 5h30m). CLI only (Studio's GUI was 1.5 - 1.8x longer on the small coaster test: treat 150 as 4 - 6 h in Studio until measured).
- Found a 0.19 mm2 light pinhole at each nut at 150: `fix_points("topbottom")` used the 12-unit band centre, the real frame ring is 10.3 units; now centred on the ring (200: y 96 -> 96.57). Re-checked 150 and 200: 0 uncovered opening, watertight, interference with the box 0, `print_test` 0 problems; 200 files in `cad/print_files/nightcap_200/` regenerated. No 150 print files committed yet.

## 2026-11-18 (cloud) — frame bridges: 2 on top + 2 on the bottom, nuts moved into the top / bottom band (owner)
- Owner asked what the dark spots in the lit frame are (6 bridges + 2 nut keeps) and chose 2 bridges on the top band and 2 on the bottom; asked why the nuts cannot go inside the field. Answer: the plate base is only 2.4 mm, a blind pocket would leave 0.6 mm front skin and the M2 screw length does not fit (M2 x 14 pierces it, M2 x 12 engages 0.4 mm of the nut); in the frame band the 1.8 mm frame cap hides the through pocket.
- New `"fix_layout": "topbottom"` (+ `"fix_count": 2 | 4`): nuts at (-0.2 size, +band centre) and (+0.2 size, -band centre) (200: (-40, 96) and (40, -96)); the other two places are plain 2.4 mm bridges. `FIX_MODE` global, `fix_points()` and the frame-glow keep zones follow it; the box posts follow `fix_points()` (post found at (-40, 96) and (40, -96) in the mesh). Sides left / right of the frame now glow without any gap; the LED strip along the left / right walls is no longer cut by the posts (top / bottom walls still are).
- Checks: 4 meshes watertight, 0 uncovered opening, 21 base pieces, `print_test` 0 problems, interference with the box 0. CLI slice of the plaque 3h29m / 94 g (second run 3h33m; the file of the previous step gave 2h56m once and an absurd 185 h once: the CLI is noisy). Left: owner's hardware photos (nut / screw), Studio check of the 0.4 mm outer rim.

## 2026-11-18 (cloud) — mechanics re-checked in Fusion (owner's request) + chamber clearance +0.2
- Built an independent B-rep model in Autodesk Fusion (cloud session, `cad/fusion/verify_kickstand.ts`, STEP `cad/fusion/kickstand_check_200.step`): pocket block + module + leg + pin + M2 nut / screw / post of the 200 box. Fusion interference / min-distance agree with the mesh checks: module slide 0 (0.07 mm3 detent bump), leg 0 at 0-24 degrees, 4.22 mm3 at 26 (stop first touches at 24.0 degrees), pin 0, M2 fixing 0 (nut pocket gap 0.15, screw hole gap 0.2).
- Finding: the flange rested on the lip with 0 clearance and only 0.2 mm slack behind (printing +0.1 would bind). `kickstand.py`: `CH_TOP = MOD_T + 0.4` (pad top 6.9). Regenerated the box / kickstand files for glow_cap 150 / 200 / 280 and nightcap_200; mesh checks unchanged (interference 0).
- Fixing length (from the model): 200 = M2 nut + M2 x 14 screw (post 8 mm, hole 2.4, pocket af 4.3); 280 = M3 x 16 (post 9, hole 3.4, pocket af 5.8). Owner's nuts / screws: photos pending. Fusion verifies geometry only, not printer tolerance: a printed coupon is still needed.

## 2026-11-18 (cloud) — nightcap plaque v3: the frame glows (owner), cable = 3.4 mm slit
- Owner's decisions: frame should glow ("خليه يضوي أفضل"); big-opening question settled (this plaque has none, widest 14.8 mm = bear body); cable slot: no plug through it, just a 3 mm full slit; hardware photos (nuts / screws) coming; wants the mechanics re-checked in Fusion.
- Correction of my earlier statement: the glow box slot was 10 x 4.5 mm (the 14 x 8 mm was the train tray). Now `make_lit_box(glow=True)` has a 3.4 mm slit at the bottom-wall centre from z = 3 to the rim (checked by probing the mesh: no wall at x = 0 for z >= 3.5, wall intact at x = 2.5).
- `"frame_glow": true` (glow_cap): opening under the frame ring; base kept around the 2 nut pockets (r = pocket + 1.8 mm) and 6 bridges (4 corners + top / bottom middle, 3.6 units). Opening area 4387 -> 8691 mm2, uncovered 0, base pieces 23, watertight, `print_test` 0 problems, interference with the box 0. Base is thinner now: plaque slice 2h56m / 93 g (was 3h34m / 101 g). The 0.4 mm outer rim of the base around the frame opening is only one extrusion line wide: check in Studio that it is not dropped.
- Left: hardware photos -> decide fixing, Fusion verification of box pocket / module / leg / pin, real print of the coupon.

## 2026-11-14 (cloud) — torso pen holder: crane back to blue (owner's decision)
- After the fixes the yellow-crane version sliced 5h41m / 114.1 g. Owner then asked for the crane in blue: whole crane (mast on the pedestal included) in slot 1 with the torso; buildings + name yellow, pedestal black, no printed gloves. Both names built at 100 mm, files not in git.
- Slice (0.28, 8 %, 2 loops, tree supports, tower 30 mm): 5h53m / 116.7 g; Bambu Studio: 3 overhang regions without support. Not print-tested, no price (sheet not in this session).
- Left: owner's final OK, real filament colours from stock, price sheet for the cost.

## 2026-11-14 (cloud) — torso pen holder: owner's two marks fixed (jib tip, specks above the right building)
- Owner circled the blue jib end of the crane and small yellow specks above the right building. Crane outline widened over the top of the jib (to -94.5 deg, up to z 28-31.5, threshold 2.4 mm) -> whole crane yellow; building parts under 3 mm3 dropped and the right wedge starts at -49.2 deg (plate tip sliver gone). Both names rebuilt; re-sliced (time in the next entry / chat). Files not in git.

## 2026-11-14 (cloud) — torso pen holder: tower crane coloured too
- Owner asked for the tower crane as well. Whole crane (mast on the pedestal + the part in front of the jacket, z 21.5-34) moved to slot 3 with the buildings and the name (yellow); colour not specified by the owner, yellow chosen to keep 2 colours per layer. Crane top = torso inside a traced angle / z outline (-150..-104 deg) and more than 2.6 mm outside the back-side radius, largest piece only. Both names built, files not in git.
- Slice (same fast settings, tower 30 mm): 5h42m / 114.2 g (without the crane colour 4h50m / 106.6 g). The crane keeps colour swaps running up to z 34. Bambu Studio: 3 overhang regions without support. Not print-tested, no price.
- Left: owner's OK on crane colour, real filament colours, price sheet.

## 2026-11-14 (cloud) — torso pen holder: owner went back to example 3 + coloured buildings
- Owner's choice: example 3 (torso blue, pedestal black, name yellow) with the buildings coloured too; no printed gloves. Built for both names at 100 mm: slot 1 torso (crane above the pedestal stays blue), slot 2 pedestal + crane mast, slot 3 buildings + name. Files not in git.
- Slice (0.28, 8 %, 2 loops, tree supports, tower 30 mm): 4h50m / 106.6 g (example 3 without the buildings was 4h18m; single colour 3h56m). Bambu Studio: 3 overhang regions without support. No price (sheet not in this session). Not print-tested.
- Left: owner's OK, real filament colours from stock, price.

## 2026-11-14 (cloud) — torso pen holder coloured like the owner's reference render (blue / black / yellow)
- Owner sent a render: blue jacket, black pedestal, black gloves, blue crane, yellow buildings and name. Built at 100 mm for both names (3 slots: 1 blue = torso + crane mast, 2 black = pedestal + gloves, 3 yellow = buildings + name). Files not in git.
- How: gloves = two traced front outlines (right fingers x 23-38 / z 53-64.5, left glove + cuff bands x -21..-3 / z 45-58) as a 1.6 mm skin; buildings / crane mast = pedestal relief above the local wall surface (unrolled radius map from sections every 0.5 mm, wall = 10th percentile per angle, running minimum, +0.45 / 0.7 mm) inside angle wedges (-164..-132.8, -132.5..-124.8, -50.5..-21.5).
- Slices (0.28, 8 %, 2 loops, tree supports, tower 30 mm): as the picture 7h30m / 141 g; crane mast on the pedestal black instead of blue 6h27m / 131 g. Reference: one glove only + name 5h15m; colours only on the pedestal about 4h20m; single colour 3h56m. Three colours in the pedestal layers and gloves up to z 64 are what costs the time.
- Left: owner's decision between the full-colour print and the faster variants (gloves painted by hand); real filament colours; price sheet.

## 2026-11-14 (cloud) — torso pen holder: visible hand in the pedestal colour (owner's request) costs about 1 h
- Owner wants the hands in the pedestal colour. In this sculpt the arms are crossed: only the four fingers of one hand show (front, x 23-38, z 53-64.5 at 100 mm); the other hand is hidden. Hand part = torso x prism of a traced finger outline (front only, y < -15) minus a core 1.6 mm under the surface (voxel erosion) -> a 1.6 mm coloured skin, 1.8 cm3, one body.
- Slices (same fast settings, tower 30 mm): 2 colours (torso / pedestal + hand, name in torso colour) 5h20m / 120.4 g; 3 colours 5h15m / 116.4 g. Without the hand colour it was 4h18-4h23m, single colour 3h56m. The hand makes swaps (and the tower) run up to z 64.
- Left: owner decides: printed hand colour (+~55 min) or paint the fingers by hand; real colours; final files for both names.

## 2026-11-14 (cloud) — torso pen holder 100 mm: 2 / 3 colour examples and their time
- Owner asked how much time 2 or 3 colours add, with examples. Three example 3MFs via `threemf.write_bambu_3mf` (parts cut with `manifold3d`: name inlay 0.5 mm deep + 0.8 proud, pedestal / torso split by a plane at z 21.5): (1) body + name, (2) torso + pedestal, name in the torso colour, (3) torso + pedestal + name. Rendered side by side for the owner. Files not in git.
- Slices (PLA Basic x4 slots, 0.28, 8 %, 2 loops, tree supports, prime tower 30 mm at x 215): (1) 4h22m / 105.8 g, (2) 4h23m / 106.0 g, (3) 4h18m / 102.1 g; single colour was 3h56m / 100.5 g. So +22-27 min whatever the number of colours, because swaps happen only in the ~25 layers of the name (the pedestal / torso change is one swap). `--nozzle-map 1,2,1,1` gave the same 4h23m (two-nozzle gain not visible in the CLI estimate).
- Left: owner picks the example and the real colours from stock; then final files for both names + price.

## 2026-11-14 (cloud) — torso pen holder: 100 mm with the pedestal, two gift copies with a raised name
- Owner: gift for a cousin, 100 mm with the pedestal, the name must be on it, two copies (two names; names and files stay out of git). The Meshy pedestal has an empty name plate on the front (about 56 degrees wide, z 7-20.5 mm at this size) between a crane and buildings.
- Built at 100 mm: 92.9 x 90.6 x 100, wall 2 mm, floor 3 mm, opening ~41 mm, depth 80 mm, 125 cm3, one body. Name = Baloo Bhaijaan (`shape_run`, font `ar_name`), fitted in 38 x 6.6 mm, raised 0.8 mm, wrapped on the measured plate radius profile (the plate is not a true cylinder: 40.7 mm in the middle, 41.5 at the ends).
- `print_test`: same islands / overhangs as before, all from the original sculpt (arms, pedestal decor) -> tree supports. Slice (PLA Basic, 0.28, 8 % infill, 2 loops, tree supports): 3h56m / 100.5 g each; Bambu Studio: 3 overhang regions without support. No price (sheet not in this session). Not print-tested.
- Left: owner's OK on the preview, filament / colour, price sheet for the cost.

## 2026-11-14 (cloud) — torso pen holder: time-reduction trials (owner: 7h25m is far too long)
- Rebuilt a true 110 mm version (102 x 100 x 110, wall 2 mm, opening 45 mm, depth 88 mm, 160 cm3). Slices, PLA Basic, tree supports: 0.20 = 5h18m / 119 g; 0.28 = 4h53m; 0.28 + 8 % infill + 2 loops + 3 top/bottom = 4h38m / 122 g; 0.20 without supports = 4h29m; lean walls / infill alone = 5h04m; mesh simplified 0.15 mm = no gain (5h25m).
- Finding: time follows grams and size; settings give only ~40 min. Supports cost ~50 min. Parallel `bambu_slice.py` runs overwrite each other's `out/bambu/process.json` -> slice one at a time.
- Left: owner's decision (accept ~4.5 h at 110, go smaller, or drop / change the pedestal); not tried: thinner wall (1.2 mm), 0.6 nozzle.

## 2026-11-14 (cloud) — Meshy torso hollowed into a pen holder (130 mm, 2 mm wall)
- Owner: height 130-150 is fine, walls 2 mm. Scaled 75 -> 130 mm (120.8 x 117.7 x 130). Outer mesh repaired with `pymeshfix`; cavity built from a 0.4 mm voxel grid (2 mm inside the surface, 3 mm floor, grows at most ~40 degrees going down from the collar opening, so it needs no inner support) and subtracted with `manifold3d`; underside flattened. Scripts were one-off (scratchpad), model not in git (third-party).
- Result: one body, opening ~53 mm, depth 105 mm, 252.9 cm3 (solid was 790). `print_test`: cavity alone 0 overhangs; whole model = overhangs / islands of the ORIGINAL sculpt (hanging arms / elbow, shoulders, pedestal panels) -> needs tree supports outside.
- Slice (PLA Basic, 0.4, tree supports, one colour): 7h25m / 175.3 g; Bambu Studio warns of 5 overhang regions that got no support. No price (sheet not in this session). Not print-tested.
- Left: owner's choice of height (110 mm is about 5.5 h by area scaling, not sliced), filament, then re-slice + price.

## 2026-11-14 (cloud) — owner's Meshy torso "pen holder" 3MF checked: NOT hollow
- Owner uploaded a Meshy AI torso (prompt asked for a hollow pen holder) and asked to check whether it is hollow. File not in git (third-party).
- Result: 69.7 x 67.9 x 75 mm, 1.3 M faces, volume 151.7 cm3 = fully solid; horizontal slices at 19 heights and two vertical cuts show no cavity and no opening at the neck. Mesh not watertight, 803 fragments (801 tiny), one 19 k-face loose patch near the base.
- Left: owner's answer on final height (75 mm is too short for pens) and OK to carve the cavity ourselves (boolean pocket from the neck) + repair, then `print_test` and `/3d-cost`.

## 2026-11-14 (cloud) — nightcap plaque v2: GPT-style row of 4 boxes, icons + values only, cap clear of the frame
- Owner: the GPT render's boxes look better; remove the label words (keep icons), lower the bear so the cap does not touch the frame line. New `"row_boxes": true` in `layout_gpt` (`_gpt_row_boxes`): 4 portrait boxes in one row (date, weight, length, time; icon on top, number big + unit small, date = day/month + year), everything above shifted down 22 units (`upper_dy`), traced 2 x 2 boxes / icons / bottom heart dropped; bear 116 x 84.
- Checks: 4 meshes watertight, 0 uncovered opening, base islands 20 (smallest 7.8 mm2), widest bridge 14.8 mm, `print_test` 0 problems (1 note: strokes under 0.7 mm somewhere in the raised text / details), interference with `glow_box_200.stl` 0. Slice: plaque 3h34m / 101 g (was 3h40m). Units (كغم / سم / ص) kept; the label words are gone.

## 2026-11-14 (cloud) — boy's plaque: nightcap bear (owner's GPT flat picture) on the new cloud, 200 x 200, 4 AD-PETG slots
- Owner sent a GPT render with a bear in a night cap, asked for the bear like it, 4 colours and 200 as the base size. Stock sheet uploaded to the git-ignored `cad/config/filament_prices.xlsx` (prices / stock stay out of git): the owner has translucent light blue AND translucent blue, so the bear gets two translucent blues like the picture.
- `cad/poses/nightcap_export.py <flat.png>` writes the pose `nightcap` into `poses.json` (body = light blue, cream = muzzle / cap band / pompom, navy = outline / eyes / nose). `layout_gpt` got `"bear_details": "twoblue"` (body -> 4th slot, outline -> main slot, white parts cut out, 0.1 / -0.05 buffer against vertex-touching edges) and theme `gpt_nightcap`; glow_cap keeps this theme for the preview / 3MF colours.
- Checks (`example_ar_gpt_nightcap_200.json`): 4 meshes watertight, `check_plaque.py` 0 uncovered opening, 20 base pieces (smallest 15.2 mm2), widest bridge 14.1 mm, `print_test` 0 problems, interference with `glow_box_200.stl` 0 mm3. Slices (CLI, 4 `--filament`, Basic + 3 Translucent): plaque 3h40m / 101 g, box set 2h01m / 90.5 g. Files in `cad/print_files/nightcap_200/`. Not print-tested. Left: owner's marks on the preview, real name / values, LED strip perimeter test.

## 2026-11-14 (cloud) — merged branch `claude/adoring-galileo-un5tms` (wedding session, 8 Nov: new cartoon cloud + GPT layout) into main
- Owner remembered "the cloud shape was changed in some conversation": it was the session "تصميم لوحة عرسان" (session_01WCFcYzEbZE81uDQvJHdFtQ), commits of 8 Nov on that branch: `"cloud": "real"` (owner's 5-lobe cartoon cloud, `cloud_w` / `cloud_h`), `"layout": "gpt"` (sleeping teddy on the cloud, `example_ar_gpt_blue.json`, our own teddy poses, glow_cap mode), balloons layout, wedding heart plaque tools.
- Merge: only `WORKLOG.md` and `requirements.txt` conflicted (kept both sides / `networkx`). Re-ran the generator after the merge: original plaque, glow_cap + box + kickstand (one plate) and the new `gpt` layout in glow_cap mode all build without errors. Not re-sliced; not print-tested. Left: build the lit set (plaque + existing box + kickstand) for the `gpt` layout and check it against the box.

## 2026-11-11 (cloud) — Petra (Treasury) wall art 200 x 200 with `zt_forge.py`
- Owner's judgement: a 300 x 200 scenery plaque (7.5 h) cannot earn its print time -> ready-made scenery is content only, not a product. Time follows grams (~6.7 min/g at 0.08): dark pictures with a black background are the fast ones.
- First prompt (flat linocut style) gave two images the owner disliked (my prompt's fault). Second prompt (realistic, candle-lit, like the Jerusalem image): GPT image chosen; the Gemini image is not the real facade. Lanterns removed by fading the ground below the steps to black.
- Final: black, Walnut PLA, PLA+ orange, PLA+ yellow; base 0.64 / top 1.6; swaps at layers 8 / 13 / 17; dE 7.9; STL closed, 34.0 cm3. Hex / TD of all four are guesses (wood-filled filament: opacity and 0.4 nozzle at 0.08 layers unproven). Slice (PLA Basic, one colour, 0.08, no swaps / tower): 4h59m / 41.9 g; `print_test`: 0 problems (note: details thinner than 0.7 mm). The two rejected flat images sliced 4h03m (Gemini) and ~4h28m (GPT). Outputs in `cad/out/hueforge/petra_final*` (not in git).
- Left: owner's OK, photos of the spools for real colours, centring the facade (black strip at the bottom), 0.12-layer trial.

## 2026-11-11 (cloud) — Kromacut tried on the horse picture (owner's request) + thinner version of ours
- Owner pasted a Kromacut plan with 27 colours / a swap every layer (not printable with 4 AMS slots). Kromacut = open-source web app; `npm ci` of its repo was blocked here, so the live web app was driven with Playwright (headless): horse 1000 x 667 px, 0.3 mm/px, 0.08 / 0.16, Auto-paint with a 4-filament profile (black, blue, cyan, white, our TD guesses), defaults otherwise. Its 3MF download hung; STL downloaded.
- Kromacut result: 300 x 200 x 1.36 mm, swaps at layers 2 / 6 / 11, black only in the first layer -> the horse comes out BLUE (also in its own preview). Colour error vs the picture with our model: Kromacut 24.8, ours 9.6. Slice (0.08, 100 %, PLA, one colour): 6h52m / 54.0 g. Its settings were not tuned.
- Ours thinner (base 0.64, top 1.6 instead of 2.4; swaps 8 / 9 / 13; dE 10.9 vs 10.5): 7h24m / 75.0 g (was 9h06m / 82.2 g). STL closed. Base 0.48 / top 1.44 gives the same dE at low resolution (not built).
- Left: owner's choice (thin version / smaller size / 0.12 layers), print_test on the chosen file, real TDs.

## 2026-11-10 (cloud) — horse plaque 300 x 200 rebuilt from the Manus picture with `zt_forge.py`
- Manus's STL had the black horse HIGH (light) = wrong against its own picture, 4.8 mm thick, no swaps. Rebuilt in colour mode, base 0.64 / top 2.4: black, blue, cyan, white PLA+ (swaps at layers 8 / 9 / 15, dE 10.5). With 3 colours (no cyan) water and sky turn lilac (dE 12.9). STL closed, 66.7 cm3.
- Slice (0.08, first 0.16, 100 %, PLA Basic, one colour, no swaps / tower): 9h06m / 82.2 g (Manus's STL: 22h15m / 183.7 g). Cyan and blue hex / TD are guesses. Outputs in `cad/out/hueforge/` (not in git).
- Left: owner's decision on size (9 h is long; 200 x 133 untested), print_test, 4-slot 3MF with the swaps for a tower slice.

## 2026-11-10 (cloud) — owner's `horse_v3_300x200_experimental.stl` checked (STL only, no picture / colours / swaps)
- Heightfield 300 x 200, 0.64-4.8 mm (continuous heights, 901 x 601 grid), closed mesh, 149 cm3; 42 % of the area is above 2.4 mm. Edges of the reflection are ragged. Slice (0.08 Extra Fine, first 0.16, 100 %, PLA Basic, one colour, no swaps / tower): 22h15m / 183.7 g. File not in git.
- Left: the source picture + filament list (without them there is no swap plan), and a thinner rebuild (top 2.4) through `zt_forge.py`.

## 2026-11-10 (cloud) — Manus "HueForge demo pack" reviewed (owl / koi / horse images + guide)
- Pack = 3 AI source images (1920 px), a guide about HueForge modes, a layer-arithmetic checker and an owl STL that is only a brightness relief (no colour model, no swaps: not printable as a painting). Nothing sliced or calibrated there; nothing from it copied into git.
- The 3 images run through `zt_forge.py` at 200 mm with stock PLA+ (TD guesses): owl black+white (1 swap, layer 16) and koi black+red+white (swaps 8 / 11) look good; horse black+blue+white is weak (grey body turns black/white, sky lilac). All 3 STLs closed. Not sliced. Left: owner's pick of what goes to the first test prints.

## 2026-11-10 (cloud) — HueForge-style filament painting: tool brought into the repo + first real slice (Jerusalem wall art)
- Owner uploaded the handoff zip of a chat session (9 Nov). `cad/hueforge/` = `zt_forge.py` (image -> heightfield STL + simulated preview + swap layers) and `check_stl.py`, see its README. Images, STL, previews, research on the downloaded rose stay out of git (`cad/out/hueforge/`); price sheet copied to `cad/config/` (git-ignored).
- Dome of the Rock 200 x 200 regenerated: preview pixel-identical to the handoff, swaps #8 blue / #12 silk gold / #22 white, STL closed, 33.2 cm3. `print_test` on the 100 mm sample: 0 problems (note: details thinner than 0.7 mm).
- Real slice (0.08 Extra Fine, first layer 0.16, 100 % infill, PLA Basic, ONE colour so without the 3 swaps / tower): 200 mm = 4h40m / 40.9 g, 100 mm sample = 1h20m / 10.2 g (the chat's guess was 2.5-3 h and 45-60 min). Slicer warning "floating regions" on both = single raised pixels of the colour mode, not real islands.
- Fixed: `sparse_infill_density=100%` through the CLI needs `sparse_infill_pattern=zig-zag` too (this was the 0h00m failure of the entry below); `requirements.txt` now has `manifold3d`, `networkx`, `openpyxl`.
- Left: TD of PLA+ Blue and Silk Gold are guesses until a printed sample is photographed; a 4-slot 3MF with the swaps built in (for a slice with the tower); the thin cable right of the dome in the picture; time is long for the owner's taste (ideas: 0.12 layers, smaller size) - not decided.

## 2026-11-10 (cloud) — Maryam v4 (current): no ribs under the butterfly wings
- Owner noticed the smaller wings had no rib: the two upper wings were only 0.7 mm over the 20 mm rule (span 20.7; next widest openings 16.9). Owner: pick what fits, as long as it does not sag -> bridge limit raised to 21 mm in `rebuild_thick.py` (3rd argument), so no rib and no grid. v3 (one rib per wing, entry below) is superseded; `rebuild_thick.py 0.4 out 20` brings the rib back if the real print sags.
- Checks: 3 meshes watertight, `print_test` 0 problems, uncovered opening 0 mm2. Not re-sliced (time stays ~6h54m). Zip v4 sent to the owner (not in git). Left: real values for Maryam, prices, time decisions; bridge of 20.7 mm is unproven until the printer arrives.

## 2026-11-10 (cloud) — Maryam v3: grid under the butterfly wings replaced by one rib per wing (owner's choice)
- Only 2 openings were wider than 20 mm (upper wings, span 20.7). `rebuild_thick.py` now cuts ONE 1.4 mm base rib along the long axis (`vein`), spans after 10.7 / 11.4 mm. Supports instead of ribs were discussed and rejected (cap sits on a 0.4 mm ledge, PETG on PETG, scar on the light face).
- Checks: 3 meshes watertight, `print_test` 0 problems, uncovered opening 0 mm2. Not re-sliced (base changed by < 0.2 cm3; time stays ~6h54m). Zip v3 sent to the owner (not in git). Left: owner's OK, real values for Maryam, prices, time decisions from the entry below.

## 2026-11-10 (cloud) — why the lit 280 plaque takes ~7 h (owner: too long; compare Maryam with Yusuf)
- Same settings for both (PETG Basic white base + PETG Translucent caps, 0.24, tower): Maryam 6h54m / 194.5 g, Yusuf 280 6h11m / 201.7 g, Yusuf 200 3h46m / 108 g. Maryam +43 min = pink 52 g vs 28 g and more outlines (walls 72 vs 45 min raw, travel 69 vs 51).
- Where the time goes (both): the solid white base 280 x 280 x 2.4 (10 of 18 layers, about 60 %). One base layer (6) takes 43-46 min = slow bridge layer over the 2 sparse layers inside the base. Bambu's PETG Translucent profile is limited to 6 mm3/s (Basic 18, HF 25): all PETG Basic gives 5h53m (that is the 5h48m of 7 Nov), all PLA 5h41m.
- Tried on Maryam: 0.28 layer 6h41m, HF base 6h46m, both 6h26m (small gains). `sparse_infill_density=100%` via the CLI returned 0h00m (failed, not solved).
- Owner asked about the grid in the butterfly wings of the lit preview: these are the base ribs of `add_ribs` (openings wider than 20 mm get 1.4 mm ribs every 14 mm); they were in v1 too, the old preview did not draw them. Left: owner's choice (keep / one centre rib / none), and the time decision (size 200, real flow of his translucent filament, bridge layer).

## 2026-11-10 (cloud) — Maryam backlit plaque v2: Kitty line art thicker (owner: "سمّك خطوط وجه كيتي")
- New session had no picture / `G6.pkl`; owner uploaded his package zip (3 STL + 3MF + box). Layer shapes recovered by sectioning the STLs (`cad/maryam/recover_from_stl.py`; identical rebuild matches the old base area within 1 mm2, 22 pieces), then the whole Kitty line art (head, whiskers, eyes, bow outline, body: 4 pieces) grown 0.4 mm per side (`rebuild_thick.py 0.4`). Name, pills, decor, frame, nut pockets unchanged.
- Result: light opening under the Kitty lines 707 -> 1283 mm2. 3 meshes watertight, `print_test` 0 problems, opening not covered by a cap 0 mm2, base pieces 22 -> 29 (smallest 6.9 mm2). Slice (PETG Basic base + PETG Translucent caps, 0.24, tower x=287): 6h54m / 194.5 g vs 6h53m / 194.5 g for the old file with the same settings (the 5h48m of 7 Nov was with another filament profile). No price sheet in this session.
- Setup gaps found: `cad/requirements.txt` lacks `manifold3d`, `networkx`, `openpyxl` (installed by hand). Outputs sent to the owner as a zip (not in git). Left: owner's real values for Maryam (weight / length / time / date are still the picture's examples: needs the fonts path of `build_flat6.py` = the picture again, or a text-only patch), owner's OK on the look, translucent filament prices, Studio check. Not print-tested.

## 2026-11-08 (cloud) — Newborn plaque round C: balloons layout + 4 bear poses (original teddy, no third-party character)
- Owner wants the plaque improved (Etsy-style soft look) and a buyer-selectable bear POSE per order. He asked to copy Care Bears (cover picture) -> refused (trademarked character; badge removal / one colour does not change that); built our own original teddy instead: GPT sheet (prompt in `gpt_prompt/PROMPT_C_balloons.md`, pose sheet prompt in chat) -> `cad/poses/clean_bears.py` (one-colour vector) -> `export_poses.py` -> `cad/poses/poses.json` (sleep / cheer / balloon / star).
- New layout `"layout": "balloons"` + `"pose"` in `cad/newborn_plaque.py` (`layout_balloons`): teddy on top of a lower name cloud, 3 hot-air balloons, small clouds, stars, crescent, date badge as a pill, smaller footprint box; new themes `soft_blue / soft_green / soft_pink` (tan teddy). Example: `cad/plaque/example_balloons_sleep_ar.json`. Flat previews only; the GPT sheet / third-party pictures are not committed.
- Left: owner's marks on the previews; check thin lines (eyes, smile, ropes) at 150 mm; stock filament match for the soft colours; then glow_cap 3D, print test, slice.

## 2026-11-07 (cloud) — Wedding heart plaque: 3D built (plaque + heart box + kickstand), checks done
- Owner approved flat v3 ("ابني الـ3D"). `cad/wedding/build3d.py <flat.png> <out_dir>`: plaque 4 slots (opaque base 2.4 with openings under the cream field + ribs, translucent cream 1.2, gold 1.8, navy 1.8), 2 planted M3 nuts in the 9 mm frame at y=+48, heart box 285.6 x 269.8 x 14 (12 tabs, 2 posts, USB-C slot in the flat bottom wall, dovetail pocket), kickstand reused with `kickstand.OVERRIDE` (hinge at 0.79 of the box height so the pocket stays inside the heart; leg 213 mm). Design change decided by me: the heart tip is cut FLAT (38 mm foot) so it can stand: plaque 280 x 264.2.
- Checks: all parts watertight (needed manifold3d + closing buffers on box slabs / base), interference box vs module/pin/leg (0 and 23.5 deg) = 0 mm3, `print_test` plaque 0 problems, box = only the old ledge overhang flag at Z 8.5 (the old square box gives the same), leg/module = the known flange bridge. Slices (PETG Basic 0.24, price 4.263 JOD/kg because no price sheet in this session; translucent costs more): plaque (tower x=287) 4h49m / 134 g, box+leg+module+pin one plate (x 3..300, y 1.5..302) 2h26m / 111 g. `render3d.py` z-buffer renders. Not print-tested.
- Print files + renders stay in the scratchpad (silhouette traced from a GPT picture: not committed). Left: owner's view of the renders, real filament prices, Studio check of the plate, first print of module + leg + pin coupon.

## 2026-11-07 (cloud) — Wedding heart plaque: flat v3 from the owner's own clean flat picture (no banner)
- Owner marked v1 (lobes too pointed, rings not interlocked, flecks) and then sent his own clean flat picture (no banner, bigger rings, calendar icon, bottom heart). Agreed: use it as the base, NO "يوم الزواج" line (assumed, he did not object), frame rebuilt 9 mm wide (picture had 3 mm) so it can carry the box.
- `cad/wedding/flat_v3.py <flat.png> <out_dir> [--name1 --name2 --date --frame]`: heart outline + couple + veil + hearts + lines + rings + calendar traced from the clean colour masks (smoothed), names/date re-typeset with the real fonts, content auto-scaled only if it does not fit the wider frame (it fit at scale 1.000). Heart 280.0 x 279.9 mm. Pictures/preview stay in scratchpad (third-party).
- Left: owner's marks on v3, then 3D (layers: gold / navy / translucent cream; heart box + nut posts + kickstand), print test, slice. Nothing print-tested.

## 2026-11-07 (cloud) — Wedding heart plaque (backlit, same idea as the newborn plaque): flat 2D preview v1
- Owner sent 2 GPT pictures (backlit couple silhouette / lithophane photo). Agreed after discussion: start with the backlit silhouette version, heart plate 280 wide + NEW heart-shaped box (+ same printed kickstand), lithophane maybe later as an option. Colours planned: gold / navy / translucent cream.
- `cad/wedding/flat_v1.py <picture.png> <out_dir>`: heart outer measured from the picture (spline, mirrored), frame 48 -> 34 px, couple + veil traced (big shapes only), banner / hearts / lines / rings parametric, names + date with the real fonts. Picture and preview stay in the scratchpad (third-party).
- Left: owner's marks on the flat preview (rings are smaller than the picture because the heart tip is narrow, bottom lines short), then 3D (layers, heart box, nut posts, kickstand), print test, slice. Nothing print-tested.

## 2026-11-07 (cloud) — Maryam plaque: square 280 x 280 (fits the EXISTING box) + backlit (glow_cap) build
- Owner: keep the box as it is, change the plaque size -> plate 280 x 280 (r 28): butterflies / bottom sprigs moved out, sprigs stretched, pills 15 mm wider, same content. Backlit like the original plaque: opaque white base with openings, translucent pink (2 levels: fills 1.2, frame / Kitty lines / text / icons 1.8) and yellow (1.2) caps, frame has no opening, 2 nut pockets as in `fix_points`. 3 slots used (white opaque, pink translucent, yellow translucent), tower x=287.
- Checks: 3 meshes watertight (base needed a 0.12/-0.06 buffer to remove 3-4 vertex-touching edges), `print_test` 0 problems, opening not covered by a cap = 0 mm2 (no light leak), interference with `glow_box_280.stl` = 0 mm3, base pieces 22 (smallest 6.9 mm2). CLI slice (PETG 0.24, tower on, 4 --filament args): 5h48m / 194 g (price per kg is the plain PETG estimate, translucent costs more). Not print-tested.
- Scripts in `cad/maryam/` (picture + traces stay out of git, see its README). Thin lines (< 0.8 mm: Kitty outline, whiskers, small text) get no real opening, so they glow weakly. Left: owner's view of the lit preview, real filament prices, Studio check.

## 2026-11-07 (cloud) — Maryam plaque v3 flat (owner: v1 was bad; 3 colours only: white / ONE pink / yellow)
- Owner's marks on v1: broken leaf stems at the cloud corners, mess above the name and on Kitty's dress/heart, bow overlapping the clock text, sliver bottom-left. Fixed: pink = light+dark merged (frame, Kitty lines, text, icons are the same filament printed 0.6 mm higher), decor symmetric (left half mirrored), flowers / butterflies / leaf sprigs drawn parametric from measured px (traced leaves merged), pink under the yellow parts (no white halo), slivers near the frame dropped. Scratch only (picture + Kitty character stay out of git). Left: owner's marks on v3, then 3D (z levels, 3 slots), print test, slice; date 12/03/2024 and values are the picture's examples.

## 2026-11-07 (cloud) — Maryam Hello Kitty plaque (personal gift, NOT for sale): flat preview from the owner's GPT picture
- Owner's GPT zip was a mess (wrong letters "الورن"/"الاريخ", digits reversed, no eyes, non-watertight, 245 x 280). Owner confirmed: gift, wants this design. Rebuilt from the GPT picture (1450 x 1085) following `3d-picture-to-cad`: colour segmentation (white / light pink / dark pink / yellow), plaque 245 x 280 (frame 11 mm, r 28), pills parametric, name/labels/values with the real font, icons from the generator, dark pink kept only for Kitty + bow (elsewhere it was 3D side-wall shading), thin lines buffered to >= 0.7 mm.
- Flat preview + overlay shown to the owner; scripts and picture traces stay in the scratchpad (third-party character/picture: NOT committed). Left: owner's marks, then 3D (z levels, 4 filament slots: white / light pink / dark pink / yellow), print test, slice. Date 12/03/2024 and values are the picture's examples.

## 2026-11-07 (cloud) — kickstand: everything on ONE plate (owner: all parts in the same print)
- `glowcap_all_<size>.3mf` = box + leg + module + pin on one plate (replaces `glowcap_box_*` / `glowcap_kickstand_*`). Foot narrowed 40 -> 28 mm (`FOOT_W`) so the leg fits the 32 mm strip above the 280 box (bed 320 in y); pin in the right strip (x <= 300; left nozzle reaches ~305). Slices OK (the CLI needs one `--filament` per slot, 4 for these 3MFs; with a single `--filament` it fails with ZFiller errors): 280 2h57m/145 g, 200 2h01m/91 g, 150 1h32m/63 g (PETG, 0.24). 280 is tight (1.5 mm from the front edge): verify in Bambu Studio.

## 2026-11-07 (cloud) — removable printed kickstand built for the backlit box (owner: "ابني", no brass inserts)
- New `cad/kickstand.py` + `make_lit_box(..., kick=True)`: box gets a pad (back panel thickened to 6.7 mm inside, +6.5 cm3) and a blind dovetail pocket in the back (lips 2.5 mm, chamber behind, two entry windows, 2 detent dimples, floor 2 mm = no light leak). Module (30 x 28 x 17.7) enters through the windows and is pushed UP 10 mm: the leg pushes the module up, so the load cannot unlock it. Two ears + stop bar (touches the leg at 24 degrees), snap pin (head + slit prongs), leg 232 x 12 x 4 with barrel + 40 mm foot flush with the bottom edge. Print-in-place hinge dropped: the leg would hang in the air when printed flat -> separate printed pin instead (still no metal).
- Checks (`trimesh`+manifold): all parts watertight, module/leg/pin vs box 0 mm3 at 0-23.5 degrees, stop collides at 26 degrees, pin vs leg/module 0, sliding-in detent interference 0.06 mm3. `print_test`: leg and pin OK, module only the 8 mm bridge between the flanges, box only the old plate-ledge overhang at Z 8.6 (existed before). Slices (PETG, 0.24, 280): box 2h30m/131 g, leg 23m/10 g, module 19m/4.5 g, pin 5m.
- Files in `cad/print_files/glow_cap/` (box + kickstand 3MF and STL for 150/200/280); old `back_leg_*`, `glowcap_box_and_leg_*`, `glow_box_noleg_*` removed; picture `cad/plaque/kickstand_renders.png`. Nothing print-tested: detent bumps (0.45 mm) and pin/barrel clearances are parameters. Left: owner's view of the renders, first print of module + leg + pin coupon, fix the pad over the LED strip layout if it collides.

## 2026-11-07 (cloud) — backlit box without any leg base
- Owner: remove the boss and screw hole, no base for the leg at all (leg to be decided later). `make_lit_box(size, glow=True, leg=False)` -> `cad/print_files/glow_cap/glow_box_noleg_{150,200,280}.stl` (watertight; boss/pocket/screw/cord hole gone, -794 mm3 at 200). Plaque fixing (2 planted nuts + 2 posts/screws) unchanged. The generator's default output and `glowcap_box_and_leg_*` still carry the leg boss.

## 2026-11-07 (cloud) — owner asked for the latest backlit (glow_cap) original plaque: image + files + gaps
- Added `cad/plaque/example_ar_glowcap_preview.png`. Latest files: `cad/print_files/glow_cap/` (plaque 3MF ar/en 150/200/280, `glowcap_box_and_leg_*.3mf`, `glow_box_*`, `back_leg_*`). Open: the leg hinge fix (bracket with ears + horizontal M3 pin + brass insert, leg +2.8 mm) was proposed on 2 Nov and is NOT in the code/files; nothing print-tested; owner's yes on the fix pending.

## 2026-11-06 (cloud) — Parametric one-piece automotive nameplate script
- `cad/nameplate_one_piece.py --name Omar --width 250 --out cad/out/x` (English names only, Pacifico font bundled): frame polygon + name, 3 layers extruded with manifold3d (body 10, name +6, LED channel cut from the FRONT, 3 mm x 5 mm, wire hole d=3 from the back). Output watertight by construction (checked), 1 body, `/3d-print-test` 0 problems.
- Frame outline is third-party/private: `cad/config/automotive_frame*.wkt` (git-ignored, copy by hand). Known limit: the traced frame still has the old name's banner outline (kept to stay one piece); the `_cut` variant is clean but leaves rods/wrench cut in 5-6 loose bodies. Fix = redraw the cut rods/wrench parametrically (not done). Not print-tested; no diffuser/rear cover yet.

## 2026-11-06 (cloud) — Reviewed owner's automotive nameplate zip (wrench+pistons+"Rabea", 297x250x28)
- Findings: A/B/C/E meshes not watertight (few open edges + pinch points from traced outlines, 8-17 bodies each), D/F/G fine, parts not at z=0, SCAD is symbolic (not matching STL), font Brush Script not bundled. Quick repair (normals, z=0) done in scratch; pinch points remain, so slicer test still pending.
- Agreed rule: quick repair first, rebuild only if needed (now in CLAUDE.md). Left: run cad/setup.sh + /3d-print-test + /3d-cost on repaired parts.

## 2026-11-04 (cloud) — BMW painter: 600 x 211 mm version in 3 interlocking modules
- Owner asked for the approved art at 600 mm, 3 mm body, exactly 3 modules with hidden joints. `cad/bmw_painter/modular.py <master_stl_dir> <out>` reads the approved model back, scales x2.0149, cuts at x=196 (between grille/lamps and front wheel) and x=452 (car tail / spray beams bases), adds rear sliding dovetails (tab 6 mm, 12 deg flanks, 0.25 clearance, vertical slide, gravity-seated, pads <= 1.8 mm outside the lines), rear tie bars for isolated bits, exports STL/3MF (art mirrored in X because modules print front face DOWN), validation.json; `render_modules.py`, `drawing.py`, `step_export.py` (slow, optional).
- Checks: each module 1 shell, watertight, 0 bad edges after STL export, fits H2D (max 262 x 211 x 12.65), interference 0, seam gap 0.2 mm. Slices (PLA, supports, tower): M1 2h26 41 g, M2 5h15 90 g, M3 3h03 48 g = 10h44, 180 g, ~1.62 JOD. Nothing print-tested.
- Honest limits: pads are visible as dark blocks through the open spaces at oblique angles; seam 2 cuts the beam bases; 0.2 mm hairline on the front; STEP bodies are polylines.

## 2026-11-04 (cloud) — BMW painter openwork wall art: phase 2 (CAD) built
- Owner approved the flat design (v5: painter 82 mm tall to match the car's rear perspective, blue = recoloured original rear-quarter lines + 3 spray beams, 5-spoke wheels, open face). `cad/bmw_painter/phase2.py <phase1_dir> <out_dir> [--depth 5]` -> exact manifold extrusions (manifold3d), STL (fused), STL per colour, 2-colour Bambu 3MF, STEP per colour; `render3d.py` -> lit renders. Piece is 297.8 x 104.7 mm.
- Checks: all STL watertight, 1 body, footprint 1 piece, `/3d-print-test` 0 problems (0.6 % of area thinner than 0.7 mm). Slice (PLA Basic, tower beside the piece at y=235, price 6.951 JOD/kg from the owner's file, no price sheet in this session): 5 mm = 5h45m, 62.8 g, 0.64 JOD; 3 mm = 3h36m, 38.6 g, 0.39 JOD. Nothing print-tested (printer not here).
- Left: owner picks 5 mm or 3 mm; real print test when the printer arrives; STEP is faceted polygons (not parametric).

## 2026-11-04 (cloud) — BMW painter openwork wall art: phase 1 (flat vector) done, waiting for approval
- New project (not the plaque). `cad/bmw_painter/phase1.py <car_rgba.png> <composition.png> <out_dir>`: car from the owner's picture 1 (3/4 view), painter from picture 2, 300 x 150 mm flat, black + blue, wheels replaced by 5 spokes, ground line follows the car's perspective, 3 blue beams + 2 blue accents. Union = ONE connected piece. Pictures/SVG/preview stay out of git (scratchpad).
- Open for owner: grille/headlights fuse to black blobs at 3 mm lines; blue accents on quarter panel small; height 150 not 180-200 (proportions). Nothing built in 3D, nothing sliced.

## 2026-11-04 (cloud) — key holder: hooks switched to the outward J hook (owner gave me the choice)
- Owner (annoyed that I changed the design without discussing, then): "you have the freedom, pick the best". He sent the MakerWorld fish-skeleton 3MF (6 hooks 5-6 mm wide, plate 7.6, curl out 29 mm, printed with tree supports on an A1) and his own Aldawayme wrench 3MF (our v6: 5 hooks 6.0 wide x 39.5 tall x 29.3 out, no supports thanks to the 45 deg underside slope, PLA Basic, 2 walls, 15 %). Both third-party-derived, kept OUT of git.
- Decision: use the proven outward J (stem in the wall plane, curl toward the viewer, 45 deg underside = no supports) instead of my flat hanging J, but 8 mm wide (own call, stronger) and stem 8 mm into the plate, same colour as the plate. `keyholder3d.py --hook-profile <local json>` (the (y,z) side profile cut from the owner's wrench 3MF with a local script; fallback without the json = my flat J). Flat view: stem 8 x 31.5 mm with round end (`flat_preview.hook_j_mm`).
- Checks (palette D: red plate, black seat/wheel/strip, Silk Silver): watertight, `/3d-print-test` 0 problems (five 0.4 mm overhangs at the tips), piece 300 x 182 x 29 mm. Slice (tower on): 5h40m, 171 g (red 105, black 50, silver 15.7), 1.42 JOD. The tall hooks add about 30 min vs the flat J (5h11m). Nothing print-tested. Left: owner's view; time idea (shorter hooks); hook strength is untested.

## 2026-11-04 (cloud) — key holder: palette D (red plate, black seat/wheel/strip) + hanging J hooks (owner showed the wrench piece's hook system)
- Palette D approved to try: plate/panel/arch red, seat + wheel + leather strip black (`--grey --strip-dark`), lettering/machine/chrome Silk Silver; 3 filaments (PLA+ red, PLA+ black, Silk Silver). Hooks changed to the wrench-piece system: flat J hooks hanging BELOW the plate in the wall plane (stem 9 wide, 30 mm drop, curl R 11, rounded tip, 6 mm thick, stem 10 mm into the plate), same colour as the plate, printed flat: no overhang, no support. `flat_preview.hook_j_mm`, my own drawing (not the third-party profile). Piece is now 300 x 196 mm (the original 300x200 target); the peg hooks are gone.
- Checks: all parts watertight, `/3d-print-test` 0 problems, slice (3MF `make_3mf.py --scheme D`, tower on): 5h11m, 169.9 g (red 106.1, black 49.7, Silk Silver 14.0); with the stock sheet: 1.39 JOD (material 1.21 + electricity 0.18). Nothing print-tested. `wrench_render3d.py` camera now fits taller pieces.
- Left: owner's look at the hooks (length, curl size, thickness), wall mounting (2 countersunk screws kept), then the texture idea, time reduction.

## 2026-11-04 (cloud) — key holder colours: seat/wheel looked like the background; 4-colour options from stock
- Owner rejected the grey seat. Price sheet received (copied to `cad/config/filament_prices.xlsx`, git-ignored). Stock useful here: Wood PLA, Walnut PLA, Silk Silver/Bronze/Copper, PLA+ black/red/white/grey. `keyholder3d.py --grey` now splits 4 colour groups: black = plate/panel/arch (z<=5.5), "grey" slot = seat + wheel + hooks (start exactly on the plate), red, white (-> Silk Silver in the options). Rendered 3 palettes (`cad/keyholder/preview/palette_*.png`): A walnut plate + black seat, B light wood plate + black seat, C black plate + walnut seat; all with Silk Silver trim. Recommended A (red stitching and silver pop best). Owner to choose; then 3MF colours + print test + cost. Not yet checked: Walnut/Wood PLA print profile, time with 4 colours (the last slice was 3 colours, 5h05m).

## 2026-11-03 (cloud) — key holder 3D v2: rounded edges + real quilted diamond cells
- Owner asked why the print would be smooth (the picture's leather grain is a render texture, not geometry) and said "try 1 and 2" (chamfered/rounded edges and domed surfaces). `keyholder3d.py`: `shaped()` = quarter-round top edges built as 0.4 mm slabs (`ROUND` per piece: bolsters/cushion/headrest 2.2, wheel rim 1.4, hub pad 1.2, strip 1.5, plate 0.8); stitches only on the flat top (so the wheel rim radius is small, its stitch sits 2 mm from the edge). A bigger "dome" was NOT done: it would carry the stitches off the surface. Diamond panel now has real raised cells (1.2 mm, R 0.9) with 1.9 mm grooves where the red stitches lie. Also fixed: wheel decoration no longer runs over the seat.
- Checks: all 3 colours watertight, black one fused solid; `/3d-print-test` 0 problems; CLI PLA 0.20 mm no support: 5h05m, 162.6 g (no price sheet -> no cost). Nothing print-tested. Preview `cad/keyholder/preview/render3d_iso_v2.png`.
- Left: owner's view; hub pad/spokes still low contrast; texture question (fuzzy skin on walls only vs pebble relief); time reduction; cost needs the price sheet.

## 2026-11-03 (cloud) — key holder (car upholstery): flat drawing approved ("ابدء") -> 3D v1 built
- Flat v5f approved by the owner. `cad/keyholder/keyholder3d.py` extrudes the flat layers (flat_preview.load_layers): black structure stepped by height (plate 4, panel 5.5, wheel rim 8, hub 9, seat sides 12, cushion/headrest 14), red raised stitching/strip/wheel mark (+0.8, strip to 9), white lettering (+3.5), swoosh, machine, chrome trim, strip stitching. 5 hooks of my own design (J: stem 28 mm out, 12 wide x 9 thick, 45 deg lip underside, round boss) fused into the black solid; 2 countersunk wall screw holes. Piece 300.2 x 150.8 x 32 mm, back on the bed, no supports. `make_3mf.py` (3 colours + tower).
- Checks: all 3 colours watertight (black = ONE fused solid; fixed pinch points with a 0.02 mm region overlap); `/3d-print-test` 0 problems (note: thin items near Z 5.8); CLI PLA Basic 0.20 mm, no support: 5h06m, 162.5 g (black 133.8, red 14.2, white 14.5). Cost NOT computed (price sheet missing in this session). Nothing print-tested. STL/3MF/renders stay local (derived from the owner's picture); only the code and the two preview renders are committed.
- Left: owner's look at the 3D renders (heights, hook shape, colours), time reduction ideas (plate thinner, lower seat), seam groove, price sheet for cost.

## 2026-11-03 (cloud) — key holder flat v4: seat and steering wheel redrawn from a 1.5x crop
- Owner: overlap between seat and wheel, and the whole seat was wrong. New `cad/keyholder/seat_wheel.py`: separate pieces (headrest, left bolster, plain centre panel, diamond panel with parametric lattice, right bolster, cushion, red piping, dashed red stitching) measured on a 1.5x crop; wheel = measured ellipse ring, dark airbag pad with silver ring, 3 spokes, buttons, red top mark, dashed stitch. Seat drawn over the wheel (as in the picture). Checked on a zoomed overlay: matches. Also earlier today: dashed stitching on the red strip, smoothed jagged outline. Preview `cad/keyholder/preview/flat_v4.png`.
- Left: owner's marks, then 3D (each piece gets its own relief height), J hooks, print test, cost.

## 2026-11-03 (cloud) — key holder flat v3: whole outline traced (skill 3d-picture-to-cad re-run)
- Owner asked to redo the drawing with the skill. Now traced by colour masks: outer silhouette (`trace_silhouette.py`: "not wood" mask, stays local), red strip, car swoosh. Machine/steering hub traced too but the result was ragged/missing the handwheel, so those stay clean parametric drawings. Seat/headrest/wheel inner edges are dark-on-dark (not traceable): measured by eye, checked on zoomed overlays. Lettering re-fitted (Upholstery 472 px wide, cap 78). `flat_preview.py <ref> <out> <trace.json>`; preview `cad/keyholder/preview/flat_v3.png`. Size 301 x 160 mm. Left: owner's marks, then 3D.

## 2026-11-03 (cloud) — key holder flat v2: red strip + car swoosh traced from the picture
- Owner: 3 colours for now, J hooks OK; circled the car swoosh and the red strip as wrong, asked to use the tracing method. `cad/keyholder/trace_keyholder.py` (colour masks, smoothed) -> local json (not committed); `flat_preview.py <ref> <out> <trace.json>` uses it. Overlay checked: both now match the picture. Preview `cad/keyholder/preview/flat_v2.png`.
- Left: owner's OK/marks on v2, then 3D heights, J hooks, print test, cost. Nothing 3D, nothing print-tested.

## 2026-11-03 (cloud) — car-upholstery key holder (seat + wheel + sewing machine + 5 hooks): flat 2D drawing v1
- Owner sent a new reference picture (1536x1024, AI render) + a master prompt (ONE printed piece, 300 mm wide, Bambu H2D). `cad/keyholder/flat_preview.py` draws it flat from clean shapes measured on the picture (seat, headrest, diamond quilt, wheel, arch + panel + recessed band, real-font lettering, car swoosh, sewing machine from a 3x crop, red strip, 5 hooks, 2 screw holes). Real size 300 x 156 mm (not 200 tall: the picture's proportions; hooks included). Preview `cad/keyholder/preview/flat_v1.png` (overlay on the reference kept local).
- Left: owner's marks on the flat drawing, colours (black/red/silver + brown band?), hook type (J printed in the same job), THEN 3D (relief heights), print test, cost. Nothing 3D yet, nothing print-tested.

## 2026-11-03 (cloud) — wrench key holder restarted from zero: wrench body traced from the picture
- Owner rejected the first by-eye build (wrong proportions: I had assumed a 2000 px wide picture, it is 2345 px). Deleted it (still in git history). New: `cad/wrench/` — `trace_wrench.py` extracts outline + orange band from the reference by colour masks (json committed), `wrench.py` builds layers (border, plate, orange band, screws, recessed 18-tooth ring), STEP/STL/renders in `cad/wrench/out/`, `cad/wrench_render3d.py` = lit three.js render in headless Chromium.
- Left (in order): owner approval of the body, then hooks (ball-tip, from the trace positions), split into printable parts, workshop (also traced layer by layer), brake disc/drum variants, validation. Nothing print-tested.

## 2026-11-03 (cloud) — wrench key holder: owner's order of work (hooks LAST, do not forget them)
- Owner: leave the hooks for the very end but do not forget them. Open hook issues: shorter and wider than the picture, ball too small from the front, curl should be slimmer. Proposed order (NOT yet approved by the owner, who said do nothing without his permission): split into printable parts, workshop (layer by layer), brakes, then hooks. Ring top edge and render shadows fixed (commits 0fd9d3a, 3d7755b).

## 2026-11-03 (cloud) — wrench key holder shrunk to 300 mm (same proportions)
- Owner: a long non-square piece fits the H2D up to 300-310 mm, so no split into parts. `LENGTH_MM=300` (310 possible), size 300 x 68.8 mm, Z: border 2 + plate to 5 mm, band +1, hooks 6 mm. Splitting is dropped. Hooks need rework at this size (stem only 5.5 mm wide: now one 2.4 mm hole each, pilot 1.8): still LAST on the list. Next steps need owner approval.

## 2026-11-03 (cloud) — version 2 = 300 mm wrench + workshop (traced), version 1 untouched
- Owner: keep the first version intact, make a second with the workshop; colours black/white/orange only (white instead of grey, orange instead of red), disc included, trace from the picture (no GPT drawing needed), and asked about raising the workshop (4 cm too small). Built `cad/wrench/workshop/` (trace + parametric disc/caliper, `--stretch`); both 1.0 and 1.5 rendered, owner to choose. Left: owner's choice of stretch, real font for WORKSHOP, parametric gear, relief heights per element, slicing/time, hooks (last), nothing print-tested.

## 2026-11-03 (cloud) — version 3 idea: fish-skeleton hooks on the wrench (preview only, owner has the designers' OK to adapt)
- Owner found two MakerWorld designs (fish-skeleton wall hook, 30 cm customisable wrench) and said the designers allow adapting parts but not selling the piece as is. Wrench design rejected as a body (too slim, no room for the workshop). Fish hooks: side profile is a J (stem on the wall 6 mm wide x 7.6 thick, curl standing out 29.4 mm, 33 mm hang); printed in the same job as the plate, no screws, no supports. `cad/wrench/workshop/v3_fish_hooks.py` builds v3 (v2 + 5 hooks at scale 0.8: 4.8 mm wide, 23.4 mm out, 27 mm hang; stem thickness = plate 5 mm); the profile json is third-party-derived and kept OUT of the repo (`--profile`). Fixed a bug (hook went 12 mm behind the wall). v3 is a local preview, not committed as files; waiting for the owner's OK. Whole piece 300 x 116 x 23.4 mm.

## 2026-11-03 (cloud) — clean vector workshop (owner: my traced drawing and the other one each have good and bad parts)
- Owner's notes on the traced workshop: lifts and roof outline good; car had no headlights, disc muddy, jerry cans wrong/unclear, "more" (not yet sent). Plan approved: wrench body from the found wrench + workshop + fish hooks at scale 1.0 (not modified, owner: if strong do not change) + optional text.
- New `cad/wrench/workshop/vector_workshop.py`: workshop redrawn as clean 2D shapes (3 colours) with layout measured on the reference; kept the traced lifts + house outline; real font lettering, parametric gear, clear jerry cans, 6 spanners, cabinet, car with orange headlights, ceiling lamp, filters, clean disc + caliper; `S` = vertical stretch (1.5 default idea). Previews in `cad/wrench/workshop/vector_preview/` (flat S1.5, S1.0 + overlay on the reference). Next: owner's feedback on the flat drawing, THEN extrude to 3D (min feature 0.7 mm), then the new wrench body, fish hooks (scale 1.0), text, slicing/time.

## 2026-11-03 (cloud) — vector workshop: car taken from the owner's second picture, stretch chosen 1.25
- Owner: take ONLY the car from the other drawing; I pick the stretch. `trace_car.py` traces the white car (dark windscreen/grille/lights = holes, mirrors, roof arc; the floating bar above it dropped); the json stays local (the picture's origin is unknown, repo is public); `vector_workshop.py <ref> <out> <S> <car_trace.json>`. Stretch 1.25: house ratio about 2.4:1, close to the other drawing (2.5:1), details keep their size without big empty gaps; 1.5 left too much empty wall, 1.0 too low. Preview `vector_preview/vector_S1.25_car2.png`. Next: owner's OK on the flat drawing, then 3D, new wrench body, fish hooks 1.0, text.

## 2026-11-03 (cloud) — workshop approved flat, now in 3D; skill `3d-picture-to-cad` created
- Owner approved the clean vector workshop (lifts redrawn clean with details, car symmetric from his second picture, stretch 1.25) and asked for a skill so the mistake (auto-traced details, 3D before 2D approval) is not repeated: `.claude/skills/3d-picture-to-cad/SKILL.md` (+ line in CLAUDE.md). Plan approved: 1 workshop 3D (done: `workshop_v4.py`, black base + white/orange +0.8, min feature 0.7 mm), 2 new wrench body from the found wrench (300 mm, plain: NO text, the word WORKSHOP may change later), 3 fish hooks at scale 1.0, 5 3MF in 3 colours + slicer estimate. Next: step 2, show before 3.

## 2026-11-03 (cloud) — v5: new body (found wrench outline) + clean workshop + fish-profile hooks; 3MF + slice
- `cad/wrench/workshop/v5_new_body.py`: body from the found wrench's silhouette (300 mm, straight handle 15 mm tall, 12-point ring, border + plate + orange band, plain: no text/screws), workshop v4 sitting on the handle (shelf now reaches the ground line), 5 J hooks (fish side profile, scale 1.0, x = -80..80 pitch 40) with a 45 deg underside slope under the tip because printed plate-down the tip is an 11 mm cantilever; the slope must reach the J floor (a corner 0.24 mm away made a floating island = slicer warning). Piece 300 x 109 x 29.3 mm, all watertight, Z starts at 0.
- `make_3mf.py`: 3-colour Bambu 3MF (1 black, 2 white, 3 orange), PLA template, tower at (150, 230, w 30). CLI estimate PLA 0.20 mm, no support: 1h45m, 51.2 g (black 45.8, white 2.1, orange 3.3); body+workshop alone 1h16m / 42.4 g, hooks add about 30 min (tall layers). Cost NOT computed: price sheet missing (ask the owner for `3D_ZONE_TECH_Filament.xlsx`). The 3MF and renders are NOT in the repo (third-party-derived); inputs stay local (`--outline`, `--profile`, `--car-trace`). Nothing print-tested.

## 2026-11-03 (cloud) — v5 update: jaw mirrored (short prong at the bottom), workshop 1.25x uniform
- Owner: the short jaw prong goes at the bottom (mirrored the body about the handle's centre line, `FLIP`), and the total height (109) was too small -> whole workshop 1.25x uniform (`--ws-scale`, about the house bottom line): workshop 187 mm wide (equals the straight handle), piece now 300 x 124.3 x 29.3 mm. Disc plate now rests on the border layer (z 2) instead of starting in the air at z 5. CLI estimate PLA 0.20 mm, no support, tower on: 2h01m, 64.2 g (black 57.2, white 3.2, orange 3.7), no slicer warnings. Cost still needs the price sheet. Nothing print-tested.

## 2026-11-03 (cloud) — v6: owner-approved picture applied to the design, word changed to "Aldawayme"
- Flow that worked: flat picture (mock) -> owner's marks -> picture again -> design once. Decisions: handle 20 mm (widened downward, eased into the necks), ring head +15 % (piece 302.4 mm long), disc 75 % (now a parameter `disc_scale` of the vector workshop, default 1.0), ONE continuous orange line (lower jaw prong -> around the jaw slot -> U-turn at the upper prong -> handle top edge -> 240 deg around the ring head); the ring wall is only 3-5 mm so around the ring head there is no plate level: the line runs on the border level (1.4 mm) and the plate is cut away there (otherwise scalloped slivers made the line look dashed). Word: `text` parameter of the vector workshop (Noto Sans Bold, cap height 36 view units, stripes follow the word's width).
- `cad/wrench/workshop/v6_final.py` (inputs local: outline, hook profile, car trace). Piece 302.4 x 129.3 x 29.3 mm, all watertight, Z from 0. CLI PLA 0.20 mm, no support, tower on: 2h09m, 67.8 g (black 61.0, white 2.9, orange 3.9), no warnings; cost needs the price sheet. Nothing print-tested; the 3MF is not in the repo (third-party-derived).

## 2026-11-04 (cloud) — v7: big version (about 1 m, no hooks) in 4 interlocking columns
- Owner: a big version up to 1 m, no hooks, assembled by INTERLOCKING (no glue/screws between pieces). Facts: without hooks the piece is only 102.7 mm tall at 1x, so at x3.3 (997.8 mm wide) each column fits the bed (heights 257.6 / 308.7 / 316.0 / 261.1 mm; the earlier idea of 8 pieces and a roof cap was wrong). Z for the big size: border 3, plate 9, house base 11, relief +2.5, orange line +1.8 mm (only XY is scaled).
- Interlock = dovetail puzzle tabs in the PLANE (neck 9, head 15, length 11 mm, 0.3 mm clearance), pressed in from the front, 3 per seam. A sliding dovetail across the thickness cannot print plate-down (its lower flank hangs in the air). Tabs/sockets must not sit under raised relief (white/orange/line): the print test caught white hanging over a socket at the left/right posts; tabs are now placed only where nothing is raised above (`seam_ys`). Wall: 2 countersunk M5 holes per column on the handle centre line. Columns are hung by their own screws; the tabs align and stop shear.
- Code: `cad/wrench/workshop/v7_big.py`, `make_3mf_big.py` (inputs local). All 12 STLs watertight; `/3d-print-test` per column: 0 problems (column 3: two harmless notes). Seams cross the word and the car (hairline 0.3 mm). Nothing print-tested.

## 2026-11-03 (cloud) — colour options for the v6 piece (from the owner's stock sheet)
- Stock (PLA+: white, black x2, red, blue, yellow, green, orange, purple, pink, cyan, grey; Silk PLA gold/silver/bronze/copper/rose gold + bicolours; PETG, AD-PETG, TPU...). Rendered 4 palettes of the same geometry (only the colour changes, no design change): 1 Black/White/Red, 2 Grey/White/Yellow, 3 Blue/White/Orange (all PLA+), 4 Black PLA+/Silk Silver/Silk Gold. `cad/wrench_render3d.py` takes an optional palette JSON (4th argument, with "metal" list). Owner to choose; then only the 3MF's filament colours change.

## 2026-11-03 (cloud) — v6: wall screw holes added (owner: "you forgot the screw holes")
- Two countersunk holes on the handle's centre line at x = -100 and +100 mm (200 mm apart): through hole 4.2 mm, 45 deg countersink 8.5 mm head (2.2 mm deep), for 4 mm wall screws (plugs needed in plasterboard). The orange line keeps 0.6 mm clear of the heads. Picture shown first, then built in `v6_final.py` (`SCREW_XS/SCREW_D/SCREW_HEAD_D`). The touching border/plate shells shared the hole edges (non-manifold STL), so body black is now ONE fused solid. All parts watertight, size 302.4 x 129.3 x 29.3.
- Owner asked for NO print test / cost rerun this time: `/3d-print-test` and `/3d-cost` were NOT re-run after this change (the holes only remove a little material; earlier run: 0 problems, 2h09m, 67.8 g). Nothing print-tested.

## 2026-11-03 (cloud) — price sheet received; Aldawayme piece costed
- Owner uploaded `3D_ZONE_TECH_Filament.xlsx` to this cloud session (copied to `cad/config/filament_prices.xlsx`, git-ignored; `openpyxl` installed in `.venv-cad`). Ran the full flow on the v6 piece: `/3d-print-test` = 0 problems, then CLI cost with the sheet (PLA Basic priced as PLA+): 2h09m, 67.8 g. The money figure was given to the owner in chat only (the repo is public). Studio's estimate is usually ~5 % higher than the CLI.

## 2026-11-03 (cloud) — skill `3d-print-test` (printability check), the "سكيل فحص" the owner meant
- "سكيل" = skill (I first read it as scale and searched the wrong thing; no record of it in the repo or the other sessions I could read). Built `cad/print_test.py` + `.claude/skills/3d-print-test/SKILL.md` (+ line in CLAUDE.md): layer-by-layer (0.4 mm) plate-down check for open mesh, off-bed, too big, tiny bed contact, floating islands, overhangs over 45 deg, features thinner than 0.7 mm; optional `--slice` relays Bambu Studio warnings. Calibrated on the hooks: no slope -> problem, first slope (0.24 mm gap) -> floating island (same as the slicer warning), fixed hook -> clean. Whole v6 piece: 0 problems, 8 s; notes: five 0.4 mm overhangs, thin tapers of the orange line at Z 3. Also `make_3mf.py --scale` (optional, default 1.0).
- Owner's rule added to the skill: test with no problems -> run `/3d-cost` automatically on the same files; with problems stop and report first.

## 2026-11-03 (cloud) — little-prince lamp at 150 mm: files built
- Owner chose size 150 (X/Y x1.5, height unchanged) and the option-4 diffuser. `cad/lamp150.py`: diffuser (white disc 118 mm x 1.34 + black relief 0.67, 2 colours, ar/en) -> `cad/print_files/lamp_150/diffuser_{ar,en}.3mf` (own geometry, committed); case 150x150x80 and stand 105x105x5 from the owner's licensed 3MF are written to a scratch dir only (NOT committed: public repo, third-party design).
- CLI estimates (PLA, 0.2 mm, no support, no tower): case 2h52m/95 g, diffuser 0h26m/20 g, stand 0h28m/24 g = about 3h46m / 139 g per lamp. 200 mm (x2 XY): case 4h56m, diffuser 0h42m, stand 0h47m = about 6h25m. Uniform 2x incl. height would be 5.8x the original case time. Nothing print-tested (printer not here). Open: LED choice and fit of the larger case/stand, diffuser fit tolerance in the case opening, real values in the JSONs.

## 2026-11-02 (cloud) — little-prince lamp (Bambu 3MF from the owner): diffuser to carry name/date/weight/time/length
- 3MF has 3 plates: light case (~100x100x80), led stand (disc 70x70x5), light diffuser (disc ~79 mm x 1.34 mm, logo relief 0.67 mm). Owner holds the licence to modify. Decided: remove the logo, two versions (full Arabic / full English); layout via GPT prompt `cad/plaque/gpt_prompt/diffuser_layouts_PROMPT.md` (6 options). Owner chose GPT option 4 (bear on top) with the decoration as in the picture, test values (changeable), bigger text. Built `cad/diffuser.py` (+ `cad/plaque/diffuser_ar.json` / `diffuser_en.json`, previews in `cad/plaque/diffuser/`): bear/stars/icons traced from the picture, text from fonts. Left: owner's yes on the preview, then write the relief into the lamp 3MF (diffuser plate, white disc 1.34 + black relief 0.67).

## 2026-11-02 (cloud) — plaque fixing in the backlit box (nuts + screws) built; leg hinge found wrong
- Owner chose option A: two hex nuts planted in the back of the plaque (frame band, left/right) + screws from the back through two posts in the box. `fix_spec/fix_points/hexagon` in `newborn_plaque.py`; M3 for >= 250 mm, M2 below (the frame band scales with the size: 11.2 / 8 / 6 mm). Checked: pockets inside the band (walls 2.7 / 1.85 / 0.85 mm), no light leaks, watertight, zero plaque/box interference; 200 mm plaque 3h42m / 107 g, box + leg 1h40m / 81 g. Regenerated plaque 3MFs (ar/en), `glow_box_*`, `glowcap_box_and_leg_*`.
- Owner asked "are you sure about the leg motion?": a simulation showed (1) the screw axis is perpendicular to the back -> the leg turns in the back's plane, it cannot prop the plaque; (2) the leg is 2.8 mm too short. Fix proposed (drawing shown, awaiting yes): bracket with two ears + horizontal M3 pin on the boss, M3x5x5 brass insert (owner has 200 pcs, Temu) pressed in with a soldering iron (owner has one), leg +2.8 mm. Lesson: never call a mechanism "right" before simulating it; label claims "simulated" / "tested".
- Research (printed screws): printed threads only from about M8 up, PETG, 4-6 walls, 0.3 mm clearance; M3 printed is unreliable; metal nuts/inserts for repeated use. Twist-lock / bayonet printed designs exist (to test later on coupons).

## 2026-11-02 (cloud) — backlit set: box + leg now also as a ready 3MF
- Owner: "why is the box not in the file?" The plaque 3MF only had the plaque; box and leg were STL only. `newborn_plaque.py` now also writes `glowcap_box_and_leg_<size>.3mf` (box and leg side by side, one colour, no tower) next to the plaque 3MF; copied to `cad/print_files/glow_cap/` for 150/200/280. CLI: 200 = 1h37m / 80 g, 280 = 2h32m / 135 g. One file with plaque + box would not fit one plate (box ~ plaque size, bed 325 mm).

## 2026-11-02 (cloud) — first real Bambu Studio slice (owner, laptop): two nozzles win
- Owner opened `glowcap_plaque_ar_200.3mf` in Studio: the orange purging warning disappears after opening Purging volumes -> OK (Studio auto-calculates colour-based flush volumes, left extruder 150-625 mm3). Slice: 3h55m / 110.9 g with Studio's auto grouping (1+2 left, 3+4 right); 4h05m / 112.4 g with all colours on the left nozzle. Two nozzles save ~10 min (my CLI test claimed the opposite: trust Studio). CLI estimates are ~5 % low (flush volumes). Open: does a freshly opened regenerated file still warn? (owner to check); does 280 mm get two nozzles (tower position)? Owner still to send a Studio-saved 3MF (`test_fixed.3mf`) as ground truth if the warning persists.

## 2026-11-02 (cloud) — purging warning really fixed in all 3MFs
- Owner: no more warning in any file. The earlier "absurd estimate" (5 million hours) was a random CLI glitch, NOT caused by the 32-value flush matrix (re-tested: the doubled matrix slices fine twice, 3h41m / 107 g). Re-applied the `threemf.py` change and regenerated all 18 print 3MFs (standard, glow_cap, rails_280, lit_280, train_lit; ar/en). Verified each: 32 flush values, 4 filaments, tower on. Lesson: a single odd CLI result is not proof; re-run before reverting.

## 2026-11-02 (cloud) — two nozzles tested: no gain
- Owner asked why we do not use both H2D nozzles. Added `--nozzle-map 1,1,2,2` to `cad/bambu_slice.py` and sliced the 200 mm plaques with the plate at x=27..227 (the right nozzle cannot reach x<25). Lit (PETG): one nozzle 3h41m, maps 1,1,2,2 = 3h50m, 1,2,2,1 = 3h46m, 1,1,2,1 = 3h43m. Plain (PLA): one nozzle 2h30m, 1,1,2,2 = 2h29m. The time is dominated by the big base layers, not by colour swaps, so the second nozzle gives nothing (estimates) and costs plate position freedom; keep everything on the left nozzle. Re-test on the real printer (the slicer's estimate of nozzle switching may differ).

## 2026-11-02 (cloud) — Bambu Studio "Partial purging volume set to 0" warning: left as is
- The owner opened `glowcap_plaque_ar_200.3mf` in Bambu Studio (screenshot): H2D, 4 PETG filaments, 0.24mm Standard, tower right of the plaque: all OK, plus an orange warning about the purging volume (the 3MF carries one 4x4 flush matrix, the H2D has two nozzles). Doubling the matrix (32 values) made the CLI slice give absurd results (5 million hours), so it was reverted. Keep the 16-value matrix (200 mm lit: 3h42m / 107 g). The warning is harmless while all colours print on the left nozzle (filament map all 1). Do not touch the flush matrix without re-slicing.

## 2026-11-02 (cloud) — backlit original plaque marked FINAL
- Owner: keep the bear-head bridge (16.7 mm at 150 mm) as is. Lit plaque (`cad/print_files/glow_cap/`) is final: plaque 3MF (ar/en, 150/200/280), `glow_box_*`, `back_leg_*` (M3 x 12 screw + M3 nut + cord). Laptop copy: GitHub Desktop -> Fetch/Pull origin in `D:\github\-sharpseek-api` (a cloud session cannot write to the laptop; Remote Control does not support Windows). Next: stand for the plain plaque (no box).

## 2026-11-02 (cloud) — original lit plaque re-verified and regenerated
- Owner asked if the lit plaque was ready from the start: regenerated `glowcap_plaque_{ar,en}_{150,200,280}.3mf` with the current generator (tower placement, 4-filament settings), `check_plaque.py` OK (no leaks, watertight); bridge 12.6 mm at 200/280, 16.7 mm at 150 (risk). 200 mm slice at 0.24 mm: 3h41m / 107 g / 0.83 JOD (others from the README, 0.20 mm: 150 2h02m, 280 6h14m). Nothing print-tested.

## 2026-11-02 (cloud) — original plaque, backlit: folding leg on a screw + nut (decision)
- Owner (said: forget the train, work on the original "Yousef" plaque; guaranteed solutions, no untested mechanisms): stand for the backlit box = a flat leg on an M3 screw. `make_lit_box(..., leg=True)` adds a 14 mm boss high on the back panel (0.82 x size from the bottom) with a hex pocket for an M3 nut (opens to the cavity), a 3.4 mm screw hole through boss + back panel and a 2.5 mm cord hole below it. `make_back_leg(size)`: bar 14 x 4 mm, length 0.82 x size from pivot to foot (flush with the bottom edge when folded), opens 24 degrees, plaque leans 12 degrees, foot about 96 mm behind (280). Sizes 150/200/280 in `cad/print_files/glow_cap/` (`glow_box_*`, `back_leg_*`).
- Slice (0.24 mm, PETG): box 280 = 2h20m / 125 g; leg 280 = 14 min / 10 g. Fastest of the three stand options (leg ~ +14 min; separate slotted base ~ +45-60 min; wedge box 1-2 h+).
- Rejected/shelved (see STANDS.md): feet, rails, easel, clip, slotted pockets with print-in-place leg, hooks, flexible hinge, foot lip. Research notes: slot base clearance 0.2-0.4 mm is the proven range; PETG living hinges fail < 1000 cycles.
- Plain (non-lit) original plaque stand: still open (no box -> no boss); not decided.

## 2026-11-02 (cloud) — owner looking for an older plaque: standard bear plaque preview
- Owner forgot which chat had a plaque designed before the train; likely the standard bear + 4 boxes plaque. Added `cad/plaque/example_ar_preview.png` (from `example_ar.json`, 280). Waiting for the owner's picture to confirm.

## 2026-11-02 (cloud) — base now a real-looking track, plaque UPRIGHT (no tilt)
- Owner: the ladder looked like a fence/comb (my invention: wide sleepers + a tail behind the rear rail). Rebuilt `make_track_base`: two thin 5 mm rails on top of 14 narrow close sleepers (6 mm wide, 2.5 mm high, pitch ~12.7), sleepers stick out 12 mm equally beyond both rails (owner: a bit wider), no tail; centre sleepers left out for the USB-C cable. Rails 22 mm apart, base 171 x 51 mm (centre of mass +-25 mm inside).
- Owner: NO tilt at all -> `LIT_TILT = 0` (feet stands still use TILT 12). Locked fit (tray vs base) 0 mm3 interference; +-1.5 mm lift/push collides (locked). Preview: `cad/plaque/train_lit_assembled_preview.png`.
- Open risk: upright 285 mm plaque on a 35 mm deep base (centre of mass +-17 mm inside) may tip if bumped; to judge with the printer. Renders of the assembly (three.js in headless Chromium, plain lighting, not photoreal): `cad/plaque/train_lit_render_front.png` / `_back.png`. Plaque tongues (printed in the plaque 3MF) not re-checked against the pins at 0 tilt (same geometry as before, tray check only). print_files not regenerated, no re-slice.

## 2026-11-02 (cloud) — owner's explainer picture matched to the build; USB-C slot 14x8; wavy edge option
- Owner's picture = the same lit train design. Checked: "كغم" already correct, date is only an example, hooks/slide-left as built, body stays PETG blue (owner choice), LED layout left for later. Picture has a wavy (cloud) bottom edge, the build has a flat track strip.
- Done: tray USB-C slot enlarged to 14 x 8 mm (z 3-11). New JSON key `"track": false` removes the flat strip (wavy traced edge), default stays true.
- `track: false` first left the two hook tongues floating (not under wheels). Fixed by owner's choice: tongues/pins moved under two wheels (big engine wheel and 3rd wagon wheel, `WHEELS_LOCK_U`), applied to plaque, tray back tabs and base hooks via `keys=(xL, xR)` (pair no longer exactly symmetric, ~2 mm). Example JSON now has `"track": false`.
- Left: `cad/print_files/train_lit` NOT regenerated/re-sliced yet; fit check (entry/lock/interference) not re-run for the new positions; sleepers are no longer under the hooks (hooks sit on the rails, fine).
- Printer still at customs (owner, 2 Nov). Nothing print-tested.

## 2026-11-02 (cloud) — hook locking: Γ pins into L-shaped keyhole slots, slide 8 mm left
- Owner's spec (drew an upside-down L): four hooks, each on a long rail only; they ENTER holes in the plaque and the tray; lower the parts, then slide left/right. Built: base = ladder (two rails, six even sleepers + tail) with 4 hooks (stem + 3 mm pin + 6 mm head); plaque: two 18 mm tongues, 10.3 mm below the plaque, with an L-shaped keyhole slot (wide entry leg 6.8, narrow leg 3.4, slide 8 mm); tray: two back tabs (3 mm thick) with the same slots, and cut-outs in the lowest wall for the tongues. Everything is defined in a tray frame and mapped with `pin_frame()` (tilt 12 degrees, tray hangs on the pins).
- Software fit (`scratchpad/fit2.py`): zero interference at entry / halfway / locked, collision at the ends of the slot and for lift/pull/push. Base 280: 0h40m / 19 g; 200: 0h35m / 15 g. Totals about 6h34m (280) and 4h22m (200). Plaque not re-sliced after the slots (should be about the same).
- Not print-tested; pin 3 mm in PETG and the 0.2 mm slot play to be checked on the printer.
- Owner rule learned: do NOT edit before the owner confirms a drawing/understanding when they say so; they draw what they mean.

## 2026-11-02 (cloud) — base: posts clear of the rails, peg in the rear half
- Owner: the locking nubs must be 2 in front + 2 behind at equal places (not one on a sleeper and one on a rail), one holding the plaque, one the back. Slot moved 8 mm back so the posts stand between the rails; peg now in the rear half of the slot floor (tray hole at tray depth 1.4-8.0), the plaque's tongue pocket in the front half. Base depth 62 mm. Base 280: 0h46m / 24 g, 200: 0h40m / 20 g. Totals about 6h38m / 4h26m. Fit check: no interference.
- Also: `scratchpad/render` (three.js in headless Chromium) can make clean renders of any STL; not photoreal.

## 2026-11-02 (cloud) — locking for BOTH tray and plaque + even sleepers
- Owner: locking must hold the back (tray) AND the plaque; sleepers evenly spaced. Done: 6 even sleepers (pitch (L-12)/5), locks at +-1.5 pitch (`lock_x`); tray: 2 key holes + 2 tongue cut-outs; plaque: 2 tongues (12 mm) in its opaque base layer, 5.3 mm below the plaque; base: pegs + pockets. Slot floor made perpendicular to the tilted slot (fixed a 1388 mm3 interference). Assembly check script in scratchpad (tray/plate/base interference < 3 mm3).
- Base 280: 0h44m / 22 g, 200: 0h37m / 18 g. Totals about 6h36m (280), 4h23m (200). Not print-tested.

## 2026-11-02 (cloud) — base = ladder (two rails + fused sleepers + locking blocks)
- Owner's last-try spec: two long beams, cross beams fused with them, locking protrusion on top. `make_track_base`: rails 7 mm wide, 6 sleepers 12 mm, two of them (at +-key_x) carry the slot walls + a 6 mm peg. Floor 5 mm. Base 280: 0h43m / 21 g, 200: 0h36m / 17 g (the slab+rails version was 1h00m / 51 g). Totals about 6h35m (280) and 4h24m (200).
- Not print-tested; peg/hole fit and rigidity of the ladder to be checked on the printer.

## 2026-11-02 (cloud) — base = slab + two rails (as in the owner's explainer picture)
- Owner sent a product explainer (front plaque + LED + hollow back; plaque slides into the rails of a track base; one colour is enough). Base profile is now a thin slab (8 mm) with two rails that are the walls of the slot; sleepers off. Base 280: 1h00m / 51 g, 200: 0h42m / 33 g. Totals about 6h52m (280) and 4h27m (200).
- Tray + base lock with two 6 mm pegs. Not print-tested.

## 2026-11-02 (cloud) — railway-track base with locking pegs
- Owner's idea: base shaped like a railway track and locked to the tray. Done: two rails on the rear deck + two 6 mm pegs in the slot floor that enter two holes in the tray's lowest wall (`key_x`). Sleepers (cross grooves) measured +12 min -> optional (`sleepers=True`). Base 280: 1h11m / 62 g (plain was 1h04m). Totals about 6h57m (280) and 4h32m (200).
- Not print-tested; peg/hole fit (6.0 vs 6.6 mm) to be checked on the printer.

## 2026-11-02 (cloud) — base: arches measured, shorter base instead
- Arch windows under the base (`make_foot(arches=True)`): measured -4 g, +7 min -> off. Base length 0.8 -> 0.6 of the plaque width: 280: 1h04m / 60 g, 200: 0h43m / 38 g. Totals: 280 about 6h50m / 193 g / 1.35 JOD; 200 about 4h28m / 118 g / 0.86 JOD. Print files updated.

## 2026-11-02 (cloud) — backlit train: cut print time (owner: "time is our weak point", said many times)
- 0.24mm Standard profile instead of 0.20; tray now has 2 mm walls and an open back with three LED bars (73 -> 43 cm3); base is one long piece. 280: plaque 4h14 + tray 1h32 + base 1h24 = about 7h10m (was 8h18m). 200 mm: 2h38 + 1h07 + 0h56 = about 4h41m. Files in `cad/print_files/train_lit/` (280 and 200).
- Lesson: when the owner says time matters, optimise it without asking first. Still heavy: base (79 g at 280) - ideas: arch windows, lower tilt. Not print-tested.

## 2026-11-02 (cloud) — backlit train: one long base + print files
- Owner chose ONE long base (not two feet), slim: `make_foot(..., length=)` now builds a single 229 x 54 x 22 mm base (stability margin 20 mm). Light tray fixed to follow the full silhouette (it was following the plate with openings, 214 cm3 -> 72 cm3).
- Estimates (H2D, tower, +-20 %): plaque 4h37m / 81 g / 0.57 JOD; tray 2h12m / 79 g / 0.59; base 1h29m / 77 g / 0.55. Sum about 8h18m, 238 g, 1.71 JOD (LED strip extra). Files in `cad/print_files/train_lit/`.
- Left: owner feedback; the tray and base are heavy for what they are (could lighten); nothing print-tested.

## 2026-11-02 (cloud) — backlit (glow_cap) train
- `example_train_lit_ar.json`: layout train + glow_cap + theme `train_lit` (slots: PETG Blue opaque body, AD-PETG translucent white / yellow / orange-red for the bear; owner dislikes a black body for a baby). Added a flat track strip under the wheels (flat bottom edge), `make_lit_tray` (light tray that follows the outline, 14 mm deep, LED on its back panel, USB-C slot) and feet for it (`make_foot(size, thickness)`).
- Slice (280 mm, prime tower x=288, left nozzle): 4h37m / 81.4 g / 0.57 JOD (+-20 %). Tray and feet not sliced yet. Not print-tested.
- Preview used the wrong palette before (white outside); fixed: 3MF slot colours are now the train_lit ones.

## 2026-11-02 (cloud) — train: real stock colours + rounded name font
- Price sheet received again (git-ignored in `cad/config/filament_prices.xlsx`). Stock has NO cream, navy or tan: train theme now PLA+ Blue / PLA+ White / PLA+ Yellow / Wood PLA (bear). Horse: PLA+ Blue, White, Cyan, Yellow. Night theme updated the same way.
- Owner prefers the rounded name font of the picture: new kind `"name"` uses Baloo Bhaijaan 2 ExtraBold (`cad/fonts`, OFL) for Arabic names; values/labels keep Noto Kufi.
- Left: slicing estimate with prime tower (4 filaments: Blue, White, Yellow, Wood PLA), owner's feedback.

## 2026-11-02 (cloud) — "train" layout is now traced from the owner's flat picture
- The owner rejected hand-drawn shapes ("do not draw at all, trace this"). The Gemini flat picture of the train is traced with `cad/trace_layers.py` (options `cad/plaque/train_trace_opts.json`) -> `cad/plaque/train_layers.json`; `"layout": "train"` loads it (the old hand-drawn one is `layout_train_drawn`, unused). Name and the four values are re-drawn with the fonts (recessed in the cream); labels and icons stay as traced. Bear: tan slightly higher, its darker details lower (same filament).
- Result ~ 280 x 162 mm at size 280, 4 colours, watertight. Feet stand only. Not sliced yet.
- Rule from the owner: never invent shapes; trace the pictures they provide (ask Gemini for flat 4-colour versions).

## 2026-11-02 (cloud) — horse stands on a rocker runner
- Owner: "why not keep it a rocker?" -> `make_rocker_runner` (horse layout only): curved runner 220 x 50 mm (14 mm below the plate edge, 8 mm grip) with a 4.2 mm slot along the top; the flat plaque slides in and rocks (CoM about 90 mm above the bottom, curvature radius about 300 mm -> self-centring). Exports `rocker_runner_<size>.stl`, print lying on its side. Single colour PLA+ estimate: 1h29m / 78.7 g / 0.60 JOD.
- Warning from the slicer: "floating cantilever" (the 8 mm slot ceiling bridges across the arc); not print-tested. Sideways stability of a 4 mm plate in a 50 mm runner is unverified.
- Left: owner feedback; a bigger flat picture of the horse for a cleaner head; estimate of the plaque itself with the prime tower.

## 2026-11-02 (cloud) — "horse" layout traced from the owner's mock-up (rocking horse)
- Owner sent a Gemini image of a rocking horse (layered cream horse, blue mane/tail, navy saddle with the name, curved navy rocker carrying the 4 info columns) and asked not to simplify ideas. Hand-drawn shapes were too crude, so `cad/trace_layers.py` now converts a picture into colour layers (nearest palette colour, glow absorbed, smoothed, contourpy polygons) -> `cad/plaque/horse_layers.json`; `"layout": "horse"` (theme `horse`: navy / cream / blue / yellow) loads it and re-draws the name and info text with the real fonts.
- First result looks like the picture but the head/muzzle are rough (source crop is only ~620 px). Better: ask Gemini for a big flat front view of the horse alone, trace again.
- Open problem: a flat plate cannot stand on the curved rocker edge -> needs a stand decision (feet slot does not fit a curved bottom). Not sliced, not discussed with the owner yet.

## 2026-11-01 (cloud) — "train" layout (owner picked this design from a Gemini mock-up)
- Round "night" layout was rejected ("looks bad"). Owner sent a Gemini image: steam engine pulling 4 wagons (date, time, length, weight cards), dome with the name, sleeping bear, moon, stars, pedestal slab. Built as `"layout": "train"` (`cad/plaque/example_train_ar.json`, theme `train`: navy / cream / yellow / tan). Bear kept, smoke cloud kept.
- Flat shapes only, 4 colours, text and icons recessed in cream (no extra colour changes). Size 280 gives about 285 x 190 mm. Meshes watertight. Feet stand only. Not sliced yet (no time/cost), stock colours for cream/tan are placeholders in THEME_FILAMENTS.
- Left: owner feedback on the preview, slicing estimate with tower (plate is ~5 mm wider than `size`, tower still fits at 280), print_files, optional lit/glow check of this layout.

## 2026-11-01 (cloud) — new "night" layout (round, moon, sleeping baby, hanging tags)
- Owner liked an AI mock-up (round plaque on an oval pedestal, crescent moon, name cloud, 4 hanging star/tag cards with strings, sleeping character). Built as `"layout": "night"` (example `cad/plaque/example_night_ar.json`, theme `night`: navy / white / yellow / skin). Decisions: baby instead of bear, strings kept, no bow, pedestal kept, simple 4 colours.
- Feet stand only (round shape has no straight side bands for rails). Meshes watertight; 280 mm and glow_cap 200 mm generate. Text on the tags is small: use size >= 200. Not sliced/cost-checked yet; footprint pad is the ellipse on the right cloud; owner has not yet seen/approved the preview.
- Left: owner feedback on the look, stock colours for the night theme (navy / skin), slicing estimate with tower, regenerate print_files.

## 2026-11-01 (cloud) — state of the project
- Sizes: any up to ~290 mm coloured (max with prime tower); 150/200/250/280 proven. 300 mm fails in Bambu Studio (no room for the tower). Test file for 290 mm sent to the owner; result pending.
- 3MF now carries 4 filaments + slot colours + prime tower; Bambu Studio opens it with the 4 colours (confirmed by the owner). Estimates vary +-20 % run to run.
- Six colour themes (blue, pink, green, purple+gold, sky, black+gold) built; baby boy / girl characters built (small, may be enlarged); owner to choose.
- Stands: slotted feet (default), rails + bridge with folding leg (280 mm), clip, easel. Nothing print-tested (printer not delivered).
- Windows: `cad/bambu_slice.py` works with the installed Bambu Studio (laptop session, commit eef8ef5).

## 2026-11-01 (laptop) — Windows slicing test
- Slicing the 150 mm plaque with the embedded 3MF settings: 1h58m / 64.8 g (standard), 2h45m / 63.0 g (glow_cap); no warnings.

## 2026-11-29 (cloud) dervish coasters: colourable areas
- Owner: black lines, white dress. Tried auto white fill (`--dress-fill`, silhouette closed by `--fill-close 3`); owner said not right and asked for areas he colours himself in Studio.
- New `--regions`: every closed area (dress pieces + background inside the ring) is its own part, flush with the face, 1.0 mm deep, all in slot 1 (black TPU); fez red slot 2; white ready in slot 3. Lines stay V grooves in the body TPU (`--lines-in-body`).
- Sent `coaster_dervish4_areas.3mf` (4 coasters, one file). Left: owner colours + prints; time from his GUI.
- Later: owner painted the target in Studio = whole figure white. Sent `coaster_dervish4_white_dress.3mf` (`--dress-fill 1.0 --fill-close 4 --lines-in-body`, slots 1 black TPU / 2 red / 3 white). Left: owner prints, reports time and look.

## 2026-12-07 (cloud) - private lamp project: 3D simulation
- Built a three.js simulation (private files in cad/out, not in git): assembled, exploded, section, lit views, rotation GIF and assembly GIF.
- Left: owner's test print (inside of the dome, lower-band light, bearing feel).

## 2026-12-07 (cloud) - private lamp project: one-plate file
- All parts on one H2D plate in a single 3MF (private, cad/out). CLI estimate about 10h42m. Post overhangs made steeper.
