# Cut-out wall-art triptychs - image prompts (ChatGPT / GPT image)

Pipeline: get the picture from GPT -> send it to Claude -> `cutout_panels.py` traces it into 3 one-colour cut-out panels
(about 163 x 315 x 2 mm each, PLA, ~4 h per panel). The cabin triptych (2026-12-15) is the reference look.

Paste the **base prompt** and replace `{SCENE}` with one of the scenes below. Ask for landscape 1536x1024.

## Base prompt

```
Create ONE flat, front-on black-and-white LINE-ART illustration for a laser/3D-printed CUT-OUT wall art triptych.
Landscape 1536x1024, plain white background. Three tall vertical panels side by side, each about 1:2 (width:height),
same height, small equal white gaps between them, each panel with a thick solid black rectangular frame.
The scene runs continuously across the three panels like one picture split in three.

SCENE: {SCENE}

CUT-OUT RULES (very important, the black becomes plastic and the white becomes holes):
- Pure black on pure white only. No grey, no shading, no gradients, no shadows, no 3D, no texture, no mockup.
- Bold lines only: no line thinner than about 3 px, frames about 12 px. No fine hatching, no tiny dots, no text.
- EVERY black shape must touch another black shape and be connected to the frame: no floating islands,
  no loose dots, no separate leaves, birds or stars that touch nothing.
- Keep white areas open and readable (about half black, half white); avoid very dense black areas.
- Style: clean decorative stencil / paper-cut look like a premium metal wall panel.
```

## Scenes

1. **Petra (Al-Khazneh)** - `the Treasury of Petra carved in the rock in the centre panel, the narrow Siq canyon walls framing it on the left and right panels, a camel with a rider and a few desert plants in the foreground, sun rays in the sky`
2. **Wadi Rum** - `Wadi Rum desert: tall rock mountains and a natural rock arch, sand dunes, a camel caravan walking across the three panels, a big crescent moon and a few stars connected by thin rays, a Bedouin tent in the right panel`
3. **Al-Aqsa / Dome of the Rock** - `the Dome of the Rock in the centre panel with its arches, old Jerusalem walls and olive trees in the side panels, a crescent moon above, decorative Islamic geometric border at the bottom`
4. **Ramadan** (season: Ramadan 2027 starts about 8 Feb 2027) - `a mosque with domes and minarets in the centre panel, hanging Ramadan lanterns (fanous) on chains from the top of the side panels, a large crescent moon, palm trees and an Arabic arch pattern at the bottom`
5. **Arabian horses** - `three Arabian horses galloping across the three panels in the desert, flowing manes and tails, dunes and a few palm trees, sun on the horizon`
6. **Olive grove** - `an old olive grove with twisted olive tree trunks across the three panels, a small stone village house with arches in the centre, rolling hills and birds sitting on branches`
7. **Aqaba sea** - `the Red Sea at Aqaba: palm trees on the side panels, a sail boat and waves in the centre, coral and fish under the water line, mountains on the horizon`
8. **Roman theatre, Amman** - `the Roman theatre of Amman seen from the front in the centre panel, the Citadel columns (Temple of Hercules) on the left panel, old Amman houses on the hill on the right panel`
