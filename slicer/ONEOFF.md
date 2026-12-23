# One-off prints: rules and generator

Side projects, household parts and printer mods that are not Voron plates. The rules below were
collected from Alex's rulings (dates in brackets); `slicer/oneoff.py` applies the ones that are
settings and refuses a slice that breaks them. The Voron ASA plates keep their own pipeline
(`build_config.py`, `build_plates.py`). ASA one-offs exist (anything near heat: above about 70 °C,
car interiors) but were built by hand before 12-07; the generator now builds them on the plate profile (`asa-prusament`).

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

    # needs numpy (requirements-arrange.txt); libraries are welcome where they help (Alex 12-07)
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
| `petg-v0-prusament` | Prusament PETG V0 @COREONE HF0.4 | satin | +0.06 | preset (unmeasured) | Printed as B11 (7 plates). B11 also ran `extrusion_multiplier` 1 (preset 1.04) and `first_layer_speed` 25: carry both as overrides. Coats the nozzle; brush it hot |
| `pla-prusament` | Prusament PLA @COREONE HF0.4 | satin | +0.05 | preset | Sheet and Z offset carried from `pla-elegoo`; no Prusament PLA one-off printed with it yet |
| `pla-elegoo` | Elegoo PLA @COREONE HF0.4 | satin | +0.05 | preset | |

Sheet follows the material: PETG textured, PLA satin, PETG V0 satin at +0.06, ASA satin with brim
(10-28, 11-23). A new material gets a row only after a print on its sheet. Two more keys exist in
the generator: `asa-prusament` (the plate profile, printed many times) and `tpu-generic` (Generic FLEX,
230 / 50, sliced but never printed, flagged untested on every build).

## Design and layout lessons

- Hooks, clips and brackets print on their side so the layers run around the load path; no supports
  (bag arms 12-06, printed 12-07 and in use, nested 3.0 mm apart without trouble; rack hooks 11-30).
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

## What print.json can ask for (added 12-07, from what the older projects needed)

| Need | print.json | Notes |
|---|---|---|
| Several copies | piece `"copies": N` | each copy is its own object |
| Automatic layout | leave `at` / `origin` off every piece | `tools/platearrange` (the Voron plate arranger), 6 mm apart (brims counted), at the widest edge margin that fits of 25 / 20 / 15 mm; if that fails the gap drops to 5, then 4; 10 mm from the edges is the last resort (Alex 12-07: a 4 mm gap is preferred over 10 mm from an edge, both acceptable; one-offs only, Voron plates stay at 6). Biggest parts mid-bed, set centred |
| Hand layout | `"at"` or `"origin"` on every piece (a list of positions for copies) | gap between pieces is measured: note under 5 mm, refused under 1 |
| Lay a part on another face | piece `"rotate_x"`, `"rotate_y"`, `"mirror": "x"`, then `"rotate"` | applied in that order; the part is dropped onto the bed |
| Settings for one piece | piece `"settings": {"brim_type": "no_brim", "perimeters": 5}` | checked against the slicer's option names |
| Another stock preset | `"preset": "0.28mm DRAFT @COREONE HF0.4"` | the rules still apply on top |
| A designer's 3MF | `"source_3mf": "x.3mf"` in place of `pieces`; `"supports": "painted"` | paint, modifiers and per-object settings kept; config, wipe tower and colour changes replaced. `"source_arrange": true` or `"source_shift": [dx, dy]` when the layout is too tight or on a second bed |
| ASA | `"material": "asa-prusament"` | the Voron plate profile as printed (0.20 STRUCTURAL, 4 perimeters, 40 %, satin, Z +0.08, chamber 48); `new` gives it a 3 mm brim |
| TPU | `"material": "tpu-generic"` | UNTESTED: sliced, never printed; sheet and Z offset are guesses, and the build says so |
| Colour change | `"color_changes": [z, ...]` | an M600 at each height; the gate counts them |
| Plate printed several times | `"runs": N` | the log line gives the total grams |

Checked on 12-07 by slicing a scratch project for each row; none of the new paths has been printed.
Not built: per-piece modifier volumes written by the generator, and multi-plate projects (one
project is one plate).
