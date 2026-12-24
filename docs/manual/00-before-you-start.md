# Chapter 00 — Before you start

<!-- style: plain -->

Six short lessons that get the kit, the bench and your hands ready, each taught right before the work that needs it. When they are done, Ch 01 can start the moment the frame extrusions come out of the box, and no later chapter stops for a missing skill.

**What you're building in this chapter:** Nothing is built yet. You come out of this chapter with four things. **Sorted fasteners**: every screw in a labelled tray, and the names to ask for them by. **The manual's language**: how its drawings show what is new, which way the machine faces and how a frame joint works. **Seven prepared linear rails**, the hardened steel bars and ball-bearing carriages that carry the toolhead, the gantry and the gantry's four corners: washed clean of their shipping oil, packed with grease, wiped and labelled. A rail can only be greased before it is screwed down, which is why it is done here. **A heat-set technique**: the insert press set up and its temperature found on a practice piece, ready for the 133 brass inserts (of the kit's 153) that give printed parts their metal threads. The lessons sit right before the work that needs them; *How this chapter is used* below gives the order, and the step numbers do not run in page order.

```mascot
pose: kitday
caption: Kit day is a counting day. The printer inside the box is currently a rumour.
```

**Time:** 3.0–4.5 h hands-on, first build (survey §5.1 P00; the `Pause:` lines sum to ~4.4 h, of which ~1.4 h was done before the first build session). Rail prep is about 70 min of it, plus the IPA dry.

**Sessions:** 10 × ~30 min. Six are the lessons, one is the adult kit check, and three were finished before the build. Every minute figure is a first-build estimate.

**Prerequisites:**

- **Print batch B00 — Calibration & jigs** ([print/B00-calibration-and-jigs.md](print/B00-calibration-and-jigs.md)) is printed, with **Gate A** (the cube, Step B00.5) and Gate B's caliper row (Step B00.7) passed. Lesson 6 here, Steps 00.13–00.16, *is* Gate B's insert row. Two more Gate B rows need kit parts: a real 625-2RS pressed by thumb into `z_drive_retainer_a`, and the `MGN12_rail_guide` on a real MGN12 rail. This chapter uses the `Heatset_Practice` coupon and both rail-guide sizes from that plate, and nothing else from B00.
- The kit, counted. The inventory is in *Already done before the build*; the adult kit check, Step 00.33, repeats the five details later chapters depend on.
- The three printed hardware trays, for Lesson 2.

**Tools**

