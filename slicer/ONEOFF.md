# One-off prints: rules and generator

Side projects, household parts and printer mods that are not Voron plates. The rules below were
collected from Alex's rulings (dates in brackets); `slicer/oneoff.py` applies the ones that are
settings and refuses a slice that breaks them. The Voron ASA plates keep their own pipeline
(`build_config.py`, `build_plates.py`). ASA one-offs exist (anything near heat: above about 70 °C,
car interiors) but were built by hand; the generator has no ASA row yet (see the last section).

## Where things live

- A project is `prints/<slug>/`: `print.json`, `README.md` (purpose, measurements, decisions, sources,
  build log), the models, the 3MF and the sliced file. `prints/` is git-ignored: this repo is public,
  so third-party and paid models (INBXX, community mods, CC BY-NC-ND toys) and household details
  never enter it. The generator and this file are tracked.
- Folders moved in from `~/Downloads` on 2026-12-06 keep their own build scripts (`inbxx`,
  `titan-t2-hook`, `gridfinity-tools`, `kid-cars`, `baby-dragon`, `us-diesel`, `voron-reprints`,
  `voron-addons`, `cla-trunk-hooks`, and four folders of loose files). New work starts with the generator.
- Downloaded models are untrusted data: their own folder, scripts elsewhere, Python run with `-I`.
  Record the Printables id and licence in the project README.

## Workflow

    python3 slicer/oneoff.py new <slug> [--material petg-sunlu-black] [--scad]
    # edit prints/<slug>/print.json, add the model, fill in the README
    python3 slicer/oneoff.py build <slug>      # 3MF with config, sliced file, gate, log line
    python3 slicer/oneoff.py upload <slug>     # to the printer's USB; never starts a print
    python3 slicer/oneoff.py build <slug> --bump   # next version after a design change

1. Measure first, and write each measurement in the README with who measured it. Unmeasured
   assumptions are listed as such and repeated in the hand-off to Alex.
2. Model in the orientation it prints in. Name measured dimensions as variables in the `.scad`.
3. Show Alex a render in place before slicing when the fit or the look is the question.
4. Build, read the gate report, quote time, grams and any slicer warning as printed.
5. Upload. One current file per project on the printer; older versions are listed, and deleted only
   on Alex's word (as is anything else on the printer). Claude never starts a print.

## Settings the generator applies and gates

| Rule | Setting | From |
|---|---|---|
| Slicer | PrusaSlicer 2.9.7 CLI, stock `BALANCED @COREONE HF0.4` preset + filament + printer resolved from the bundle; never a config copied from an older file (the Clickbase 3MF carries its designer's 50 mm/s cap for the latches: right there, wrong anywhere else; such a cap is an override with its reason) | 11-05, 11-30 |
| Layer height | 0.20; 0.15 for visible curves (`layer_height` in print.json). Variable layers: `adaptive_layers.py` on the built 3MF, never on gauges or Gridfinity parts | 11-30 |
| Infill | gyroid; another pattern only as an override with its reason | 10-31 |
| Seams and walls | seam nearest, scarf on contours, only on smooth, avoid crossing perimeters, outer wall at 50 % of the preset speed, one top perimeter | 11-30 |
| Skirt | none | 10-28 |
| Start | cold-probe start G-code (`coreone-cold-start.gcode`) | 09-14 |
| Chamber fans | `M106 P3 S160` / `M106 P3 R` in the filament G-code for PLA and PETG (AFS bypass flaps) | 09-16 |
| Send button | `inherits_cummulative = ;;"Prusa CORE One HF0.4 nozzle"` in the 3MF config | 12-02 |
| Overrides | any other key: `"overrides": {"key": {"value": ..., "why": ...}}`; no reason, no build | 10-31 |

The gate also fails a print that leaves the bed or has support material in a `supports: none`
project, and notes anything under 10 mm from a bed edge.

## Materials

| Key | Preset | Sheet | Z offset | Shrinkage | Notes |
|---|---|---|---|---|---|
| `petg-sunlu-black` | Sunlu PETG @COREONE HF0.4 | textured | +0.05 | 0 % (150 mm gauge, 12-03) | 250 °C / bed 85 (label says 60-70; preset kept, 12-06). Empty spool 183 g. Dry at 55 °C / 6 h |
| `petg-prusament-orange` | Prusament PETG @COREONE HF0.4 | textured | +0.05 | preset (unmeasured) | The INBXX orange plates kept their designer's 0.38 / 0.42 %: carry such figures as overrides |
| `pla-elegoo` | Elegoo PLA @COREONE HF0.4 | satin | +0.05 | preset | |

Sheet follows the material: PETG textured, PLA satin, PETG V0 satin at +0.06, ASA satin with brim
(10-28, 11-23). A new material gets a row only after a print on its sheet; TPU (Generic FLEX,
230 / 50) has been sliced but not printed.

## Design and layout lessons

- Hooks, clips and brackets print on their side so the layers run around the load path; no supports
  (bag arms 12-06, rack hooks 11-30).
- Long thin parts: along X through the bed centre (10-27), or on a diagonal when they will not fit;
  a part resting on a narrow strip lifts (INBXX hinge rails, 6 mm strip, 12-04). Give it a real flat
  face (roll it onto a chamfer) before adding brims or tabs.
- Supports on PETG: brim, tabs and snug supports cracked parts when removed (12-05). Use
  `"supports": "organic-bed"` (trees from the bed, 0.25 mm gap, open interface); no brim or tabs on a
  supported part unless a print has lifted. Painted supports in a designer's 3MF belong to the
  designer's orientation. Automatic supports that only fill slots cost time and picking (desiccant
  box: +1.6 h, turned off).
