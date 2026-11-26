# Batch B11 — Bay ducting (PETG V0)

```mascot
pose: print
caption: Ducts carry wires, not load. Same printer, different spool, gentler rules.
```

**Time:** 24.4 h (7 plates) — PrusaSlicer 2.9.7 estimates: 11.6 h before kit (B11-P1 to P3 and P6, 167 g), 12.8 h after the kit-day measurements (B11-P4, P5 and P7, 168 g). 335 g of Jet Black PETG V0 in all. **Not part of the 177.4 h ASA run**, and none of its numbers are in the run's totals.

**Sessions:** 7 plate starts (~5 min hands-on each, all day plates), ~10 min for the coupon test, ~30 min to inspect and bin; ~35 min of bay measuring on kit day, before P4, P5 and P7, and ~15 min for the A/B lead check after Checkpoint 06.

**Prerequisites:** no ASA part, but a place in the run: P1 to P3 and P6 print right after B07, before B08. No part here holds a bearing or takes a press fit, so neither Gate A nor Gate B applies. Needs one 1 kg spool of **Prusament PETG V0 Jet Black** and the **satin** sheet, the one the ASA plates use. P4, P5 and P7 print at the next free slot after the kit-day bay measurements (B11.10, B11.11), ahead of any B08–B10 plate still waiting, and must be binned before Ch 09 Step 09.6 lays the DC loop. The A/B motor-lead check (B11.9) does not gate them: it needs the gantry hung, so it runs after Checkpoint 06, and a short lead gets a longer replacement before Ch 10. Layout v3 stands either way.

**What this batch builds.** Layout v3 replaces LDO's five PVC wire ducts in the electronics bay with two printed conduits, made from MyStoopidStuff's remix of RyanDam's Cable Management Duct. The **DC conduit** is one continuous run, from the rear-left Z motor round the front to the Z-chain notch and open at both rear ends: curved 90° corners, two T-junctions, a 45° S-jog up to the Z-chain notch, and a middle run narrowed to 22 mm so it fits between the Leviathan and the PSU. The **AC conduit** is MSS's wire box at its original size by the WAGO bus, two re-radiused 90° curves down to a 34 mm run over the bed-lead hole, a T behind the SSR, and a divider fin at the PSU terminals. The closest AC-to-DC approach is 12.0 mm on the layout `(verify on bench)`. Fitting them is Ch 09's and Ch 10's job; this page only prints them. Design record: `review/2026-09-23-bay-mods/layout-v3/layout-v3.md`.

**Printed parts**

Every part is Jet Black PETG V0 ("Black" below). *g ea* is each piece sliced alone with `slicer/bay-ducts-petg.ini`, purge line included, so the column does not sum to a plate line. Repo paths are under `slicer/stl/bayducts/`: `mss/502306/` is MSS's stock file from Printables 502306, fetched by `slicer/fetch_stls.py`; `remix/` is remixed for the LDO Rev D+ bay in this repo. All GPL-3.0; credit and licence in `slicer/stl/bayducts/README.md`.