- Digital caliper, 150 mm
- Machinist square, 150 mm, DIN 875/2 or better
- Flat reference surface (the kitchen stone counter, verified in Step 00.10)
- Steel rule / straightedge ≥ 600 mm
- Feeler gauge set
- **Mintion Nutopress Pro** insert press with its **M3** tip (owned): sets every insert whose part fits under it, from Gate B on. Its throat is 54 mm (2⅛ in, tip axis to column, measured 2026-11-05), which reaches every insert on every printed part
- Fallback only, for an insert the press cannot reach: the X-Tronic soldering iron (**900M-T** tip fitting, Hakko FX888D-style sleeve with a thumb ring) with the LDO brass M3 heat-set tip from the kit, which fits nothing else. [src](https://docs.ldomotors.com/guides/heatset-insert-tool-guide)
- Hex drivers 1.5 / 2 / 2.5 / 3 / 4 mm: the kit wrenches or the Fabreeko precision set
- Flush cutters
- 10 ml syringe with a blunt tip (grease delivery), or use the grease tube nozzle
- 2 mm drill bit (supplied), 2.5 mm slot screwdriver (supplied)
- Clean towel, for drying the rails after the IPA soak

**Consumables:** IPA ≥ 90% (isopropyl alcohol; enough to cover a 400 mm rail inside its own shipping bag, seven times over); Super Lube 21030 synthetic grease; nitrile gloves; lint-free cloth; masking tape (labels, and the rail end stops); permanent marker.

**Read first**

- **Grease a rail before it is screwed down.** The method needs the back of the rail, and once a rail is on an extrusion you cannot reach it.
- **A carriage that slides off its rail spills its balls, and a dropped one is ruined.** Tape every carriage the moment a rail leaves its bag (Step 00.17).
- **No iron, heater or flame in the room while the rails soak in IPA** (Step 00.18).
- **The adult works the insert press.** Its tip burns at a touch (Step 00.14).
- **Heat-set inserts go in per print batch, before the part enters any assembly.** One missed insert in a Z drive means taking out six M3×40 and lifting the shaft assembly.

<!-- reference -->

**Printed parts** — batch **B00**, all Galaxy Black ASA on the Core One+

Parts arrive in the bins named below (see the bin map in print/README.md#bins); check the bin label's list before you start.

| Looks like | STL | Bin | Repo path | Qty | Colour |
|---|---|---|---|---:|---|
| ![](assets/parts/Voron_Design_Cube_v7.png){ width=96 } | `Voron_Design_Cube_v7.stl` | 00-jigs | Voron-2 `STLs/Test_Prints/` | 1 | Black |
| ![](assets/parts/Heatset_Practice.png){ width=96 } | `Heatset_Practice.stl` | 00-jigs | Voron-2 `STLs/Test_Prints/` | 1 | Black |
| ![](assets/parts/MGN12_rail_guide_x2.png){ width=96 } | `MGN12_rail_guide_x2.stl` | 00-jigs | Voron-2 `STLs/Tools/` | 2 | Black |
| ![](assets/parts/MGN9_rail_guide_x2.png){ width=96 } | `MGN9_rail_guide_x2.stl` | 00-jigs | Voron-2 `STLs/Tools/` | 2 | Black |
| ![](assets/parts/pulley_jig.png){ width=96 } | `pulley_jig.stl` | 00-jigs | Voron-2 `STLs/Tools/` | 1 | Black |
| ![](assets/parts/z_drive_retainer_a_x2.png){ width=96 } | `z_drive_retainer_a_x2.stl` | 02-Z0 | Voron-2 `STLs/Z_Drive/` | 1 | Black |

`z_drive_retainer_a` is on the jig plate as the bearing press-fit coupon — Gate B's bore test, Step B00.7 — and it is a real part you will fit in Ch 02; nothing is wasted.

**Hardware** (chapter totals)

| Fastener / part | Qty | Note |
|---|---|---|
| Heat-set insert, brass, M3×H5 from the KADRICK kit already on the bench, not the Voron kit — the STL pockets are 5.0 mm deep with a ~4 mm bore; shank ~4 mm `(verify on bench)` | 7 | the practice coupon's seven pockets, set at Gate B (Step B00.7) before the kit — Steps 00.13–00.15 are that session, on the insert press. All 153 kit inserts stay for the build |
| — no other kit hardware is consumed in this chapter — | 0 | every rail and PCB goes back in its bag; the fasteners go into the printed trays (Step 00.12) |

**Notes behind "Read first"**

- **The rails ship dry and must be cleaned and packed before they go on an extrusion.** The flip-and-pack method needs access to the *back* of the rail. Once a rail is bolted to a 2020 you cannot do this (survey §5.2 W9). [src](https://docs.ldomotors.com/guides/rail-grease-guide)
- **A rail carriage will slide off its rail and spill its bearing balls, and dropping one ruins it.** Tape every carriage in place the moment you unbag a rail — the MGN12 comes out first, at Gate B (Step B00.7), so tape it there — and fit the two end-stop bands before the soak (Step 00.17; manual p.24, p.26).
- **Heat-set inserts go in per print batch, before the part enters any assembly.** One missed insert in a Z drive means taking out six M3×40 and lifting the shaft assembly (survey §5.2 W3).
- **Caliper the deck panel during inventory.** LDO's guides and your kit's paper sheet say 4 mm, LDO's web BOM says 3 mm. B01-P2 prints both `deck_support_*` sets; this decides which one you fit, and it is a Ch 02 step, not a Ch 11 one (survey §4.3).
- **Post the Discord question on day one** (Step 00.32). It has multi-day answer latency and gates batches B06 and B07.

**Sources for this chapter:**

- [LDO batch BOM index](https://docs.ldomotors.com/en/voron/voron2/350-bom/home) — find your batch tile from the kit serial
- [LDO 350 Rev D+ BOM](https://web.archive.org/web/20260630002705/https://docs.ldomotors.com/en/voron/voron2/350_BOM/Rev_D+) — the inventory checklist and every count in this chapter
- [LDO printed parts guide (Rev D)](https://docs.ldomotors.com/en/voron/voron2/printed-part-guide-rev-d) — which parts LDO supplies printed
- [LDO Nitehawk-SB V2 board doc](https://docs.ldomotors.com/en/Toolboard/nitehawk-sb-v2) — the Rev D+ toolboard identification markers
- [LDO XY endstop cable guide](https://docs.ldomotors.com/en/guides/xy-endstop-cable-reconnecting-guide) — the mislabelled XY endstop cable batch
- [LDO rail grease guide](https://docs.ldomotors.com/guides/rail-grease-guide) — degrease, flip-and-pack, wipe
- [LDO heat-set insert tool guide](https://docs.ldomotors.com/guides/heatset-insert-tool-guide) — the fallback brass tip: tongue adjustment and temperature technique
- [LDO Klipper config `leviathan-printer-rev-d-sbv2.cfg`](https://raw.githubusercontent.com/MotorDynamicsLab/LDOVoron2/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg) — the config Ch 12 loads for this toolboard; the `stm32g0b1xx` serial ID it expects is from the Nitehawk-SB V2 board doc
- [Voron 2.4r2 assembly manual (pinned `de7e89d`)](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf) pages 4–11, 24–26, 31 — print spec, filenames, fastener names, drivers, blind joints, exploded-view conventions, rail handling, inserts
- [Voron-2 `STLs/Tools`](https://github.com/VoronDesign/Voron-2/tree/de7e89d/STLs/Tools) and [Voron-2 `STLs/Test_Prints`](https://github.com/VoronDesign/Voron-2/tree/de7e89d/STLs/Test_Prints) — the B00 jigs and the practice coupon
- [survey](../voron-build-instructions-survey.md) §4.1, §4.3, §5.2, §7.4, §7.5 · [print plan](../voron-print-plan.md) §1.2, §1.4
- Mirrored images in this chapter are LDO Motors' (the heat-set and rail-grease guides on docs.ldomotors.com, and the Nitehawk-SB-V2 repo), used with attribution; see `assets/remote/00-before-you-start/SOURCES.txt`. Every step keeps the original URL on its `Source:` line.

**Video coverage (Steve Builds, pre-release LDO kit — differs from Rev D+):** [Part 1 @0:02:04](https://www.youtube.com/watch?v=feTxcc0LIWM&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=124s) (+11m), [Part 1 @0:12:11](https://www.youtube.com/watch?v=feTxcc0LIWM&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=731s) (+8m), [Part 1 @0:50:02](https://www.youtube.com/watch?v=feTxcc0LIWM&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=3002s) (+6m), [Part 1 @1:54:10](https://www.youtube.com/watch?v=feTxcc0LIWM&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=6850s) (+39m), [Part 1 @2:05:13](https://www.youtube.com/watch?v=feTxcc0LIWM&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=7513s) (+19m), [Part 1 @2:32:52](https://www.youtube.com/watch?v=feTxcc0LIWM&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=9172s) (+32m), [Part 1 @3:11:45](https://www.youtube.com/watch?v=feTxcc0LIWM&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=11505s) (+10m)

This manual also links timestamps from **Steve Builds'** eleven-part *LDO Voron 2.4 Kit Build* playlist — livestreams in which he assembles the **pre-release "feedback" kit** LDO shipped him in December 2021–January 2022 to review before the kit went on sale, the closest thing to a full video walkthrough of this machine. It is not this kit: Steve's build is Afterburner + Clockwork 1 on a BTT Octopus with a separate Raspberry Pi and a Euclid probe, where this build is Stealthburner + Clockwork 2.5 + Revo HF on a Nitehawk-SB V2 toolboard, a Leviathan carrying the Pi, an Omron inductive probe plus the LDO nozzle probe, and a Clicky-Clack door instead of the stock doors. Every step link that lands on a step where this matters carries a `(differs: …)` note; low-confidence links (the video's segment start rather than the exact moment) are collected instead in each chapter's `Video coverage` line, above. Links and timestamps only — no stills, clips, thumbnails, or transcript excerpts (`assets/video/SOURCES.txt`).

---

## How this chapter is used

This chapter is not read front to back. Each lesson sits right before the work that needs it, and [Tonight](00-tonight.md) and each step's **Next** button follow this order:

1. The **kit check**: one adult, ten minutes.
2. **Lessons 1 and 2**: name the fasteners, then sort them into the trays.
3. **Lessons 3 and 4**: read the manual's drawings, then put the rails in to soak.
4. **Ch 01**, the frame, while the rails dry.
5. **Lessons 5 and 6**: grease the rails and learn heat-set inserts. Then Ch 02.

The last section, *Already done before the build*, holds the inventory, tool, bin and print-rule steps finished before the first session; they stay as reference. Step numbers are unchanged, so they do not run in page order.

```mascot
pose: carry
caption: One bin per chapter now. The alternative is meeting every screw again at midnight, individually.
```

## Kit check

### Step 00.33 — Kit check: the five things later chapters depend on

(no image — see text)

**What you're looking at:** The kit is counted, so this is one short adult pass over five details that are cheap to check now and costly to discover mid-build. Each has its own step in *Already done before the build*, if you want the reasoning.

**Parts:**

- tool: digital caliper
- staged: the deck panel, in its film
- staged: the Nitehawk-SB toolboard, in its bag
- staged: the XY endstop cable

**Do:**

1. Caliper the deck panel and write the thickness on its film.
2. Confirm the toolboard is a V2.
3. Put the ten kinds of LDO printed part, 14 pieces, in their bin.
4. Find the four cast corner brackets.
5. Read the XY endstop cable labels: `XES / YES`.

**Check:** The deck thickness is written down, the toolboard is a V2, ten kinds of LDO part are binned, four brackets are found and the cable labels are read.

The reasoning lives at 00.4 (deck), 00.5 (toolboard), 00.6 (LDO parts) and 00.3 (brackets, cable labels). Labels that read **X Stop / Y Stop** instead mean the early, wrongly pinned cable: note it in the log, and re-pin it at [10.32](10-wiring.md#step-1032-repin-the-xy-endstop-cable-only-if-labelled-x-stop-y-stop) before it is plugged in.

Source: [LDO 350 Rev D+ BOM](https://web.archive.org/web/20260630002705/https://docs.ldomotors.com/en/voron/voron2/350_BOM/Rev_D+) · [LDO Nitehawk-SB V2 board doc](https://docs.ldomotors.com/en/Toolboard/nitehawk-sb-v2) · [LDO XY endstop cable guide](https://docs.ldomotors.com/en/guides/xy-endstop-cable-reconnecting-guide)

Pause: ~10 min since the last pause — adult only: the five kit details later chapters depend on are checked and written down. Nothing is open. Lesson 1 is next and needs only the fastener box and the manual.

## Lesson 1 — Name the fasteners

A screw called "M3×8 SHCS" is three facts: thread, length and head. This session teaches you to read them, along with the names of the nuts, bearings and spacers that go with the screws. After it, every parts list in this manual is one you can fill yourself.

### Step 00.25 — Fastener names, part 1 (p.7)

![Voron manual p.7](assets/manual-pages/manual-p007.png){ crop="0.10 0.18 0.88 0.86" }

**What you're looking at:** Manual p.7 draws each fastener beside its name, and every parts list in this manual uses those names exactly. A **BHCS** has a domed button head, an **SHCS** a plain cylinder, and an **FHCS** a cone with a flat top (countersunk).

**Parts:** none.

**Do:**

1. Read each name in the table and find its drawing on the page.
2. Pick up a few fastener bags and name the head in each. The bags go into the trays in Lesson 2.

| Name | What it is |
|---|---|
| **BHCS** | domed head, mostly M5 |
| **SHCS** | cylindrical head, the most common fastener in the machine |
| **FHCS** | countersunk cone head, flat top |
| **Self-tapping** | screwed straight into plastic |
| **Hex nut** | M3 and M5 |
| **Heat-set insert** | brass, melted in |
| **T-nut, roll-in** | drops into an extrusion slot after assembly, used everywhere |
| **Hammerhead nut** | used **exclusively for panel mounting**; everything else takes a T-nut |

**Check:** You can tell a BHCS by its dome and an SHCS by its straight cylinder without reading a label.

**Helper:** Points to each drawing on the page as you read its name aloud.

Source: [Voron manual p.7](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=7)

---

### Step 00.26 — Fastener names, part 2, and the spacer substitution (p.8)

![Voron manual p.8](assets/manual-pages/manual-p008.png){ crop="0.13 0.18 0.90 0.88" }

**What you're looking at:** Manual p.8 is the second half: bearings, spacers, pulleys and set screws. **F695** and **625-2RS** are both ball bearings with a 5 mm hole (the bore). The F695 has a rim (a flange) and goes in the A/B drives; the plain 625-2RS goes in the Z drives.

**Parts:** none.

**Do:**

1. Read each row of the table and find its drawing on the page.
2. Note the word **shim**. The manual asks for one at every M5 location, and this kit gives you something else, named below.

| Part | Spec |
|---|---|
| **F695** flanged bearing | 5×13×4 mm — A/B drives, front idlers, XY joints; 20 in the kit |
| **625-2RS** bearing | 5×16×5 mm — Z drives only; 12 in the kit |
| **shim** | DIN 988 |
| **washer** | DIN 125, M3 only |
| **pulley**, **idler** | GT2 |
| **set screw** | grub screw |
| **thumb nut** | bed spacer |

**Check:** You can tell the flanged 13 mm F695 from the plain 16 mm 625-2RS on sight, and you can say what this kit uses where the manual says "M5 shim".

**In this kit, "M5 shim" means the brass M5 1 mm precision spacer.** There are 46, and they replace the shim everywhere unless a step says otherwise. The one exception is manual p.104, which takes the black M5 washer; that one is cosmetic. [src](https://docs.ldomotors.com/voron/voron2/build-faq)

The 16-tooth (16T) and 20-tooth (20T) GT2 pulleys look nearly identical: 16T goes on the Z motors, 20T everywhere else. Bag them separately during Ch 02 prep.

Source: [Voron manual p.8](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=8) · [LDO Build Notes (Rev D)](https://docs.ldomotors.com/voron/voron2/build-faq)

---

### Step 00.7 — Lay out what the kit already gives you

![LDO brass M3 heat-set tip — dimensioned drawing](assets/remote/00-before-you-start/heatset_dim.png)

**What you're looking at:** The kit brings its own tools: four L-shaped hex wrenches and a 1.5 mm hex screwdriver, a 2.5 mm slot screwdriver, a 2 mm drill bit, a brass brush, and a brass **heat-set insert tip** for a soldering iron. The drawing shows the tip's tongue: 2.4 mm across, 5.0 mm long.

**Parts:**

- tool: hex wrench 1.5 mm (the kit sheet calls it a hex screwdriver)
- tool: hex wrench 2 mm
- tool: hex wrench 2.5 mm
- tool: hex wrench 3 mm
- tool: hex wrench 4 mm
- tool: slot head screwdriver 2.5 mm
- tool: brass heat-set insert tool, M3
- tool: drill bit 2 mm
- tool: brass brush
- Aluminium handle ×2

**Do:**

1. Lay the kit tools on the bench, not back in the box.
2. Use the table to say which hex size drives each screw. Nothing needs a 5 mm hex.
3. Bag the two aluminium handles for Ch 11.

| Fastener | Drive |
|---|---|
| M3 BHCS/FHCS | 2 mm |
| M3 SHCS | 2.5 mm |
| M4 BHCS | 2.5 mm |
| M5 BHCS | 3 mm |
| M5 SHCS | 4 mm |
| Set screw | 1.5–2 mm |

**Check:** You count four L-wrenches, the 1.5 mm hex screwdriver, one slot screwdriver, one brass tip with its two knurled adjuster nuts, and one drill bit.

**Helper:** Lays the kit tools out and counts four wrenches, the hex screwdriver, one tip and one drill bit.

The frame's M5 BHCS takes the 3 mm hex.

Source: [LDO 350 Rev D+ BOM](https://web.archive.org/web/20260630002705/https://docs.ldomotors.com/en/voron/voron2/350_BOM/Rev_D+) · [LDO heat-set insert tool guide](https://docs.ldomotors.com/guides/heatset-insert-tool-guide)

---

**You can now:** read a fastener's name off its bag, thread, length and head, and pick the hex size that drives it.

Pause: ~20 min since the last pause — the kit tools are laid out and the handles are bagged for Ch 11. Nothing is open to dust. Lesson 2 empties the fastener bags into the trays.

## Lesson 2 — Sort the kit into the trays

This session puts the names to work. Every bag of screws goes into the compartment whose label matches it, so for the rest of the build you find a screw by reading a label. Sizes that differ by a few millimetres cannot be told apart once they are mixed, so you match before you tip.

### Step 00.12 — Empty the fastener bags into the hardware trays

(no image — see text)

**What you're looking at:** The *Fasteners, Tools & Misc* box goes into the three printed hardware trays. Each compartment's label gives size, head and kit count. M3×8, M3×12 and M3×16 differ only by a few millimetres of length, so mixing them is easy and un-mixing them is not.

**Parts:**

- staged: *Fasteners, Tools & Misc* box
- tool: printed hardware trays A, B and C

**Do:**

1. Read a bag against a compartment label: thread, length and head must all match.
2. Tip the whole bag in, corners included.
3. Flatten the empty bag and keep it in the kit box as a spare.

**Check:** Every compartment holds one size that matches its label, and every bag is empty, flat and in the kit box.

**Helper:** Reads each bag's label aloud and points to the compartment with the same label.

Between sessions, stack the trays; each one closes the one below. The motion bags (bearings, pulleys, idlers and shafts) have no compartment and stay sealed in their box.

Source: [LDO 350 Rev D+ BOM](https://web.archive.org/web/20260630002705/https://docs.ldomotors.com/en/voron/voron2/350_BOM/Rev_D+) · [print plan § Bench prints](print/README.md#bench-prints-outside-the-plates) · [Video: Part 1 @2:05:08](https://www.youtube.com/watch?v=feTxcc0LIWM&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=7508s)

---

**You can now:** find any screw the manual names by reading a tray label.

Pause: ~25 min since the last pause — the fastener bags are emptied into trays A–C and the trays are stacked. Lesson 3 is reading: it needs the manual, the drivers and a notebook.

## Lesson 3 — Read the drawings

The official Voron manual explains almost everything with pictures. This session teaches how those pictures talk: which driver a screw wants, how a blind joint holds two extrusions together with one hidden screw, and what the colours in a drawing mean. The frame in Ch 01 is built from exactly these pages. You also start the log that the whole build writes its measurements in.

### Step 00.27 — Drivers (p.9)

![Voron manual p.9](assets/manual-pages/manual-p009.png){ crop="0.09 0.22 0.72 0.82" }

**What you're looking at:** Manual p.9 shows the drivers. A **ball-end** driver has a rounded tip that still turns a screw when it is held at an angle, the only way to reach several screws in this printer. A plain hex tip grips more of the socket, so it is the one for force.

**Parts:**

- tool: ball-end hex driver 2 mm
- tool: ball-end hex driver 2.5 mm
- tool: ball-end hex driver 3 mm
- tool: straight 2.5 mm hex tip

**Do:**

1. Put **ball-end** drivers in 2.0, 2.5 and 3.0 mm on the bench.
2. Add a straight 2.5 mm tip. The **2.5 mm** size does the most work in the build.
3. Keep the kit's L-wrenches as backup where a handle will not fit.

**Check:** Ball-end 2, 2.5 and 3 mm drivers are on the bench, with a straight 2.5 mm tip: the kit wrench's short arm (verify on bench).

Source: [Voron manual p.9](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=9)

---

### Step 00.28 — Blind joints (p.10)

![Voron manual p.10](assets/manual-pages/manual-p010.png){ crop="0.12 0.20 0.90 0.73" }

**What you're looking at:** Manual p.10 shows the **blind joint**, the joint the whole frame is built from. A button-head screw threads into the end of one extrusion. Its head slides into the slot of the other extrusion, and you tighten it through a small access hole in that extrusion's side.

**Parts:** none.

**Do:**

1. Watch the [blind-joint video](https://voron.link/onjwmcd) once.
2. On the drawing, find the screw, the slot its head slides into, and the access hole. The screw goes in *before* the two extrusions are brought together, and is tightened through the hole afterwards.

**Check:** You can point at the access hole on the p.10 drawing and say which way the BHCS goes in.

Source: [Voron manual p.10](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=10) · [blind-joint video](https://voron.link/onjwmcd) · [Video: Part 1 @0:54:58](https://www.youtube.com/watch?v=feTxcc0LIWM&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=3298s)

---

### Step 00.29 — How to read an exploded view, and the page-number contract (p.11)

![Voron manual p.25](assets/manual-pages/manual-p025.png){ crop="0.06 0.17 0.92 0.90" }

**What you're looking at:** Manual p.25 shows every drawing rule at once; p.11 itself is only a divider page. Blue is what you add, grey is what you already built, green is a printed jig, and the small cube says which way round the machine is drawn.

**Parts:** none.

**Do:**

1. Go through the table with p.25 open and find each item on the page.

| In the drawing | Meaning |
|---|---|
| **blue** part | what you are adding at this page |
| **grey/white** | structure you have already built |
| **blue rounded pill** | names a part or fastener, with a leader line to it |
| wireframe cube, top-left, labelled *Top / Back / Front* | which way round the machine you are looking |
| **green** | a printed jig or tool, not a machine part |
| plain dimension arrow with a bare number | a millimetre gap you must leave |
| red heading | section title or warning |

Page numbers are safe to rely on. The official PDF has not changed since **2023-07-18**, and LDO's Build Notes are indexed to its pages, so every `p.XX` in these chapters points at a page that will not move. Divider pages like p.11 have no assembly content: an empty-looking page is not a missing step.

**Check:** You can open any manual page for Ch 02 and say, without reading the text, which part is new and which way the machine is facing.

Source: [Voron manual p.11](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=11) · [Voron manual p.25](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=25)

---

### Step 00.30 — Start the measurement log

(no image — see text)

**What you're looking at:** A handful of numbers in this build cannot be worked out again later: the deck panel thickness, the frame diagonals, the belt frequency and the probe's accuracy figure. Each one decides something several chapters on, so they go in a log.

**Parts:**

- tool: notebook, or a shared note on the iPad

**Do:**

1. Start a log with one line per measurement: what was measured, the number, the date, and the step it came from. The helper keeps it.
2. Give the four measurements below a line each, so every one has a place waiting.

| Measurement | Where it comes from |
|---|---|
| deck panel thickness | Step 00.4, on kit day; B01 printed both clip sets, so it only picks one |
| frame diagonals | Ch 01 |
| belt frequency | Ch 07, and again in Ch 14 |
| `PROBE_ACCURACY` sigma | Ch 13 |

**Check:** The log exists and holds the flat-reference gap and the deck panel thickness.

**Helper:** Rules the log columns and writes in each number you call out.

Source: [survey](../voron-build-instructions-survey.md)

---

**You can now:** look at a page of the Voron manual and say which part is new, which way the machine faces, and how a blind joint is tightened.

Pause: ~20 min since the last pause (pre-kit) — the drivers are out and the measurement log is started. Nothing physical is in progress. Lesson 4 soaks the rails; have the IPA, gloves and masking tape on the bench before a rail leaves its bag.

## Lesson 4 — Soak the rails

A linear rail carries a moving part of the printer on a block full of small steel balls, and if the block runs off the end, the balls spill out. This session teaches how to handle a rail, and why it gets a bath: the rails ship coated in an oil that protects them but does not lubricate, so it is washed out with alcohol before any grease goes in. Then they need hours to dry, and building the frame gives them that.

### Step 00.17 — Unbag the rails and immobilise every carriage

![Voron manual p.26](assets/manual-pages/manual-p026.png){ crop="0.20 0.25 0.80 0.82" }

**What you're looking at:** A **linear rail** is a hardened steel bar with a groove down each side, and the **carriage** is the block that rides along it on steel balls. If the carriage runs off the end, the balls fall out.

**Parts:**

- 1× `LDO-SLR12H-400Z1` stainless MGN12H (X axis)
- 6× `LDO-SLR9H-400Z0` stainless MGN9H (2× Y, 4× Z)

**Do:**

1. Work on one rail at a time, flat on the bench.
2. Slide it part-way out of its bag and tape the carriage to the rail.
3. Wrap a band of tape **15 mm from each end** as an end stop, take the carriage tape off again, and put the rail back in its bag.

**Check:** Seven rails are back in their own bags, each with two end stops on, none was dropped, and the bags lie flat, not stacked.

**Helper:** Holds the rail flat on the bench while you tape the carriage and the end stops.

⚠ The carriage is designed to slide freely, which includes sliding off the end and spilling its ball bearings. Never work over the floor, never let a rail hang vertically with an untaped, unstopped carriage, and never let one fall: a dent or nick anywhere on the raceway makes that rail misbehave for the life of the machine.

Manual p.26 asks for every carriage to be taped in place, or the rail's plastic stoppers refitted; the 15 mm tape bands are our own working figure. A small zip tie round the rail does the same job and is not softened by IPA; plastic end stoppers work too, if your rails shipped with them.

Source: [Voron manual p.26](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=26) · [Voron manual p.24](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=24) · [LDO rail grease guide](https://docs.ldomotors.com/guides/rail-grease-guide) · [Video: Part 1 @1:54:03](https://www.youtube.com/watch?v=feTxcc0LIWM&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=6843s)

---

### Step 00.18 — Degrease: IPA soak, then dry completely

![LDO — rails soaking in IPA](assets/remote/00-before-you-start/soaking_rails3.jpg)

**What you're looking at:** The rails ship coated in a shipping oil, which protects them but is not a lubricant. LDO's method washes it out with IPA (isopropyl alcohol), using the rail's own bag as the soak tray.

**Parts:**

- staged: the seven rails, end stops on
- consumable: IPA ≥ 90%
- consumable: nitrile gloves
- tool: clean towel

**Do:**

1. Hold the bag opened end up and pour in **IPA ≥ 90%** until the rail is covered. Keep that end up.
2. Soak for about **10 minutes**, sliding the carriage between the end stops now and then. Meanwhile, start the next rail.
3. Drain the bag and lay the rail on the towel to dry.

**Check:** There is no oil film on the rail's grooves and no wet IPA showing, both end-stop bands are still tight, and the carriage runs dry and slightly notchy. [src](https://docs.ldomotors.com/guides/rail-grease-guide)

⚠ Gloves on and window open for the soak, with no iron, heater or flame running in the room. IPA softens masking-tape adhesive, so re-wrap any end-stop band that has slipped before the grease goes in.

The Nero 3D video linked from manual p.24 demonstrates this whole procedure: [voron.link/agu0nes](https://voron.link/agu0nes).

Source: [LDO rail grease guide](https://docs.ldomotors.com/guides/rail-grease-guide) · [Voron manual p.24](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=24) · [Nero 3D rail prep video](https://voron.link/agu0nes) · [Video: Part 1 @2:20:52](https://www.youtube.com/watch?v=feTxcc0LIWM&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=8452s)

---

**You can now:** handle a linear rail without losing its carriage, and say why the shipping oil comes out before any grease goes in.

Pause: ~30 min since the last pause — all seven rails are soaked, end stops on, and laid out on a towel to dry. This is a real wait: the IPA must evaporate completely (an hour at least, overnight is better) before grease goes in. Build the frame, Ch 01, while they dry; the grease is Lesson 5.

**Next:** [Ch 01 Step 01.1](01-frame.md#step-011-verify-the-flat-reference-surface)

## Lesson 5 — Grease the rails

The balls inside a carriage need grease, and the way in is through the back of the rail, which is why this is done before a rail is screwed to anything. This session teaches LDO's flip-and-pack method and the rule that goes with it: grease belongs inside the carriage, never on the outside of the rail. You finish with seven labelled rails, each with a place in the machine.

### Step 00.19 — Flip and pack

![LDO — grease loaded into a syringe](assets/remote/00-before-you-start/grease_prep.jpg)
![LDO — packing the carriage through a rail mounting hole](assets/remote/00-before-you-start/grease_pack.jpg)

**What you're looking at:** This is LDO's **flip-and-pack** method. With the rail upside down, one of its mounting holes lines up with the carriage's ball tracks, so grease pushed through the hole reaches the balls without taking the carriage apart.

**Parts:**

- staged: one dried rail
- consumable: Super Lube 21030
- tool: 10 ml syringe with a blunt tip, or the tube nozzle

**Do:**

1. Check the rail is completely dry, then flip it so the carriage faces **downwards**.
2. Slide the carriage over one of the rail's mounting holes and push grease through the hole.
3. Keep going until grease **oozes out of the carriage**: LDO's sign that it is full.

**Check:** Grease shows where it oozed out of the carriage, and the carriage now runs smooth and silent along the rail, with no notchy feel.

Source: [LDO rail grease guide](https://docs.ldomotors.com/guides/rail-grease-guide)

---

### Step 00.20 — Clean the rail surface back to bare steel

(no image — see text)

**What you're looking at:** Grease belongs inside the carriage. The polished outside of the rail is a running surface, and any film left there collects dust and hair and feeds it into the balls. This step also tries both rail guides, the printed jigs that centre a rail on its extrusion.

**Parts:**

- staged: one greased rail
- consumable: lint-free cloth
- `MGN12_rail_guide_x2` ×2
- `MGN9_rail_guide_x2` ×2
- staged: C extrusion ×1, for the guide test

**Do:**

1. Slide the carriage from stop to stop to spread the grease inside.
2. Wipe every trace of grease off the **outside** of the rail.
3. Clip each guide over its rail on a C extrusion, with **light finger pressure** only, then wipe the C.

**Check:** The rail looks clean and dry, the carriage slides smoothly and silently, and both guide sizes seat with light finger pressure, which you write in the log.

**Helper:** Clips each rail guide over the rail and says whether it seats with light finger pressure.

A guide that will not seat, with Gate A and Gate B both passed, is more likely caught on a rough edge (a burr) on the extrusion or a string of plastic in the guide than wrong in shape. Clean both and try again before you blame the print.

Source: [LDO rail grease guide](https://docs.ldomotors.com/guides/rail-grease-guide) · [Video: Part 1 @1:58:46](https://www.youtube.com/watch?v=feTxcc0LIWM&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=7126s)

---

### Step 00.21 — Label and bag the seven rails by destination

(no image — see text)

**What you're looking at:** One rail is the MGN12H, which carries the toolhead on X. The six MGN9H rails split into two Y rails for the gantry and four vertical Z rails. Labelling them now stops a mix-up in Ch 02 and Ch 05.

**Parts:**

- staged: the seven greased rails
- consumable: masking tape
- tool: marker
- consumable: storage bin ×1

**Do:**

1. Write a tape label for each rail: **X** for the MGN12H, **Y1/Y2** and **Z0/Z1/Z2/Z3** for the six MGN9H.
2. Tape each carriage in place and leave both end stops on. They stay until Ch 02 and Ch 05.
3. Bag each rail and store all seven in one bin.

**Check:** Seven rails are labelled and bagged, the end stops and carriage tape are intact on all seven, and the bin is stored flat and away from foot traffic.

**Helper:** Writes the seven rail labels X, Y1, Y2 and Z0 to Z3, and checks each bag.

Source: [LDO rail grease guide](https://docs.ldomotors.com/guides/rail-grease-guide) · [LDO 350 Rev D+ BOM](https://web.archive.org/web/20260630002705/https://docs.ldomotors.com/en/voron/voron2/350_BOM/Rev_D+) · [Video: Part 1 @1:54:30](https://www.youtube.com/watch?v=feTxcc0LIWM&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=6870s)

---

### Step 00.22 — Understand the rail jigs before you need them

![Voron manual p.25](assets/manual-pages/manual-p025.png){ crop="0.70 0.16 0.93 0.90" }

**What you're looking at:** Manual p.25 draws the rail guide in green, its colour for a jig. A **rail guide** clips over the extrusion and the rail and holds the rail centred while you start its screws. The `pulley_jig` sets how far along a motor shaft a pulley sits.

**Parts:**

- `MGN9_rail_guide_x2` ×2
- `MGN12_rail_guide_x2` ×2
- `pulley_jig` ×1

**Do:**

1. Put both rail-guide sizes back with the jigs. The rails stay bagged.
2. Keep the `pulley_jig` in bin 00-jigs. It sets the A and B motor pulley heights in Ch 04.

**Check:** Both guide sizes have been fitted: the MGN12 on the bare rail at Gate B, and both on the extrusion at Step 00.20.

Three rules for fitting rails, kept here for later. On the Ch 05 Y rails, LDO's note on manual p.88 says to skip the end holes and start at the **second hole from each end**. Tighten from the **centre outward** so the rail pulls flush (p.24). Leave **~3 mm** between a Z rail's lower end and the bottom frame extrusion (p.25). [src](https://docs.ldomotors.com/voron/voron2/build-faq)

Source: [Voron manual p.25](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=25) · [Voron manual p.24](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=24) · [LDO Build Notes (Rev D)](https://docs.ldomotors.com/voron/voron2/build-faq) · [Voron-2 `STLs/Tools`](https://github.com/VoronDesign/Voron-2/tree/de7e89d/STLs/Tools)

---

**You can now:** pack a rail carriage with grease from the back, and say why the outside of the rail is wiped back to bare steel.

Pause: ~40 min since the last pause — all seven rails greased, wiped back to bare steel, labelled X / Y1 / Y2 / Z0–Z3 and bagged, and both guide sizes test-fitted. Rail prep is per-rail work, so if you have to stop earlier, stop after a rail is packed, wiped and bagged, never with a carriage half-packed.

## Lesson 6 — Heat-set inserts

A **heat-set insert** is a small brass sleeve, threaded inside, that is pressed in hot so the plastic melts around it and a printed part gets a metal thread. This session finds the right temperature on a practice piece and teaches what a good insert looks like. The adult works the press, whose tip burns at a touch; the helper judges each finished insert.

### Step 00.13 — Fit the M3 tip in the press and set the height stop

(no image — see text)

**What you're looking at:** The Nutopress Pro is an insert press: a 90 W soldering iron on a slide, lowered by a lever over a clamp. Its height stop fixes how far the tip travels, so every insert ends at the same depth. This build uses its M3 tip.

**Parts:**

- staged: `Heatset_Practice` coupon
- staged: M3×H5 heat-set insert ×1 — from KADRICK kit
- tool: Nutopress Pro insert press, its M3 tip

**Do:**

1. With the press cold, fit the M3 tip and clamp the coupon flat.
2. Line a pocket up under the tip, using an insert as the guide.
3. Take the insert out, lower the tip onto the top of the coupon, and set the stop there.

**Check:** At the stop, the face of the tip sits level with the top of the coupon, so a seated insert ends flush.

The press's throat is 54 mm (2⅛ in), so it reaches any insert within 54 mm of one edge of its part. An insert it cannot reach, in a part too tall or wide or one already assembled, goes in with the X-Tronic iron and the kit's LDO brass tip: fit the tip to the cold iron and set its tongue to one insert's height. [src](https://docs.ldomotors.com/guides/heatset-insert-tool-guide)

Source: [Mintion Nutopress Pro product listing](https://www.3djake.com/mintion/nutopress-pro-heat-insert-press) (90 W, six tips M2–M8, 210 mm working height) · [LDO heat-set insert tool guide](https://docs.ldomotors.com/guides/heatset-insert-tool-guide) (fallback tip) · [Video: Part 3 @1:16:49](https://www.youtube.com/watch?v=ii14-2COjuA&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=4609s)

---

### Step 00.14 — Find the iron temperature on the practice coupon

![Voron manual p.31](assets/manual-pages/manual-p031.png){ crop="0.11 0.18 0.69 0.85" }

**What you're looking at:** Manual p.31 shows inserts, the blue pills, going into real Z-drive parts. The `Heatset_Practice` coupon is seven practice pockets, and this step uses them to find the press temperature for this plastic. It is also Gate B's insert row, Step B00.7.

**Parts:**

- `Heatset_Practice` coupon ×1
- M3×H5 heat-set insert ×7 — from KADRICK kit
- tool: Nutopress Pro insert press, its M3 tip

**Do:**

1. Start at the bottom of the press's temperature range and go up 10 °C at a time.
2. Stand each insert in its pocket by hand, narrow end down, then lower the tip straight down to the stop.

**Check:** The plastic goes very soft but not runny, the tip never stays down longer than seating takes, and the working temperature is written on tape on the press.

⚠ The tip burns at a touch. The adult works the press; the helper never does. Between inserts raise the head and leave it parked at the top, never reach under it, and keep a window open for the ASA fumes.

The 10 °C steps are our own method. LDO publishes no temperature, only a target: plastic "very soft but not runny". The [technique guide](https://voron.link/m5ybt4d) linked from manual p.31 shows the method. ASA behaves differently from the PLA in most insert tutorials, so find the temperature on this ASA coupon, not on a PLA scrap, or the number will be wrong for every kit insert.

Source: [Voron manual p.31](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=31) · [LDO heat-set insert tool guide](https://docs.ldomotors.com/guides/heatset-insert-tool-guide)

---

### Step 00.15 — Learn what a good insert looks like

(no image — see text)

**What you're looking at:** A good insert sits flush with the surface, stands square to it, and has not made the plastic around it (the boss) swell. A swollen boss will not fit the part next to it.

**Parts:**

- reused: the `Heatset_Practice` coupon and its seven inserts
- tool: Nutopress Pro insert press, its M3 tip

**Do:**

1. With the insert on its pocket, lower slowly and let the heat carry it down to the stop.
2. Hold for 2–3 s, then raise the tip straight up.
3. Look at each insert from two sides for squareness. One that stands above the surface gets one more pass.

**Check:** All seven inserts are flush, or stand no more than 0.2 mm above the surface, they are square, and no boss has bulged more than 0.2 mm.

LDO asks for flush; the 2–3 s hold and both 0.2 mm limits are our own working figures. A bulged boss is a technique fault, too hot or lowered too fast, never a slicer fault. On a real part with a free-standing boss, caliper the boss before and after; on the coupon the raised ring shows it. [src](https://docs.ldomotors.com/guides/heatset-insert-tool-guide) · print plan §1.4

Source: [LDO heat-set insert tool guide](https://docs.ldomotors.com/guides/heatset-insert-tool-guide) · [print plan](../voron-print-plan.md) · [Video: Part 1 @3:12:19](https://www.youtube.com/watch?v=feTxcc0LIWM&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=11539s)

---

### Step 00.16 — Plan the 153 inserts

(no image — see text)

**What you're looking at:** The manual marks every insert with the same blue *Heat Set Insert* pill and never gives a count, so the table below copies each chapter's own **Hardware** total. LDO ships **153** M3×5×4 inserts and the chapters fit **133**.

**Parts:** none.

**Do:**

1. Read down the table to see which chapters take the most inserts.
2. Count the inserts off each printed part as you set them.
3. Do each pass **per batch**, as the parts come off the plate, or at the step that closes the part, like 02.04.

| Insert pass belongs to | Where the count comes from | Count |
|---|---|---|
| Ch 02 — Z drive mains and retainers | p.31, STLs | **36** (7 × 4 retainers + 2 × 4 mains) |
| Ch 04 — `a_drive_frame_upper`, both tension arms | p.64 | **4** |
| Ch 05 — cable bridge | p.84, STL | **2** |
| Ch 07 — X carriage, probe bracket | p.129, Stealthburner manual p.68, STLs | **6** (2 per carriage half + 2 in the bracket) |
| Ch 08 — Clockwork 2.5, latch shuttle, guidler, chain anchor, printhead | Stealthburner manual pp.11–15, p.46; STLs | **17** |
| Ch 09 — inlet panel, bed WAGO mount | p.156, inlet STL; LDO printed-parts guide | **5** (3 + 2) |
| Ch 10 — COB light mounts, Z chain retainer brackets, TFT mount | LDO COB STLs, p.201 | **20** (16 + 2 + 2) |
| Ch 11 — skirts, bay fans and grills, Nevermore, exhaust cover | p.212, p.213, LDO Nevermore guide, STL | **35** (11 + 16 + 6 + 2) |
| Ch 14 — exhaust housing, Part H only | p.250 | **8** |
| **Fitted by the chapters** | sum of the rows above | **133** |
| **Supplied in the kit** | LDO Rev D+ 350 BOM | **153** |

Ch 01, 03, 06 and 12–13 fit none. The Clicky-Clack latch insert in Ch 11 comes with the door kit, not from these 153.

**Check:** The insert pass is written into your batch checklist as a gate, not a reminder.

LDO does not say whether 153 includes spares. The chapters leave 20 over, 28 if you skip Ch 14 Part H, and the practice seven are KADRICK inserts, so the spares stay for re-dos.

Source: [Voron manual p.31](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=31) · [LDO 350 Rev D+ BOM](https://web.archive.org/web/20260630002705/https://docs.ldomotors.com/en/voron/voron2/350_BOM/Rev_D+)

---

**You can now:** set a heat-set insert flush and square, and say why inserts go in before a part is assembled.

Pause: ~35 min since the last pause (pre-kit) — Gate B's insert row is done: the press's height stop is set, the working temperature is written on tape on the press and the seven KADRICK inserts fill the coupon's seven pockets. Raise and park the head, switch the press off and let the tip cool before you walk away; the kit's own 153 inserts stay in tray C for the build. Tick Checkpoint 00, then Ch 02 is next.

**Next:** [Ch 02 Step 02.01](02-z-drives.md#step-0201-lay-out-and-label-the-chapters-printed-parts), once every line of [Checkpoint 00](00-before-you-start.md#checkpoint-00) is ticked.

## Already done before the build

Finished before the first build session (Alex, 2026-12-15: the kit is complete and every tool is owned). These steps stay as reference for the reasoning behind a count, a tool or a bin; the catch-up button on the [plate board](../print/plate-board.md) ticks them. The Kit check at the top of the chapter repeats the five details later chapters depend on.

### Step 00.1 — Open the cartons without cutting into them

(no image — see text)

**What you're looking at:** Two shipping cartons and a blade. Carton 1 is the mechanical and electrical kit: extrusions, motors, rails, fasteners, boards. Carton 2 is the flat, fragile half: eight acrylic and polycarbonate panels and the 355 × 355 × 10 mm cast aluminium build plate.

**Parts:**

- tool: box cutter, blade set shallow

**Do:**

1. Check all six faces of each carton; log dents and punctures.
2. Score tape only, blade shallow: carton 2's panels and plate sit under the flaps.
3. Lift the plate out flat, never on edge; leave the rest boxed.

**Check:** No crushed corners, no rattle from carton 2, no oil through carton 1; every panel filmed both faces until Ch 11.

Tip: a good lamp, 1.5 × 1.5 m of clear floor, and one bin for all packaging. Check the bin for parts before it goes out.

Source: [LDO 350 Rev D+ BOM](https://web.archive.org/web/20260630002705/https://docs.ldomotors.com/en/voron/voron2/350_BOM/Rev_D+) · [survey](../voron-build-instructions-survey.md)

---

### Step 00.2 — Find the kit serial and open your batch BOM page

(no image — see text)

**What you're looking at:** The printed label on carton 1. Its serial ties your kit to a **batch BOM**, LDO's per-batch bill of materials. LDO's tiles still open the Rev D page, so the Rev D+ page is the inventory checklist for the next two steps.

**Parts:** none.

**Do:**

1. The serial reads `V2-YYMMDD####`: batch, pack date, four-digit kit number.
2. Open [350_BOM/HOME](https://docs.ldomotors.com/en/voron/voron2/350-bom/home) and open the batch tile whose `Kit#:` range contains your serial.
3. Print the [Rev D+ page](https://web.archive.org/web/20260630002705/https://docs.ldomotors.com/en/voron/voron2/350_BOM/Rev_D+) or open it on the iPad: your checklist.

**Check:** The tile opens `V2.4 350 BOM (Rev. D)`, as every tile does; you inventory against the Rev D+ page instead.

**Helper:** Reads the serial off the carton label and finds the batch tile that holds it.

⚠ **Rev D+ / LDO:** the index lists batches up to **2612** (re-checked 2026-12-15), every tile linking the Rev D page. This kit's BOM is the separate [Rev D+ page](https://web.archive.org/web/20260630002705/https://docs.ldomotors.com/en/voron/voron2/350_BOM/Rev_D+): Rev D minus the SD card, plus two ground wires and 20 blind-joint seals. Serial in no tile: use the Rev D+ page and ask Fabreeko for your batch sheet. [src](https://docs.ldomotors.com/en/voron/voron2/350-bom/home)

Source: [LDO batch BOM index](https://docs.ldomotors.com/en/voron/voron2/350-bom/home) · [LDO 350 Rev D+ BOM](https://web.archive.org/web/20260630002705/https://docs.ldomotors.com/en/voron/voron2/350_BOM/Rev_D+)

---

### Step 00.3 — Inventory carton 1, box by box

(no image — see text)

**What you're looking at:** Nine labelled boxes plus loose items: the mechanical and electrical half of the printer. The bags hold **SHCS** and **BHCS** screws, **roll-in T-nuts** and 153 brass **heat-set inserts**. The 18 extrusions are the frame; the seven motors drive Z, the A/B belts and the extruder.

**Parts:**

- staged: *Cable Kit 2.4-350* box
- staged: *Motion* box
- staged: *Electronics 1* box
- staged: *Electronics 2* box
- staged: *Fasteners, Tools & Misc* box
- staged: *Belts, Chains & Fans* box
- staged: *Linear Rail Kit* box
- staged: *Frame Kit 2.4-350* box
- staged: *Motor Kit* box
- C13 power cord ×1
- consumable: PVC wire duct ×5
- Revo HF hotend ×1
- DIN rail ×2
- Leviathan mainboard ×1
- Meanwell LRS-200-24 PSU ×1
- consumable: extrusion slot cover ×9

**Do:**

1. Work one box at a time against the BOM and tick `Check1`.
2. Count each fastener bag closed, each board through its antistatic bag, each rail bag unopened.
3. The counts below are the large, easy-to-be-short-on ones.

| Bag or kit | Count |
|---|---|
| M3×8 SHCS | 283 |
| M3 roll-in T-nut | 135 (the build uses 134) |
| M5 roll-in T-nut | 80 |
| M3 hammerhead | 75 (the build uses 73) |
| M5 precision spacer | 46 |
| Heat-set insert M3×5×4 | 153 |
| Zip tie | 100 |
| Frame kit, 18 extrusions | 340E ×1, 430D ×1, 450C ×2, 470A ×10, 530B ×4 |
| Motor kit, 7 motors | 1× 36STH20 E, 2× 42STH48-2004MAH A/B 0.9°, 4× 42STH48-2004AC Z 1.8° |
| Extrusion Blind Joint Seal, *Electronics 2* | 20 |
| Cast corner bracket for Step 01.16: on no LDO BOM, so count them here | 4 |
| DC Ground Wire and Extruder Motor Ground Wire, *Electronics 2* | 1 each |

**Check:** Every BOM line ticked, or written down as short, and the frame and motor kits match the table above.

**Helper:** Ticks each BOM line as you call out the count.

⚠ **Rev D+ / LDO:** in the *Cable Kit* box, read the labels on the XY endstop cable now. LDO documents a batch where they read **"X Stop / Y Stop"** instead of **"XES / YES"** and need re-pinning before they will work. Finding this in Ch 10 with the bay half-closed is much worse than finding it now. [src](https://docs.ldomotors.com/en/guides/xy-endstop-cable-reconnecting-guide)

Source: [LDO 350 Rev D+ BOM](https://web.archive.org/web/20260630002705/https://docs.ldomotors.com/en/voron/voron2/350_BOM/Rev_D+) · [LDO XY endstop cable guide](https://docs.ldomotors.com/en/guides/xy-endstop-cable-reconnecting-guide) · [Video: Part 1 @0:03:01](https://www.youtube.com/watch?v=feTxcc0LIWM&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=181s) (differs: pre-release Dec-2021 LDO kit — printed parts, packaging and some hardware were revised before Rev D)

---

### Step 00.4 — Inventory carton 2 and caliper the deck panel

(no image — see text)

**What you're looking at:** The eight flat panels and the plate. The **deck panel** is the acrylic floor of the chamber: it sits on the bed extrusions and separates the electronics bay below from the print chamber above. Its thickness decides which support clip you fit in Ch 02.

**Parts:**

- Deck panel, acrylic, black, 469×469 ×1
- Back panel, acrylic, black, 483×503 ×1
- Bottom panel, acrylic, black, 469×469 ×1
- Door panel, PC, clear, 241×503 ×2
- Side panel, PC, clear, 483×503 ×2
- Top panel, PC, clear, 483×483 ×1
- Magnetic pad ×1
- Spring steel flex plate ×1
- Build plate ×1
- tool: digital caliper

**Do:**

1. Count the panels against the BOM.
2. Peel back one corner of the **deck** film and caliper it at three points along one edge.
3. Write the number on tape stuck to the film, re-cover it, leave others filmed.

**Check:** Eight panels present, no cracks, no chips at the corners. You now have one number written down: the deck thickness.

**Helper:** Counts the eight panels against the BOM and writes the deck thickness on the tape.

⚠ **Rev D+ / LDO:** LDO's Build Notes p.29–30 and Printed Parts Guide say **4 mm**, as does the kit's paper sheet; LDO's web BOM says **3 mm**. B01-P2 carries both sets, `deck_support_3mm_x8` and `deck_support_4mm_x8` ([B01 deck note](print/B01-z-drive-assemblies.md)). Ch 02 lists the 4 mm set; a 3 mm reading swaps in the 3 mm set, and the other set is a spare. [src](https://docs.ldomotors.com/voron/voron2/build-faq)

Source: [LDO 350 Rev D+ BOM](https://web.archive.org/web/20260630002705/https://docs.ldomotors.com/en/voron/voron2/350_BOM/Rev_D+) · [LDO Build Notes (Rev D)](https://docs.ldomotors.com/voron/voron2/build-faq) · [LDO printed parts guide (Rev D)](https://docs.ldomotors.com/en/voron/voron2/printed-part-guide-rev-d)

---

### Step 00.5 — Verify you actually received a Rev D+ (Nitehawk-SB V2)

![LDO Nitehawk-SB V2 — board and connector pinout](assets/remote/00-before-you-start/nhsbv2_pcb_pinout.jpg)

**What you're looking at:** The Nitehawk-SB V2 **toolboard**: the small PCB on the toolhead that drives the hotend, fans, LEDs, probe and accelerometer over one cable. The `+` in Rev D+ *is* this board. The silkscreen in the drawing reads `LDO NiteHawk-SB V2.0.0`; read yours.

**Parts:**

- Nitehawk SB toolhead PCB ×1
- Stealthburner fan adapter ×1
- USB adapter PCB ×1

**Do:**

1. Touch bare metal first, then handle the board by its edges on its antistatic bag.
2. Check all four markers below against the V2 board doc.

| # | Marker |
|---|---|
| 1 | **PROBE**, **TH0**, **CT** and **Endstop** are JST-**PH 2.0 mm** pitch, visibly finer than the JST-XH 2.5 mm **E Motor** connector on the **back** of the board |
| 2 | a **secondary USB port** is present: JST-ZH 1.5 mm, 5-pin, labelled as the USB expansion port |
| 3 | the board-to-board header that mates with the fan adapter is **keyed** |
| 4 | the MCU is marked STM32G0B1, not RP2040 |

**Check:** All four markers present means Rev D+; any one absent means a V1 board, so stop and ask Fabreeko before going further. [src](https://docs.ldomotors.com/en/Toolboard/nitehawk-sb-v2)

**Helper:** Reads the four markers from the table aloud while you check each one on the board.

⚠ **Rev D+ / LDO:** the USB serial ID settles it, and Ch 12 reads it once the Pi is up: it must contain **`stm32g0b1xx`**. LDO's Rev D wiring guide expects `usb-Klipper_rp2040_…`, which is wrong for this kit. On `rp2040`, load `leviathan-printer-rev-d.cfg` instead of `leviathan-printer-rev-d-sbv2.cfg`; the wrong one mis-drives heater, thermistor, probe, fans and accelerometer. [src](https://github.com/MotorDynamicsLab/LDOVoron2/blob/main/Firmware/leviathan-printer-rev-d-sbv2.cfg) · survey §4.1 ①②

Source: [LDO Nitehawk-SB V2 board doc](https://docs.ldomotors.com/en/Toolboard/nitehawk-sb-v2) · [image: Nitehawk-SB-V2 `Images/nhsbv2_pcb_pinout.jpg`](https://raw.githubusercontent.com/MotorDynamicsLab/Nitehawk-SB-V2/42ae497/Images/nhsbv2_pcb_pinout.jpg) · [LDO Klipper config `leviathan-printer-rev-d-sbv2.cfg`](https://raw.githubusercontent.com/MotorDynamicsLab/LDOVoron2/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg)

---

### Step 00.6 — Set aside the ten LDO-supplied printed parts

(no image — see text)

**What you're looking at:** Ten printed parts LDO makes for you, in one bag: the pieces the Voron STL set does not cover or you cannot reproduce. They include the two Leviathan brackets, DIN clips, the nozzle-probe body, the bed WAGO mount and the clear Stealthburner LED diffuser.

**Parts:**

- Leviathan Bracket Left ×1
- Leviathan Bracket Right ×1
- NH Adapter Mount ×1
- DIN Clip ×4
- CW2 Chain Anchor Tilted ×1
- 2×3 Splitter Spacer ×2
- LDO Nozzle Probe ×1
- Bed WAGO Mount ×1
- Stealthburner LED Diffuser ×1, clear PETG
- CW2 PCB Spacer ×1

**Do:**

1. Count them and put them in their own labelled bin.
2. Do **not** print these; the print plan already excludes them, and you have no clear filament for the PETG LED diffuser.

**Check:** Ten part types accounted for, in one bin, labelled `LDO SUPPLIED — DO NOT PRINT`.

**Helper:** Counts the ten LDO parts into their bin and writes the DO NOT PRINT label.

⚠ **Rev D+ / LDO:** the USB-adapter mount base is supplied printed, but the **cover** changed for the V2 board. Plate **B07-P3** already prints the correct **V2** [`usb_adapter_mount_partial_cover.stl`](https://github.com/MotorDynamicsLab/Nitehawk-SB-V2/blob/master/STLs/usb_adapter_mount_partial_cover.stl) into bin `08-CW2`, plus a spare V1 cover in `spare-alt`. Fit the V2 one. [src](https://docs.ldomotors.com/en/Toolboard/nitehawk-sb-v2) · survey §4.1 ⑤

Source: [LDO printed parts guide (Rev D)](https://docs.ldomotors.com/en/voron/voron2/printed-part-guide-rev-d) · [LDO Nitehawk-SB V2 board doc](https://docs.ldomotors.com/en/Toolboard/nitehawk-sb-v2) · [Nitehawk-SB-V2 `STLs/`](https://github.com/MotorDynamicsLab/Nitehawk-SB-V2/tree/master/STLs)

---

Pause: ~40 min since the last pause — both cartons inventoried and repacked, every fastener bag closed, the deck thickness written on its film and the ten LDO-supplied parts in their own bin. Nothing is open to dust.

### Step 00.8 — Settle the tool list: owned vs. buy

(no image — see text)

**What you're looking at:** No parts, a purchasing decision. The column that matters is *First needed*: it says which chapter stops dead without that tool, so anything marked Ch 00 or Ch 01 has to be on the bench before the kit lands.

**Parts:** none.

**Do:** Work down this table and buy what is missing. Column *First needed* is the chapter that stops without it.

| Tool | Status | First needed |
|---|---|---|
| Precision hex driver set of 5, ball-end | **Bought** — Fabreeko, in the kit order | Ch 02 (Ch 01 uses the kit's 3 mm key) |
| Hex wrenches 1.5–4 mm | **In the kit** | Ch 01 |
| Flat reference surface | **Resolved** — kitchen stone counter, verified in Step 00.10 | Ch 01 |
| Digital caliper, 150 mm | **Owned** — iGaging Absolute Origin, bought 2026-09-07 | Ch 00 (deck gate, cube gate) |
| Machinist square, 150 mm DIN 875/2 | **Owned** — PEC 6 in, bought 2026-09-07 | Ch 01 (frame squaring) |
| Heat-set insert press, Mintion Nutopress Pro | **Owned** — arrived 2026-11-05. 90 W iron on a lever rail, height stop, six tips; its M3 tip sets every insert whose part fits under it. Throat 54 mm (2⅛ in), measured 2026-11-05: it reaches every printed part | Ch 00 (Gate B insert practice) |
| Temperature-controlled soldering iron, 900M-T tip fitting | **Owned** — X-Tronic. Fallback only, with the LDO tip, for an insert the press cannot reach; with its own soldering tip, the iron for the Nevermore bridge PCB | only if a part will not fit under the press; Ch 11 (11.33, soldering) |
| LDO brass M3 heat-set tip | **In the kit** — the X-Tronic's fallback tip, fitted on kit day. Nothing is bought to bring it forward | kit day, fallback only |
| Flush cutters | **Owned** — Hakko CHP-170, bought 2026-09-07 | Ch 07 (belts), Ch 10 (zip ties) |
| Torque screwdriver 0.5–3 N·m | **Buy — optional.** No Voron or LDO source publishes a torque figure for any fastener in this build; this manual never invents one. Buy it for repeatability across the 283 M3×8, not to hit a spec | Ch 01 |
| T10 Torx driver | **Buy** | Ch 05 (titanium backer FHCS cam out easily in countersinks) |
| Multimeter | **Buy if not owned** | Ch 00a (bought and proved before the kit), then Ch 08; mandatory at Ch 10 Checkpoint #1 |
| Infrared (non-contact) thermometer | **Buy if not owned** — one bench reading of the SSR bracket after the first closed soak, no pass/fail | Ch 14 (14.6) |
| Plug-in outlet (receptacle) tester | **Buy if not owned** — shows the printer's outlet has an earth; a GFCI's TEST button does not | Ch 00a (00a.5) |
| Ferrule crimp tool, square, for VE0508 | **Optional** — the kit leads ship terminated (fork lugs at the PSU and SSR), so buy it only if the hotend heater lead has to be re-terminated | Ch 08, only on a re-terminated heater lead |
| Rubber or nylon mallet | **Buy if not owned** | Ch 01 (nudging the frame square) |
| Steel tape measure ≥ 2.2 m | **Buy if not owned** — the 600 mm straightedge is too short for the frame diagonals and the 2000 mm belt cut | Ch 01 (diagonals), Ch 07 (07.8) |
| Sharp craft knife with fresh blades; plastic scraper or an old credit card | **Buy if not owned** | Ch 03 (03.9, the magnetic pad) |
| Needle-nose pliers and tweezers | **Buy if not owned** | Ch 06 (Z belt routing), Ch 07 (A/B belt threading) |
| Hacksaw or fine-tooth saw; small flat file | **Buy if not owned** — no DIN rail length is published, so a rail may need shortening | Ch 01 (file, 01.3, burrs on cut ends), Ch 08 (file, 5015 fan ears), Ch 09 (09.5, DIN rails) |
| PH1 and PH2 Phillips screwdrivers | **Buy if not owned** — the kit's drivers are hex and one 2.5 mm slot | Ch 09 (PH1 M2 self-tapping screws, PH2 PSU and SSR terminals) |
| Small hammer | **Buy if not owned** | Ch 11 (Clicky-Clack dowel pins and bushings) |
| USB-C 5 V/3 A supply and an Ethernet cable, for the Pi on the bench | **Buy if not owned** — the kit powers the Pi from the Leviathan only once the bay is wired | Ch 12 (12.1), kit week |
| 32 GB microSD card (A1) and an SD card reader for the laptop | **Buy the card** — Rev D+ ships none (Rev D did); the reader if not owned | Ch 09 (09.22), Ch 12 (12.2) |
| Fire extinguisher, ABC dry chemical (rated for electrical fires) | **Buy** — within arm's reach at every power-on, then kept by the machine, Ch 00a | Ch 12 (12.11) |
| Bambu Lab Heatbed Nozzle Wiper – A1/A2L, 3-pack | **Buy — only for the optional nozzle scrubber** (Ch 13 Part L), ~$2.99 from the Bambu Lab store; the kit's brass brush is a hand tool and does not replace it. Needed in hand before the add-on is decided: its height is measured | Ch 13 (13.45) |
| Chamber exhaust: a 60×60×20 mm 24 V two-wire fan, a 1 m JST-XH 2-pin extension lead, and a cuttable activated-carbon cooker-hood filter mat | **Buy — for the exhaust fan** (Ch 14 Part H; its housing set prints in B13), and only after the calculator at [14.25](14-calibration.md#step-1425-inspect-the-back-of-the-machine-before-anything-is-bought) passes; roughly $10, $7 and $10. The kit's two 6020 fans are the bay pair and stay there; the jumper and every screw are kit spares | Ch 14 (14.28) |
| Camera: a bar-shaped OV5640 USB camera board, autofocus, ~68–72° lens, holes for HappyCam's three pegs (two 4 mm apart across one end, the third 50 mm along), with a 3 m USB cable for its socket | **Buy — for the camera** (Ch 10 at 10.81, Ch 11 Part C; its mount prints in B12). The cable goes into the frame at Ch 10, so it has to be in hand by then; Part C's first step checks the board against the HappyCam mount before it is fitted | Ch 10 (10.81) |
| DIN-rail earth lead: green/yellow wire, at least 0.75 mm² (18 AWG) and no thinner than the kit's FRAME PE lead, about 300 mm, with an M5 ring terminal crimped on one end; one M5×12 BHCS; one M5 serrated lock washer | **Buy** — the kit has no earth lead for the SSR's DIN rail, and this build adds one before the first power-on. Buy the lead with the ring already crimped, or crimp it with a ratchet crimper | Ch 10 (10.82) |
| Side spool holder: 2 m of 4 mm OD × 3 mm ID PTFE tube | **Buy — for the side spool holder** (Ch 11 Part C; its parts print in B12); it replaces the kit's reverse-bowden run. The spindle's O-ring comes with every Prusa USS Drybox | Ch 11 (11.72) |
| Printed hardware trays A–C, Gridfinity bins | **Print** — PLA bench print before kit day, [print plan § Bench prints](print/README.md#bench-prints-outside-the-plates) | Ch 00, kit day (00.12) |
| Dial indicator + magnetic base | Optional, skip for now | — |

**Check:** Every "Buy" row has an order placed or a decision to skip written down.

Source: [LDO 350 Rev D+ BOM](https://web.archive.org/web/20260630002705/https://docs.ldomotors.com/en/voron/voron2/350_BOM/Rev_D+) · [survey](../voron-build-instructions-survey.md)

---

### Step 00.9 — Order the consumables with the longest lead time first

(no image — see text)

**What you're looking at:** No parts, the consumables order. Two of these gate work rather than improve it: the rails cannot be prepared without the synthetic grease and the IPA.

**Parts:** none.

**Do:**

1. Order everything below now. Nothing here waits for the kit.
2. Nothing here is a bearing, a rail or an insert tip. Those are kit parts.

| Item | Note |
|---|---|
| **Super Lube 21030** synthetic grease | 3 oz (85 g) tube; LDO publishes no quantity, and one tube is our own estimate for seven carriages |
| IPA ≥ 90% | enough to fill a rail's own shipping bag seven times over — the bag is the soak tray |
| **Loctite 243** blue threadlocker | Ch 02, Ch 04, Ch 08; Ch 11 (11.65, optional) |
| Nitrile gloves, lint-free cloth, masking tape, permanent marker | — |
| Solder, electronics grade | Ch 11 (11.33, the Nevermore bridge PCB) |
| Super glue | Ch 11 (magnets in the Nevermore and the Clicky-Clack door) |
| *(nothing to buy for Gate B)* | its insert row uses seven M3×H5 from the **KADRICK kit already on the bench** — shank must caliper ~4 mm `(verify on bench)` — set on the Nutopress Pro insert press with its own M3 tip; its bore row is a caliper reading. The 625-2RS bearing and the MGN12 rail are kit parts and their rows wait for kit day |

**Check:** Grease and IPA are on the bench before you touch a rail; rail prep cannot start without them.

⚠ **Rev D+ / LDO:** LDO's rail guide recommends an **NLGI 0 or 1** grease and in the same sentence names Super Lube 21030 as a community favourite. Super Lube's data lists 21030 as **NLGI 2**, one grade stiffer. The Voron community uses it and it works, so a tube marked NLGI 2 is not a wrong order. [src](https://docs.ldomotors.com/guides/rail-grease-guide) · [src](https://www.super-lube.com/product-sku/super-lube-multi-purpose-synthetic-grease-nlgi-2-sku-21030-3-oz-tube/)

Source: [LDO rail grease guide](https://docs.ldomotors.com/guides/rail-grease-guide) · [Super Lube 21030 product data](https://www.super-lube.com/product-sku/super-lube-multi-purpose-synthetic-grease-nlgi-2-sku-21030-3-oz-tube/)

---

### Step 00.10 — Verify the flat reference

(no image — see text)

**What you're looking at:** The kitchen stone counter, a long straightedge and a set of feeler gauges. This surface is the reference the whole frame is squared against in Ch 01, so its flatness becomes the printer's flatness. The gauges measure the gap under the straightedge.

**Parts:**

- tool: straightedge ≥ 600 mm
- tool: feeler gauge set
- consumable: masking tape
- tool: marker

**Do:**

1. Clear and clean at least **600 × 600 mm** of stone counter.
2. Stand the straightedge on edge in five positions: left-right, front-back, both diagonals, centre.
3. Slide feeler leaves under from the thinnest and record the largest.

The 350's frame uses 470 mm and 530 mm extrusions, which is where the 600 mm comes from. Manual p.15 asks only for a glass or granite surface; the gap limits below are our own working figures.

| Reading | What it means |
|---|---|
| worst leaf **≤ 0.1 mm** | proceed |
| **≥ 0.3 mm**, or any rock of the straightedge | choose another patch or another surface |
| **twist**, one corner high | matters; a symmetric dish does not, because the frame's four corners stay coplanar on it |

**Check:** No rock in any of the five positions, worst leaf ≤ 0.1 mm and logged, flattest sub-area masked off for Ch 01.

**Helper:** Reads the thickest leaf that slides under aloud and writes it in the log.

Tip: between sessions lay a clean towel or foam over the masked area; grit trapped under an extrusion will make a flat surface lie to you.

Source: [Voron manual p.15](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=15) · [survey](../voron-build-instructions-survey.md)

---

### Step 00.11 — Bin the workspace by chapter

(no image — see text)

**What you're looking at:** Bags, a box and labels. Each bin belongs to one sub-assembly, not to a whole chapter: Ch 02 alone builds four identical-looking corners that must not get mixed. Parts land in their bin as they arrive, so a session never starts with a hunt.

**Parts:**

- consumable: A5 mesh zip bag ×31
- consumable: B5 mesh zip bag ×6
- consumable: box for the skirt ring and the side spool frame ×2
- consumable: spare bins for the LDO-supplied parts and the greased rails
- consumable: masking tape
- tool: scissors
- tool: marker

**Do:**

1. Print the [bin labels](../print/bin-labels.md), two per sheet. Cut, trim each to its frame, slide it into its bag.
2. [**36 bins**](print/README.md#bins), `00-jigs` … `spare-alt`: 31 of 48 A5 and 6 of 12 B5 mesh bags, plus 2 boxes.

| Print batch | Bins it fills |
|---|---|
| B00 — Calibration & jigs | 00-jigs, 02-Z0 |
| B01 — Z drive assemblies | 02-Z0, 02-Z1, 02-Z2, 02-Z3, 02-deck |
| B02 — The accent day (all accent parts) | 02-Z0 … 02-Z3, 04-A, 04-B, 05-XY, 06-Z-joints, 07-X, 08-SB, 08-CW2, 10-chains, 10-tft, 11-skirts, 11-fans, 11-door, spare-alt |
| B03 — A/B drive units + front idlers | 04-A, 04-B |
| B04 — XY joints + X carriage | 05-XY, 07-X |
| B05 — Z joints + Z chain | 02-Z0 … 02-Z3, 06-Z-joints, 10-chains |
| B06 — Toolhead | 08-SB, 08-CW2, spare-alt |
| B07 — Electronics bay + lighting | 08-CW2, 09-bay, 10-lights, 11-finish, spare-alt |
| B08 — Skirts and front modules | 10-tft, 11-skirts |
| B09 — Panels, filtration, spool | 11-panels, 11-clips-4mm, 11-finish, 11-clips-6mm, 11-nevermore, 11-spool |
| B10 — Clicky-Clack door | 11-door |
| B12 — Side spool holder and camera | 11-side-spool, 11-camera |
| B13 — Exhaust housing | 14-exhaust |
| B11 — Bay ducting (PETG V0) | 09-ducts-DC, 09-ducts-AC, 10-lids-AC, 11-lids-DC |
| Add-on after kit day, on no plate | 13-scrubber |

**Check:** 36 bins bagged or boxed and labelled, the batch-to-bin map posted where you sort, plus bins for the LDO-supplied parts and the greased rails.

**Helper:** Trims each label to its frame and slides it into the bag it names.

Source: [print plan](../voron-print-plan.md) · [survey](../voron-build-instructions-survey.md)

---

<a id="step-0012-leave-the-fasteners-in-their-bags"></a>

Pause: ~25 min since the last pause (pre-kit) — the tool and consumable decisions are made, the flat reference is verified and masked off, and the bins are labelled.

### Step 00.23 — Print guidelines (p.4)

![Voron manual p.4](assets/manual-pages/manual-p004.png){ crop="0.21 0.20 0.78 0.63" }

**What you're looking at:** Manual p.4, the Voron print specification. These are the numbers the parts in this build are designed around: ABS, 0.2 mm layers, 4 perimeters, 5 solid top and bottom layers, 40 % infill. You print every part yourself.

**Parts:** none.

**Do:**

1. Read the spec: ABS, 0.2 mm layers, **forced 0.4 mm extrusion width**, **4 perimeters**, **5 solid top and bottom layers**, **40% infill**, any listed pattern.
2. This build prints ASA instead.
3. Ignore the Print It Forward box.

**Check:** Nothing to do on the bench. If your slicer profile disagrees with this page, the profile is wrong.

Tip: `_x4` means four, regardless of how many bodies are in the file.

Tip: p.4 gives no reason for the infill spec; ours: it makes parts stiff enough to hold a bearing.

Source: [Voron manual p.4](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=4) · [slicer setup](print/00-slicer-setup.md)

---

### Step 00.24 — File naming, and where to get help (p.5–6)

![Voron manual p.5](assets/manual-pages/manual-p005.png){ crop="0.20 0.20 0.84 0.76" }
![Voron manual p.6](assets/manual-pages/manual-p006.png){ crop="0.25 0.20 0.76 0.72" }

**What you're looking at:** Manual p.5–6, the STL filename convention and the two support routes. A prefix in square brackets sets the colour and a `_xN` suffix is how many the machine needs. The print plan and every parts table here use that convention.

**Parts:** none.

**Do:**

1. Learn the filename convention: a bare name is **primary colour**, Galaxy Black; an `[a]_` prefix is **accent colour**, ASA Blue; a `_x#` suffix is the **quantity needed**.
2. Bookmark p.5–6's two help routes: Voron Discord, CAD on GitHub.

**Check:** You can read `[a]_z_belt_clip_lower_x4.stl` as "accent colour, four required".

Source: [Voron manual p.5](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=5) · [Voron manual p.6](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=6) · [print plan](../voron-print-plan.md)

---

### Step 00.31 — Join the three lifelines now

(no image — see text)

**What you're looking at:** No parts, three chat channels. Fabreeko is the vendor and owns anything missing or wrong in the box; the Voron Discord is the community; `#ldo_motors` inside it is LDO's own channel and the place their Build Notes send Rev D corrections.

**Parts:** none.

**Do:** Join all three before the kit arrives.

| Channel | What it is for |
|---|---|
| **Fabreeko Discord**, [discord.gg/NV8Y6bcerP](https://discord.gg/NV8Y6bcerP) | missing or wrong parts and anything vendor-specific; linked from the SKU page |
| **Voron Discord**, [discord.gg/voron](https://discord.gg/voron) | general build questions, in `#voron_2_questions` |
| **`#ldo_motors`** inside the Voron Discord, [channel link](https://discord.com/channels/460117602945990666/710952853514223617) | LDO's own support channel, where their Build Notes page directs Rev D corrections |

**Check:** All three joined, notifications on for `#ldo_motors`.

Source: [LDO Build Notes (Rev D)](https://docs.ldomotors.com/voron/voron2/build-faq) · [LDO batch BOM index](https://docs.ldomotors.com/en/voron/voron2/350-bom/home)

---

### Step 00.32 — Post the question that gates later chapters

(no image — see text)

**What you're looking at:** No parts, one question with a slow answer. It concerns a gap in LDO's published documentation for Rev D+: whether any STL changed. It gates B06, about 70 print-hours after B00 starts, so post it before B00.

**Parts:** none.

**Do:**

1. Post the question today; it has days of answer latency.
2. Quote your Fabreeko order number, from the order confirmation email; it does not need the kit serial.

| Ask for | Where | Gates |
|---|---|---|
| confirmation that **no STL changed between Rev D and Rev D+ apart from the USB-adapter cover**, and whether a D+ wiring guide has been posted | Fabreeko Discord | **batches B06 and B07**, the toolhead and electronics-bay parts |

**Check:** Question posted and the date noted in the log; if it is unanswered when batch B06 is due, ask again rather than assume.

⚠ The grounding is no longer a question: LDO's Nitehawk-SB V2 doc documents it (*ESD Hardening*, updated 2026-07-10) and the Rev D+ BOM lists both cables: the **Extruder Motor Ground Wire** (toolboard to motor, Ch 08) and the **DC Ground Wire** (USB adapter to frame, Ch 09–10), mapped by elimination since LDO's prose names neither. It is a required build step.

⚠ LDO publishes Printed Parts Guides for Rev A/B, C and D only; `printed_part_guide_rev_d_plus` and `wiring_guide_rev_d_plus` return 404 (re-checked 2026-11-21), and the whole print plan runs on Fabreeko's statement that D+ is an electrical change.

Source: [LDO Nitehawk-SB V2 board doc](https://docs.ldomotors.com/en/Toolboard/nitehawk-sb-v2) · [LDO 350 Rev D+ BOM](https://web.archive.org/web/20260630002705/https://docs.ldomotors.com/en/voron/voron2/350_BOM/Rev_D+) · [LDO printed parts guide (Rev D)](https://docs.ldomotors.com/en/voron/voron2/printed-part-guide-rev-d) · [survey](../voron-build-instructions-survey.md)

---

Pause: ~20 min since the last pause (pre-kit) — the print rules and file names are read, all three Discord channels joined and the gating question posted. Nothing physical is in progress.

## Checkpoint 00

**Built:** a counted kit, a verified bench and seven greased rails

- [ ] Both cartons inventoried against the **Rev D+** BOM page; `Check1` ticked on every line; shortages written down and reported to Fabreeko.
- [ ] Deck panel calipered on kit day and the matching `deck_support_*` set picked; B01-P2 printed both, the other set is a spare.
- [ ] Nitehawk board confirmed as a **V2**: PH2.0 on PROBE/TH0/CT/Endstop, XH on MOTOR, secondary USB port present, fan-adapter header keyed. The `stm32g0b1xx` USB-serial check is written into the Ch 12 notes.
- [ ] XY endstop cable labels read `XES / YES`, or the re-pin guide is bookmarked.
- [ ] Ten LDO-supplied printed parts binned and labelled "DO NOT PRINT". The V2 `usb_adapter_mount_partial_cover.stl` found in bin `08-CW2` (B07-P3); the spare V1 cover in `spare-alt`.
- [ ] Every fastener bag emptied into its labelled compartment in trays A–C, flattened and kept in the kit box; trays stacked.
- [ ] Every "Buy" row in Step 00.8 ordered or consciously skipped. Grease and IPA on the bench.
- [ ] Flat reference verified in five positions; worst feeler gap ≤ 0.1 mm and recorded; working area masked off and protected.
- [ ] Seven practice inserts set (one per coupon pocket): flush to ≤ 0.2 mm proud, square, boss not bulged > 0.2 mm. Height stop set on the press and its working temperature written on tape on it.
- [ ] All 7 rails: end stops taped 15 mm from each end, soaked 10 min in IPA ≥ 90% in their own bags, dried an hour or more, flip-and-packed until grease oozed out of the carriage, rail surfaces wiped clean, labelled X / Y1 / Y2 / Z0–Z3, carriage taped, bagged with the end stops still on.
- [ ] Gate B's bore row passed before the kit, its insert row before Ch 02's first insert (Step B00.7); its **rail row** is done out of carton 1 on kit day, then both guide sizes fitted rail-plus-extrusion with light finger pressure (Step 00.20). The 625-2RS press row signs off from the same carton.
- [ ] 36 bins labelled from the [bin-labels sheet](../print/bin-labels.md) (`00-jigs` … `spare-alt`, [print/README.md § Bins](print/README.md#bins)), each in the bag or box its label names, and the batch → bin map posted on the wall.
- [ ] Measurement log (Step 00.30) holds the flat-reference gap, the deck panel thickness and the inventory result.
- [ ] Fabreeko Discord, Voron Discord and `#ldo_motors` joined; the gating question posted.

**Next:** [Ch 02 Step 02.01](02-z-drives.md#step-0201-lay-out-and-label-the-chapters-printed-parts): the Z drives, once every line above is ticked.

## Common mistakes

- **Installing a rail before greasing it.** Flip-and-pack needs the back of the rail. Once it is on an extrusion your only options are to take it off again or run it dry and wear it out (survey §5.2 W9).
- **Leaving grease on the rail surface.** It looks well-lubricated and it is not — the film collects dust and hair and drags it into the carriage. Grease belongs inside the carriage only.
- **Lubricating before the IPA has fully evaporated.** LDO asks for the rails completely dry before any grease goes in. Give them longer to dry than you think they need.
- **Letting a carriage run off the end of a rail.** The balls fall out and the carriage is scrap. Tape it the moment the bag is open, and fit the two end stops before the soak — they stay on until the rail is lying on its extrusion at the install step (Ch 02 Step 02.06, Ch 05 Steps 05.11/05.33).
- **Practising heat-set inserts on PLA.** ASA softens at a different temperature; the setting you find on a PLA scrap will run too cold or too hot on every kit insert.
- **Tipping a bag into the wrong compartment.** M3×8, M3×12 and M3×16 are indistinguishable once mixed, and there are 283 of the first one. Read the bag against the label before you tip it, and stack the trays between sessions.
- **Resolving the deck thickness from the documents.** LDO's guide and LDO's BOM contradict each other. Only the caliper settles it. B01 printed both clip sets, so the caliper picks one and nothing is reprinted.

## Next

[Ch 02 Step 02.01](02-z-drives.md#step-0201-lay-out-and-label-the-chapters-printed-parts): the four Z drives, their rails and the deck panel. The frame, Ch 01, was built while the rails dried, between Lessons 4 and 5.