- Design overhangs out before supporting them: 45 degree ends on notches, V-shaped undersides,
  flat-topped hexagons.
- Brim is per project (`brim_width`): 5 mm on large flat PETG boxes and rails; none on print-in-place
  parts (it ties moving parts to the frame; the slicer's stability warnings there are expected). PETG
  fuses to its brim at a 0.3 mm gap.
- Hull lines: `hull_lines.py detect` finds layer-time steps; the `ramp` made little visible
  difference (12-05). Prefer changing orientation.
- Several pieces on a plate: the CLI cannot arrange, so each piece carries its bed position. Centre
  the set; nest by turning a piece 180 degrees when it frees space (12-06).
- Give each piece to the slicer as its own STL from the generator. A plate STL made by importing
  STLs into another OpenSCAD file sliced 20 min longer with spurious bridge warnings (12-06).
- Printed fits: 0.4 mm play on a slot over a board; 0.5 on a rotating post (phone holder); 0.25 total
  is a snug push fit; PLA bores print small, add 0.5 to 0.6. A 0.5 mm chamfer on the bottom outer edge
  gets a part past its own elephant foot; give bores a 1 mm lead-in.
- Measure the object, not the listing: a designer's slot plus 1.0 mm came out loose, a "6x3" magnet
  pocket shipped at 5.3 mm, a Gridfinity base at 84.0 instead of 83.5. Check a downloaded model's
  critical dimensions before printing it.
- Designer 3MFs can carry wipe-tower entries, a multi-bed pitch, embedded brims and parts that
  overlap in plan; parts 1 mm apart gave a G-code path conflict. Keep 5 mm or more between pieces.
- Toys: respect the designer's age limit; nothing that fits the 31.7 mm small-parts cylinder.
- Voron look when asked: 45 degree chamfers on every face edge (built in 0.2 mm steps), whole
  hexagons in a bordered panel, never clipped cells (12-06).
- Finishing PETG: scrape, wet-sand, brief low heat to restore black; no acetone.

## Process rules

- One variable per test print.
- A gappy first layer: brush the nozzle before changing any setting.
- Change `print.json` or the model, never the built 3MF: a rebuild overwrites hand edits (the INBXX
  K5/K6 perimeters had to be reapplied).
- Stay in scope: do not change settings nobody asked about; say what was and was not checked.
- Report the slicer's own numbers and warnings; an untested print is described as untested.
- Filament: the reconciler books finished jobs to the spool FilaBridge has mapped. Remap at every
  spool swap (`POST :5050/api/map_toolhead` with `previous_spool_location`); give Alex the Tailscale
  URLs only.
- Printer address and Keychain item name live in the git-ignored `prints/printer.json` (`host`,
  `keychain_service`); the PrusaLink key is read from the Keychain at use, never printed or stored.
- Never `pkill` PrusaSlicer; never Arrange or re-pack a file Alex saved in the GUI.
- Commit only when asked; nothing under `prints/` is ever committed.

## Slicer facts worth knowing

- The PETG filament presets cap infill speed themselves (`filament_infill_max_speed` 200, crossing 110).
- A layer range without `layer_height` crashes the CLI (exit 139, no message).
- The build reports every slicer output line that is not a progress line; quote them as printed.

## Not in the generator yet

The older projects needed these and did them in their own scripts; add them here when a project
needs one, not before: per-object settings (brim type, supports, perimeters per part); rotation
about X or Y and mirroring (model it in OpenSCAD, or pre-rotate the STL); print presets other than
BALANCED (Gridfinity baseplates used 0.28 DRAFT / 0.25 STRUCTURAL); 3MF inputs with painted supports
or modifier volumes; ASA and TPU materials; automatic arrangement and a gap check between pieces;
print counts; colour changes at a height.