| STL | Repo path | Qty | Colour | g ea | Bin |
|---|---|---:|---|---:|---|
| `V3L_COUPON_22N_DUCT.stl` | bayducts `remix/` · before kit | 1 | Black | 3.0 | 09-ducts-DC |
| `V3L_COUPON_22N_DUCT_COVER.stl` | bayducts `remix/` · before kit | 1 | Black | 1.1 | 09-ducts-DC |
| `CMD_V3_1H_154mm_DUCT.stl` | bayducts `mss/502306/` · before kit | 2 | Black | 21.0 | 09-ducts-DC |
| `CMD_V2_6B_154mm_DUCT_COVER.stl` | bayducts `mss/502306/` · before kit | 2 | Black | 8.1 | 11-lids-DC |
| `CMD_V3_1H_90DEG.stl` | bayducts `mss/502306/` · before kit | 2 | Black | 9.2 | 09-ducts-DC |
| `CMD_V2_6B_90DEG_COVER.stl` | bayducts `mss/502306/` · before kit | 2 | Black | 3.7 | 11-lids-DC |
| `V2L_90DEG_MIRROR.stl` | bayducts `remix/` · before kit | 1 | Black | 9.2 | 09-ducts-DC |
| `V2L_90DEG_COVER_MIRROR.stl` | bayducts `remix/` · before kit | 1 | Black | 3.7 | 11-lids-DC |
| `CMD_Remix-V3_DUCT-2B_45deg.stl` | bayducts `mss/502306/` · before kit | 2 | Black | 7.3 | 09-ducts-DC |
| `CMD_Remix-V3_DUCT-2B_45deg_LID.stl` | bayducts `mss/502306/` · before kit | 2 | Black | 2.8 | 11-lids-DC |
| `V3L_WIRE_BOX_PORT.stl` | bayducts `remix/` · before kit | 1 | Black | 17.7 | 09-ducts-AC |
| `CMD_V2_6B_WIRE_BOX_COVER.stl` | bayducts `mss/502306/` · before kit | 1 | Black | 7.4 | 10-lids-AC |
| `V3L_90DEG_R15.stl` | bayducts `remix/` · before kit | 2 | Black | 2.8 | 09-ducts-AC |
| `V3L_90DEG_R15_COVER.stl` | bayducts `remix/` · before kit | 2 | Black | 1.3 | 10-lids-AC |
| `CMD_V3_1H_T_SHORT.stl` | bayducts `mss/502306/` · before kit | 1 | Black | 9.0 | 09-ducts-AC |
| `CMD_V2_6B_T_SHORT_COVER.stl` | bayducts `mss/502306/` · before kit | 1 | Black | 3.7 | 10-lids-AC |
| `CMD_Remix-V3_DUCT-1M_ENDCAP.stl` | bayducts `mss/502306/` · before kit | 2 | Black | 1.4 | 09-ducts-AC |
| `V2L_STRIP_FIN.stl` | bayducts `remix/` · before kit | 1 | Black | 5.0 | 10-lids-AC |
| `V2L_58mm_DUCT.stl` | bayducts `remix/` · after kit | 3 | Black | 7.9 | 09-ducts-DC |
| `V2L_58mm_DUCT_COVER.stl` | bayducts `remix/` · after kit | 3 | Black | 3.1 | 11-lids-DC |
| `V2L_130mm_DUCT.stl` | bayducts `remix/` · after kit | 1 | Black | 17.8 | 09-ducts-DC |
| `V2L_130mm_DUCT_COVER.stl` | bayducts `remix/` · after kit | 1 | Black | 6.9 | 11-lids-DC |
| `V2L_70mm_DUCT.stl` | bayducts `remix/` · after kit | 1 | Black | 9.6 | 09-ducts-DC |
| `V2L_70mm_DUCT_COVER.stl` | bayducts `remix/` · after kit | 1 | Black | 3.7 | 11-lids-DC |
| `V3L_10mm_DUCT.stl` | bayducts `remix/` · after kit | 3 | Black | 1.5 | 1 × 09-ducts-DC, 2 × 09-ducts-AC |
| `V3L_10mm_DUCT_COVER.stl` | bayducts `remix/` · after kit | 3 | Black | 0.6 | 1 × 11-lids-DC, 2 × 10-lids-AC |
| `V3L_34mm_DUCT_HOLE.stl` | bayducts `remix/` · after kit | 1 | Black | 4.1 | 09-ducts-AC |
| `V3L_34mm_DUCT_COVER.stl` | bayducts `remix/` · after kit | 1 | Black | 1.8 | 10-lids-AC |
| `V3L_154N_DUCT.stl` | bayducts `remix/` · after kit, if gap ≥ 25 mm | 2 | Black | 20.3 | 09-ducts-DC |
| `V3L_154N_DUCT_COVER.stl` | bayducts `remix/` · after kit, if gap ≥ 25 mm | 2 | Black | 7.5 | 11-lids-DC |
| `V3L_T_REG_N.stl` | bayducts `remix/` · after kit, if gap ≥ 25 mm | 2 | Black | 13.5 | 09-ducts-DC |
| `V3L_T_REG_N_COVER.stl` | bayducts `remix/` · after kit, if gap ≥ 25 mm | 2 | Black | 5.4 | 11-lids-DC |

![Layout v3 on LDO's Rev D bay photo: DC conduit black, AC conduit orange, remixed pieces hatched, rear at the bottom](../assets/b11/layout-v3-overlay.jpg)

*Layout v3 drawn on LDO's Rev D placement photo, front of the printer at the top. Apparent millimetres, ±6 % absolute and ±1.5 mm on local gaps: every position is `(verify on bench)`. Photo: LDO Motors; drawing: this repo.*

Which piece goes where: the two stock 154s are the front run; the three corners are front-left (the mirrored one), front-right and rear-right; the 45° pair is the S-jog; the 58s are L1, R1 and rear-lower, the 130 is L2, the 70 is R2; the three 10 mm pieces are the DC rear-upper run, the SSR run's right end and the stub up into the wire box's port. Positions and clearances: `review/2026-09-23-bay-mods/layout-v3/layout-v3.md`.

**Options, not plated:**

- **Orange endcaps.** The two `CMD_Remix-V3_DUCT-1M_ENDCAP` can be printed in the spare Prusament ASA Prusa Orange instead, as a visual mark on the AC conduit's ends. Load the STL on its own with `slicer/voron-coreone-asa.ini` and the satin sheet, with a brim. No plate, no ledger line; the black pair on B11-P3 is the default.
- **WARNING lid.** MSS's lettered `CMD_Remix-V3_DUCT-1V_WIRE_BOX_LID_WARNING` + inlay (Printables 505838) is a two-colour body and waits for the INDX. B11 prints the plain `CMD_V2_6B_WIRE_BOX_COVER`.
- **Fallback middle run.** If the Leviathan-to-PSU gap measures under 25 mm, skip B11-P5 and B11-P7 and print stock `CMD_V3_1H_T_REG` + cover in place of each `V3L_T_REG_N`, plus one `CMD_V3_1H_82mm_DUCT` + cover, and keep LDO's PVC middle duct. Those four files are vendored in `mss/502306/` but on no plate. Their bodies go to bin 09-ducts-DC and their covers to 11-lids-DC, whose labels already list them as the fallback.

**Hardware:** none to print. Mounting hardware and tape belong to Ch 09.

**Read first**

- **Not Voron spec.** The ducts carry no load, so B11 has its own bundle, `slicer/bay-ducts-petg.ini`: system filament `Prusament PETG V0 @COREONE HF0.4`, 0.20 mm layers, 3 perimeters, 4 top and 4 bottom, 20 % **gyroid** infill, no supports. Printer settings and the cold start G-code are the ASA run's, and so are the seam settings (nearest corner, scarf on smooth outer contours) and the 25 mm/s first layer. Extrusion multiplier 1.00 in place of the preset's 1.04: a flow ladder showed no gain above 1.00. Avoid crossing perimeters is on, so travels go round the walls and the nozzle is not dragged across them. Gyroid never crosses its own lines, so the nozzle does not drag through infill crossings and pick up PETG. Every key: `slicer/OVERRIDES.md` § Bay-duct bundle.
- **Satin sheet.** B11 prints on the ASA plates' satin sheet, so the sheet stays on (Alex 2026-11-23). Prusa recommends satin or textured for PETG V0 and warns against smooth PEI: it bonds hard enough to damage that sheet, and the damage is not covered by warranty. The projects carry a Z offset of +0.06, found on satin with a one-layer ladder. Let the bed cool before flexing parts off.
- **AFS flaps.** The bundle's filament start G-code sends `M106 P3 S160` and its end G-code `M106 P3 R`, so the bypass flaps lift for PETG with Chamber Filtration left on Adv. Filtration. Print from Connect or USB, not OctoPrint: the fixed P3 target makes `M141` log an error OctoPrint would halt on.
- **Arrangement.** P1 and P4 passed the Step B00.8 review as packed (2026-11-02). P2, P3 and P5 were re-packed and P6 and P7 split off on 2026-11-06 for the 25 mm edge rule; they need the same GUI check before printing. If kit day changes a duct, re-arrange that plate by hand, never with **Arrange** (it does not know the 25 mm rule): every part 25 mm from every edge, about 6 mm apart, rotations about Z only, no brim. Save over `slicer/plates/B11-Pn.3mf`, then `python3 slicer/build_plates.py --from-3mf B11-Pn` and `python3 slicer/check_docs.py`.
- **Two groups.** P1 to P3 and P6 need nothing measured and print right after B07, before B08: Ch 09 needs them, and nothing needs B08–B10 until Ch 10.50. "Before kit" below names the group (no kit part needed), not the date. P4 holds the custom lengths, P5 and P7 the narrowed middle run (straights, then Ts); all three wait for the kit-day bay measurements, and P5 and P7 also wait for the coupon test. The A/B lead check after Checkpoint 06 only decides whether a longer replacement lead is needed.
- Every part is Jet Black. Nothing here is dimension-critical beyond the lid snap, which the coupon tests.

## Before kit

## Step B11.1 — Filament and sheet prep

**Do:** Load the Prusament PETG V0 Jet Black spool, V1 in the ledger. A fresh sealed spool goes straight in; an opened one dries at 55 °C for 6 h. Keep the satin sheet on.
**Check:** Satin sheet on, clean purge, and at least 348 g on the spool for the whole batch.

⚠ **Sheet:** Prusa does not recommend PETG V0 on smooth PEI. It can bond hard enough to tear the coating, and the damage is not covered by warranty. Satin and textured are the sheets Prusa names for it. [src](https://www.prusa3d.com/product/prusament-petg-v0-jet-black-1kg/)

Source: [print/README § B11 spool ledger](README.md#b11-spool-ledger) · [Prusament PETG V0 Jet Black](https://www.prusa3d.com/product/prusament-petg-v0-jet-black-1kg/) · [Prusa KB — PETG](https://help.prusa3d.com/article/petg_2059)

## Step B11.2 — Pre-print checks

**Do:** Door closed, Chamber Filtration left on Adv. Filtration. Watch the rear bypass flaps once the plate starts.
**Check:** The flaps lift within the first minutes and the chamber settles near 35 °C `(verify on bench)`.

Tip: If the flaps stay shut, set Chamber Filtration to None by hand for this plate; the chamber fans then lift them. Set Adv. Filtration again when it ends.

Source: [`slicer/OVERRIDES.md` § Bay-duct bundle](https://github.com/alexlicohen/voron-24-350-build-manual/blob/main/slicer/OVERRIDES.md) · [Prusa KB — PETG](https://help.prusa3d.com/article/petg_2059)

## Step B11.3 — Load and print plate B11-P1

![Plate B11-P1 — sorting diagram](../assets/plates/B11-P1.png)

*Sorting diagram, drawn from the committed project: every part numbered and filled in the colour of its bin, bin id on the part; the legend reads # · STL · bin (chapter · steps). Sort at Step B11.8.*

**Do:** Open `slicer/plates/B11-P1.3mf` with **File → Open Project** and print it on its own, first. It is the lid-snap test for the narrowed middle run.
**Parts:** `V3L_COUPON_22N_DUCT` · `V3L_COUPON_22N_DUCT_COVER` · 2 files, 2 objects — 0.4 h, 4 g (PrusaSlicer 2.9.7 estimate) · no brim.
**Check:** Preview shows the bay-ducts PETG V0 bundle, the duct base down and the lid flat, no supports.

Tip: Paused or stopped mid-plate? See [When the printer stops](README.md#when-the-printer-stops).

Pause: ~5 min since the last pause — the coupon is printing, 25 min, satin sheet on.

Source: [print/README § B11](README.md#b11-bay-ducting-petg-v0) · [00-slicer-setup § Committed projects](00-slicer-setup.md#committed-projects-open-the-plate-dont-rebuild-it) · `review/2026-09-23-bay-mods/layout-v3/layout-v3.md` § Middle run

## Step B11.4 — Test the coupon's lid snap

![Coupon: a stock-width 22 mm straight beside the narrowed 22N, lid off and on](../assets/b11/coupon-22-vs-22N.jpg)

**What you're looking at:** The coupon is a 22 mm slice of the narrowed middle run. Its walls, tines and lid rail are the stock geometry; only the floor and lid are 2.4 mm narrower.

**Do:** Snap the lid on and off five times, then shake the coupon lid down.
**Check:** The lid clicks home each time and stays on when shaken. Any crack or loose lid means no B11-P5 or P7.

Pause: ~10 min since the last pause — coupon tested and back in bin 09-ducts-DC. The bundle-fill test waits for the harness on kit day.

Source: `review/2026-09-23-bay-mods/layout-v3/layout-v3.md` § Middle run and check 16

## Step B11.5 — Load and print plate B11-P2

![Plate B11-P2 — sorting diagram](../assets/plates/B11-P2.png)

*Sorting diagram, drawn from the committed project: every part numbered and filled in the colour of its bin, bin id on the part; the legend reads # · STL · bin (chapter · steps). Sort at Step B11.8.*

**Do:** Open `slicer/plates/B11-P2.3mf` with **File → Open Project**. This is the DC conduit's front run; its corners print on B11-P6.
**Parts:** `CMD_V3_1H_154mm_DUCT` ×2 · `CMD_V2_6B_154mm_DUCT_COVER` ×2 · 2 files, 4 objects — 4.1 h, 56 g (PrusaSlicer 2.9.7 estimate) · no brim.
**Check:** Both duct bodies base down, both lids flat; the two 154 mm ducts lie clear of the bed edge.

Tip: Paused or stopped mid-plate? See [When the printer stops](README.md#when-the-printer-stops).

Pause: ~5 min since the last pause — plate B11-P2 running, 4.1 h unattended.

Source: [print plan §3 — the batches](../../voron-print-plan.md#3-the-batches) · [MSS duct remix, Printables 502306](https://www.printables.com/model/502306)

## Step B11.6 — Load and print plate B11-P3

![Plate B11-P3 — sorting diagram](../assets/plates/B11-P3.png)

*Sorting diagram, drawn from the committed project: every part numbered and filled in the colour of its bin, bin id on the part; the legend reads # · STL · bin (chapter · steps). Sort at Step B11.8.*

**Do:** Open `slicer/plates/B11-P3.3mf` with **File → Open Project**. This is the AC conduit and the strip fin; the DC S-jog prints on B11-P6.
**Parts:** `V3L_WIRE_BOX_PORT` · `CMD_V2_6B_WIRE_BOX_COVER` · `V3L_90DEG_R15` ×2 · `V3L_90DEG_R15_COVER` ×2 · `CMD_V3_1H_T_SHORT` · `CMD_V2_6B_T_SHORT_COVER` · `CMD_Remix-V3_DUCT-1M_ENDCAP` ×2 · `V2L_STRIP_FIN` · 8 files, 11 objects — 3.1 h, 51 g (PrusaSlicer 2.9.7 estimate) · no brim.
**Check:** Endcaps stand on their flat face, the fin lies plate down, every duct body sits base down.

Tip: Paused or stopped mid-plate? See [When the printer stops](README.md#when-the-printer-stops).

Pause: ~5 min since the last pause — plate B11-P3 running, 3.1 h unattended.

Source: [print plan §3 — the batches](../../voron-print-plan.md#3-the-batches) · [MSS duct remix, Printables 502306](https://www.printables.com/model/502306)

## Step B11.15 — Load and print plate B11-P6

![Plate B11-P6 — sorting diagram](../assets/plates/B11-P6.png)

*Sorting diagram, drawn from the committed project: every part numbered and filled in the colour of its bin, bin id on the part; the legend reads # · STL · bin (chapter · steps). Sort at Step B11.8.*

**Do:** Open `slicer/plates/B11-P6.3mf` with **File → Open Project**. This is the DC conduit's three corners and its S-jog.
**Parts:** `CMD_V3_1H_90DEG` ×2 · `CMD_V2_6B_90DEG_COVER` ×2 · `V2L_90DEG_MIRROR` · `V2L_90DEG_COVER_MIRROR` · `CMD_Remix-V3_DUCT-2B_45deg` ×2 · `CMD_Remix-V3_DUCT-2B_45deg_LID` ×2 · 6 files, 10 objects — 4.0 h, 56 g (PrusaSlicer 2.9.7 estimate) · no brim.
**Check:** Every duct body base down, every lid flat.

Tip: Paused or stopped mid-plate? See [When the printer stops](README.md#when-the-printer-stops).

Pause: ~5 min since the last pause — plate B11-P6 running, 4.0 h unattended.

Source: [print plan §3 — the batches](../../voron-print-plan.md#3-the-batches) · [MSS duct remix, Printables 502306](https://www.printables.com/model/502306)

## Step B11.7 — Inspect the before-kit plates

**Do:** Snap every lid onto its duct once. Check each tine row for strings and each base for elephant foot.
**Check:** Every lid seats along its full length; no tine is fused to its neighbour; bases are flat.

Pause: ~10 min since the last pause — the P1 to P3 and P6 parts inspected and bagged by plate.

Source: [print plan §5.2 — checkpoint after each batch](../../voron-print-plan.md#52-checkpoint-after-each-batch)

## Step B11.8 — Sort into bins

**Do:** Sort off the plate diagrams: number to legend, colour to bin, bin id on the part. Mark plate id and date on a hidden face. [Labels](../../print/bin-labels.md). Bodies to **09-ducts-DC** or **09-ducts-AC**; lids to **10-lids-AC** or **11-lids-DC**; fin to 10-lids-AC.

**B11-P1**

| bin | parts off this plate |
|---|---|
| **09-ducts-DC** — DC conduit + coupon, B11 | `V3L_COUPON_22N_DUCT`, `V3L_COUPON_22N_DUCT_COVER` |

**B11-P2**

| bin | parts off this plate |
|---|---|
| **09-ducts-DC** — DC conduit + coupon, B11 | `CMD_V3_1H_154mm_DUCT` ×2 |
| **11-lids-DC** — DC lids, B11 | `CMD_V2_6B_154mm_DUCT_COVER` ×2 |

**B11-P3**

| bin | parts off this plate |
|---|---|
| **09-ducts-AC** — AC conduit, B11 | `V3L_WIRE_BOX_PORT`, `V3L_90DEG_R15` ×2, `CMD_V3_1H_T_SHORT`, `CMD_Remix-V3_DUCT-1M_ENDCAP` ×2 |
| **10-lids-AC** — AC lids + strip fin, B11 | `CMD_V2_6B_WIRE_BOX_COVER`, `V3L_90DEG_R15_COVER` ×2, `CMD_V2_6B_T_SHORT_COVER`, `V2L_STRIP_FIN` |

**B11-P6**

| bin | parts off this plate |
|---|---|
| **09-ducts-DC** — DC conduit + coupon, B11 | `CMD_V3_1H_90DEG` ×2, `V2L_90DEG_MIRROR`, `CMD_Remix-V3_DUCT-2B_45deg` ×2 |
| **11-lids-DC** — DC lids, B11 | `CMD_V2_6B_90DEG_COVER` ×2, `V2L_90DEG_COVER_MIRROR`, `CMD_Remix-V3_DUCT-2B_45deg_LID` ×2 |

**Check:** 9 pieces in 09-ducts-DC, 6 in 09-ducts-AC, 5 in 10-lids-AC with the strip fin, 7 in 11-lids-DC.

**Helper:** Reads each bin label aloud and checks the count against the diagram.

⚠ **Before the next ASA plate:** **Settings → Chamber Filtration** reads **Adv. Filtration**. On None the AFS blower never runs and ASA vents unfiltered.

Pause: ~10 min since the last pause — B11-P1 to P3 and P6 are binned. Set Adv. Filtration for B08.

Source: [print/README § Bins](README.md#bins) · [print plan §9 — B11 plates](../../voron-print-plan.md#9-machine-readable-batch-summary)

## After the kit-day measurements

## Step B11.10 — Measure the gaps the custom pieces fill

**Do:** Kit day, deck panel loose:

1. Dry-lay the rails, PSU, SSR, Leviathan and P2 and P3 pieces per the overlay.
2. Caliper the rows below.
3. String LDO's duct route from the notch to `HV-STEPPER-1` and `HV-STEPPER-0`; log both.

**Check:** Every row entered, both string lengths logged. The gap row decides P5/P7, the SSR row the stub, regenerated at B11.11 only from 112 mm.

```gate-calc
id: b11-bay-gaps
title: B11 bay gaps — what P4, P5 and P7 are cut to
inputs:
  - key: gap
    label: Leviathan PCB rear edge to PSU front (mm)
    min: 25.0
    low: Skip B11-P5 and B11-P7. Print the fallback instead, stock T_REG in place of each narrowed T plus one 82 mm straight, and keep LDO's PVC middle duct.
    why: The narrowed middle run is 22.0 mm across its body and needs 1.5 mm of air on each side.
  - key: ssr
    label: SSR rear edge, with its DIN tab, to the WAGO port face (mm)
    min: 100
    hint: 100 on the layout, 100 or more
    low: Under 100 even the 10 mm stub pushes the T into the SSR, and no piece is shorter. Decide the AC route before printing P4.
    why: The wire box is fixed at the WAGO bus. The stub is the 12 mm step at or below this gap minus 90, so 10 mm from 100 to 111 and 22 mm from 112; the T sits back from the SSR by the rest.
  - key: psu
    label: PSU front-right corner to the right T's rear fillet, PSU moved 6 mm left (mm)
    min: 2.0
    optional: true
    hint: Estimate from the overlay, 2 or more; the T prints on P7 and is not on the bench yet. Step 09.16 re-checks on the real T.
    low: Move the PSU 8 mm left instead and leave the 10 mm piece at the SSR run's right end off P4.
    why: At 4 mm the narrowed T's fillet touches the PSU; 6 mm is the layout's estimate and it is tight.
  - key: fill
    label: Kit day. The full middle bundle lies below the coupon's lid rail
    kind: yesno
    optional: true
    no: The narrowed run is too tight for this harness. Skip B11-P5 and B11-P7 and print the fallback.
    why: Six stepper leads, HV, two 24 V pairs and the SSR signal have to lie under a 13.8 mm lid rail.
pass: Measured. Regenerate any piece whose gap differs, then print P4, and P5 and P7 only if the gap row passed.
```

**Helper:** Reads each caliper number back aloud and writes it into the log.

Tip: The bed TH, probe, filter-fan leads and Bed L route in Ch 10; the probe and filter fan aren't built until Ch 09 and Ch 11. Fit confirms then.

Pause: ~20 min since the last pause — the bay is dry-laid and measured; nothing is stuck down or fastened.

<!-- needs: 00.3 00.4 (both cartons inventoried, deck panel out) B11-P2 B11-P3 (the pieces it dry-lays); read by scripts/build_tonight.py -->

Source: `review/2026-09-23-bay-mods/layout-v3/layout-v3.md` § Clearance and bench checks, checks 3, 5, 7 and 16 · `layout-v2/layout-v2.md` bench check 2 · `layout-v3/overlay-v3.jpg`

## Step B11.11 — Regenerate a piece whose gap differs

**What you're looking at:** Every custom straight is a stock MSS duct with a slab cut out. Lengths come in 12 mm steps, 10, 22, 34 up to 154 mm, because each cut sits on a tine boundary. Only the stub changes with a bench gap.

**Do:**

1. Stub length: the 12 mm step at or below the SSR gap minus 90. Run the recipe only if that is 22 or more.
2. Make the three edits in its comments.
3. Run its last line.

```bash
# once: python3 -m venv ~/.venv-remix && ~/.venv-remix/bin/pip install trimesh manifold3d numpy
# the MSS parents are committed in slicer/stl/bayducts/mss/502306/ (Printables 502306 was withdrawn)
# L = new length, 22, 34, 46 … (10 + 12n). P = parent: 82 for L up to 70, 142 up to 130, else 154.
REPO=$PWD L=22 P=82
S=$(mktemp -d); mkdir -p $S/mods/layout-v2 $S/mods/layout-v3/remix
ln -s "$REPO/slicer/stl/bayducts/mss/502306" $S/mods/502306-cable-duct
ln -s "$REPO/review/2026-09-23-bay-mods/layout-v2/remix" $S/mods/layout-v2/remix
cd review/2026-09-23-bay-mods/layout-v3/work
# importing remix_v3 re-runs all of layout v3 into $S first, and its listing prints before the new piece exists
BAY_MODS_SCRATCH=$S L=$L P=$P ~/.venv-remix/bin/python -c "
import os, trimesh, remix_v3 as r; L, P = int(os.environ['L']), int(os.environ['P'])
assert L % 12 == 10 and 22 <= L < P, 'L must be 22, 34, 46 ... and shorter than the parent P'
for part, new in (('CMD_V3_1H_%dmm_DUCT', 'V3L_%dmm_DUCT'), ('CMD_V2_6B_%dmm_DUCT_COVER', 'V3L_%dmm_DUCT_COVER')):
    r.save(r.shorten(r.D + part % P + '.stl', P - L, 11.0), new % L + '.stl')
    m = trimesh.load(r.OUT + new % L + '.stl'); print('NEW', new % L, m.extents.round(1), 'watertight' if m.is_watertight else 'OPEN')"
cp $S/mods/layout-v3/remix/V3L_${L}mm_DUCT*.stl "$REPO/slicer/stl/bayducts/remix/"
cd "$REPO"
# edit 1, slicer/plates.py B11-P4: V3L_10mm_DUCT and V3L_10mm_DUCT_COVER 3 -> 2, add V3L_${L}mm_DUCT and _COVER x1.
#         The other two 10 mm pieces keep their roles; never rename the 10 mm line.
# edit 2, slicer/plates.py ORIENT: add "V3L_${L}mm_DUCT.stl" to the "flip" list. The duct is drawn base up, as
#         remix_v3 leaves every body, and flip prints it base down. The cover needs no entry.
# edit 3, slicer/bins.py: ASSIGN "V3L_${L}mm_DUCT.stl" -> "09-ducts-AC" and its _COVER -> "10-lids-AC"; the 10 mm
#         lists stay as they are (copy 1 is the DC one). NOTES: the 10 mm line becomes "1 in 09-ducts-DC (rear-upper
#         run), 1 in 09-ducts-AC (SSR run right end)", and "V3L_${L}mm_DUCT.stl": "stub into the box port".
python3 slicer/fetch_stls.py && python3 slicer/build_plates.py --repack --nest B11-P4 && python3 slicer/check_docs.py
python3 slicer/bin_bags.py --check
```

**Check:** Both NEW lines say watertight, B11-P4 slices with the new duct base down, and `check_docs.py` passes once the B11 figures it names are updated.

Tip: If B11.10's psu row also failed, the SSR run's right-end 10 mm piece comes off P4 too: one fewer on the 10 mm line.

Pause: ~15 min since the last pause — every piece that needed it is regenerated, back on B11-P4 and re-sliced; `check_docs.py` is green.

Source: `review/2026-09-23-bay-mods/layout-v3/work/remix_v3.py` · `layout-v2/work/remix.py` · `slicer/stl/bayducts/README.md`

## Step B11.12 — Load and print plate B11-P4

![Plate B11-P4 — sorting diagram](../assets/plates/B11-P4.png)

*Sorting diagram, drawn from the committed project: every part numbered and filled in the colour of its bin, bin id on the part; the legend reads # · STL · bin (chapter · steps). Sort at Step B11.14.*

**Do:** Open `slicer/plates/B11-P4.3mf` with **File → Open Project**, after any regenerated piece is back on the plate. These are the custom lengths.
**Parts:** `V2L_58mm_DUCT` ×3 · `V2L_58mm_DUCT_COVER` ×3 · `V2L_130mm_DUCT` · `V2L_130mm_DUCT_COVER` · `V2L_70mm_DUCT` · `V2L_70mm_DUCT_COVER` · `V3L_10mm_DUCT` ×3 · `V3L_10mm_DUCT_COVER` ×3 · `V3L_34mm_DUCT_HOLE` · `V3L_34mm_DUCT_COVER` · 10 files, 18 objects — 6.1 h, 79 g (PrusaSlicer 2.9.7 estimate) · no brim.
**Check:** The plate holds the lengths the bay measured, and the 34 mm piece shows its floor opening.

Tip: Paused or stopped mid-plate? See [When the printer stops](README.md#when-the-printer-stops).

Pause: ~5 min since the last pause — plate B11-P4 running, 6.1 h unattended.

Source: [print plan §3 — the batches](../../voron-print-plan.md#3-the-batches) · `review/2026-09-23-bay-mods/layout-v3/layout-v3.md`

## Step B11.13 — Load and print plate B11-P5

![Plate B11-P5 — sorting diagram](../assets/plates/B11-P5.png)

*Sorting diagram, drawn from the committed project: every part numbered and filled in the colour of its bin, bin id on the part; the legend reads # · STL · bin (chapter · steps). Sort at Step B11.14.*

**Do:** Print this plate only if the coupon passed and the gap measured 25 mm or more. Otherwise print the fallback listed under Options instead.
**Parts:** `V3L_154N_DUCT` ×2 · `V3L_154N_DUCT_COVER` ×2 · 2 files, 4 objects — 4.1 h, 53 g (PrusaSlicer 2.9.7 estimate) · no brim. The narrowed Ts follow on B11-P7.
**Check:** Both narrowed 154s base down, lids flat.

⚠ **Fallback:** stock `CMD_V3_1H_T_REG` and `CMD_V3_1H_82mm_DUCT` are drawn base up. Load them with `slicer/bay-ducts-petg.ini`, place each on its wide flat base, and print their covers as they come.

Tip: Paused or stopped mid-plate? See [When the printer stops](README.md#when-the-printer-stops).

Pause: ~5 min since the last pause — plate B11-P5 or the fallback running; B11-P7 follows if P5 printed.

Source: `review/2026-09-23-bay-mods/layout-v3/layout-v3.md` § Middle run · [print plan §3 — the batches](../../voron-print-plan.md#3-the-batches)

## Step B11.16 — Load and print plate B11-P7

![Plate B11-P7 — sorting diagram](../assets/plates/B11-P7.png)

*Sorting diagram, drawn from the committed project: every part numbered and filled in the colour of its bin, bin id on the part; the legend reads # · STL · bin (chapter · steps). Sort at Step B11.14.*

**Do:** Print this plate only if B11-P5 printed: the coupon passed and the gap measured 25 mm or more. Otherwise the fallback replaces it too.
**Parts:** `V3L_T_REG_N` ×2 · `V3L_T_REG_N_COVER` ×2 · 2 files, 4 objects — 2.6 h, 36 g (PrusaSlicer 2.9.7 estimate) · no brim.
**Check:** Both narrowed Ts base down, lids flat.

Tip: Paused or stopped mid-plate? See [When the printer stops](README.md#when-the-printer-stops).

Pause: ~5 min since the last pause — plate B11-P7 running, 2.6 h unattended.

Source: `review/2026-09-23-bay-mods/layout-v3/layout-v3.md` § Middle run · [print plan §3 — the batches](../../voron-print-plan.md#3-the-batches)

## Step B11.14 — Sort the after-kit plates into bins

**Do:** Snap each lid on once, then sort off the diagrams: bodies to **09-ducts-DC** or **09-ducts-AC**, lids to **10-lids-AC** or **11-lids-DC**.

**B11-P4**

| bin | parts off this plate |
|---|---|
| **09-ducts-DC** — DC conduit + coupon, B11 | `V2L_58mm_DUCT` ×3, `V2L_130mm_DUCT`, `V2L_70mm_DUCT`, `V3L_10mm_DUCT` |
| **09-ducts-AC** — AC conduit, B11 | `V3L_10mm_DUCT` ×2, `V3L_34mm_DUCT_HOLE` |
| **10-lids-AC** — AC lids + strip fin, B11 | `V3L_10mm_DUCT_COVER` ×2, `V3L_34mm_DUCT_COVER` |
| **11-lids-DC** — DC lids, B11 | `V2L_58mm_DUCT_COVER` ×3, `V2L_130mm_DUCT_COVER`, `V2L_70mm_DUCT_COVER`, `V3L_10mm_DUCT_COVER` |

**B11-P5**

| bin | parts off this plate |
|---|---|
| **09-ducts-DC** — DC conduit + coupon, B11 | `V3L_154N_DUCT` ×2 |
| **11-lids-DC** — DC lids, B11 | `V3L_154N_DUCT_COVER` ×2 |

**B11-P7**

| bin | parts off this plate |
|---|---|
| **09-ducts-DC** — DC conduit + coupon, B11 | `V3L_T_REG_N` ×2 |
| **11-lids-DC** — DC lids, B11 | `V3L_T_REG_N_COVER` ×2 |

**Fallback, printed instead of B11-P5 and B11-P7** (gap under 25 mm)

| bin | parts of the fallback |
|---|---|
| **09-ducts-DC** — DC conduit + coupon, B11 | `CMD_V3_1H_T_REG` ×2, `CMD_V3_1H_82mm_DUCT` |
| **11-lids-DC** — DC lids, B11 | `CMD_V2_6B_T_REG_COVER` ×2, `CMD_V2_6B_82mm_DUCT_COVER` |

**Check:** P4 sorted 6, 3, 3 and 6 into 09-ducts-DC, 09-ducts-AC, 10-lids-AC and 11-lids-DC; P5 and P7, or the fallback, into the DC two.

**Helper:** Reads each bin label aloud and checks the count against the diagram.

⚠ **Before the next ASA plate:** **Settings → Chamber Filtration** reads **Adv. Filtration**. On None the AFS blower never runs and ASA vents unfiltered.

Pause: ~10 min since the last pause — all of B11 is binned for Ch 09. Chamber Filtration on Adv. Filtration.

Source: [print/README § Bins](README.md#bins)

## Step B11.9 — Confirm the A/B motor leads after Checkpoint 06

<a id="step-b119-kit-day-gono-go-the-ab-motor-leads"></a>

**What you're looking at:** Layout v3 routes the A and B leads through the notch, right run and middle run: about 195 mm more for A, 129 mm for B, than LDO's route. The leads reach the deck only once the gantry hangs.

**Do:** After Checkpoint 06, printer upright, gantry low:

1. Run each lead along the extrusion between the drives, then down the Z chain's path to the deck notch. Tape-mark it there.
2. Measure mark to plug tip, minus B11.10's LDO length.

**Check:** A has at least 215 mm spare and B at least 150 mm. Either way, print P4, P5 and P7 on schedule.

```gate-calc
id: b11-ab-leads
title: B11 confirmation — A and B motor lead spare length
inputs:
  - key: a
    label: A motor lead, notch mark to plug tip, minus B11.10's notch-to-HV-STEPPER-1 length (mm)
    min: 215
    low: Short by the v3 route's ~195 mm. Make a longer A motor lead (4-pin JST-XH, same wire gauge `(verify on bench)`) before Ch 10 fits it. Layout v3 stands; print P4, P5 and P7 on schedule.
    why: The v3 route adds about 195 mm to A, so 215 mm spare leaves about 20 mm of slack at the header.
  - key: b
    label: B motor lead, notch mark to plug tip, minus B11.10's notch-to-HV-STEPPER-0 length (mm)
    min: 150
    low: Short by the v3 route's ~129 mm. Make a longer B motor lead (4-pin JST-XH, same wire gauge `(verify on bench)`) before Ch 10 fits it. Layout v3 stands; print P4, P5 and P7 on schedule.
    why: The v3 route adds about 129 mm to B, so 150 mm spare leaves about 20 mm of slack at the header.
pass: Confirmed. Both leads reach as is; print P4, then P5 and P7 if the gap allows, while Ch 07 and Ch 08 run.
```

⚠ **If a lead is short:** make a longer replacement lead — a 4-pin JST-XH cable, same wire gauge as the stock lead `(verify on bench)` — rather than dropping back to layout v1; Ch 10 fits it with the motor. P4, P5 and P7 print now regardless.

Tip: The Z chain hangs at the rear from the A drive down to its guide by the deck, as p.201 shows. Hold the kit's chain there and follow it `(verify on bench)`.

Pause: ~15 min since the last pause — both leads measured after Checkpoint 06 and logged; leads hang loose again, tape marks off, nothing fastened. A short lead means making a longer replacement before Ch 10; P4, P5 and P7 are unaffected.

<!-- needs: 06.26 (Checkpoint 06: the gantry hangs, so the leads reach the deck); read by scripts/build_tonight.py -->

Source: `review/2026-09-23-bay-mods/layout-v3/layout-v3.md` § Clearance and bench checks, check 1 · `layout-v2/layout-v2.md` § Component shifts · [Voron manual p.201](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=201) · [Ch 10 Step 10.41](../10-wiring.md#step-1041-a-motor-hv-stepper-1) · [Ch 10 Step 10.42](../10-wiring.md#step-1042-b-motor-hv-stepper-0) · [Ch 10 Step 10.61](../10-wiring.md#step-1061-secure-the-a-and-b-motor-cables)

---

## Checkpoint B11
- [ ] Coupon lid snaps home and holds, tested before B11-P5 and P7
- [ ] A/B leads confirmed after Checkpoint 06; a longer replacement lead made before Ch 10 if either was short
- [ ] Leviathan-to-PSU gap measured: B11-P5 and P7 printed, or the fallback with LDO's PVC middle duct
- [ ] SSR-to-WAGO measured; the stub regenerated at B11.11 if the gap was 112 mm or more
- [ ] TH, probe, filter-fan and bed L leads confirmed against layout v3 in Ch 09/10, not on kit day
- [ ] Every lid snaps onto its duct; bodies in 09-ducts-DC and 09-ducts-AC, lids in 10-lids-AC with the strip fin and 11-lids-DC
- [ ] Chamber Filtration on Adv. Filtration for any ASA plate
- [ ] Any re-saved B11 plate rebuilt with `--from-3mf` and `check_docs.py` green

## Common mistakes
- Printing PETG V0 on the smooth sheet. It can tear the coating; use the satin sheet.
- Printing B11-P5 or P7 before the coupon test and the gap measurement. Both can send it to the fallback.
- Slicing a regenerated piece with the ASA bundle. B11 uses `slicer/bay-ducts-petg.ini` only.
- Leaving Adv. Filtration to hold the flaps shut on a PETG plate printed without the B11 bundle.
- Starting the next ASA plate with Chamber Filtration still on None. The AFS blower never runs, so the styrene goes into the room.

## Next
Ch 09 fits the conduits in place of LDO's PVC ducts, in its bay-ducting variant; Ch 10 lays the harness in them and fits the strip fin as it closes the AC lids.
