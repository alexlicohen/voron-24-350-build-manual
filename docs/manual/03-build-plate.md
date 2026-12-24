# Chapter 03 — Build plate

<!-- style: plain -->

You prepare the heated build plate, 355 × 355 × 10 mm, and fasten it to the bed extrusions. That gives the frame its datum, the flat surface everything else is measured from, and leaves the plate's three leads loose above the deck, ready for the bed WAGO mount in Ch 09.

**What you're building in this chapter:** The heated bed, a stack of four parts. The **build plate** is a cast aluminium slab, ground flat, 355 × 355 × 10 mm. Fitted to its underside are a silicone **heater pad**, bonded and screwed, that runs on mains power, and a 125 °C **thermal fuse** screwed to a bare strip of aluminium by the cable exit. Both come fitted at the factory on this kit, so two pages of the Voron manual become inspections. On top goes the **magnetic pad**, a magnetised sheet with an adhesive back, which you stick down here unless it arrives already on. The **flex plate** drops onto the magnet: a removable sheet of spring steel that prints stick to, and that you flex to pop a finished part off. The stack rests on four **thumb nuts**, used as spacers, on the two bed extrusions from Ch 01, and four screws hold it. Only one of them is ever tightened: the other three let a 355 mm aluminium plate grow as it heats without extra stress. Nothing is wired here. The plate's three short leads stay loose **above** the deck, ready for the bed WAGO mount that Ch 09 fits on the left bed extrusion.

```mascot
pose: check
caption: The bed is your datum. A wave you ignore today will introduce itself in every print.
```

**Time:** 1.5–2.5 h hands-on, first build (survey §7.2).

**Sessions:** 4 × ~30 min (20 to 40 min each). Each one ends at a safe place to stop, and every minute figure is a first-build estimate.

**Prerequisites:**

- **Ch 01** is done: the frame is square, and the bed extrusions sit **65 mm from the printer's centreline to each inner face**, which is a 130 mm clear gap and 150 mm centre to centre (manual p.20; Step 01.19).
- **Ch 02** is done: the deck panel and its supports are fitted (manual p.28–29), and the wire opening in the deck is clear.
- **No printed parts.** No print batch gates this chapter. The 2.4r2 mounts the plate straight onto the bed extrusions with metal hardware: there are no printed feet, bed mounts or spacers anywhere in p.52–61. The bed WAGO mount comes printed from LDO and is fitted in Ch 09, not here.

**Tools**

- Hex key, 2.5 mm
- Plastic scraper, squeegee or an old credit card, to press the magnet down
- Sharp craft knife with a fresh blade, to cut the magnet clear of the screw holes and to cut the liner at Step 03.9
- Masking tape, to mark the back edge at Step 03.2 and to make the hinge for the magnet at Step 03.9
- Steel rule or straightedge, for the flatness check and the 38 mm offset: 500 mm or longer spans the plate's diagonal in one go, and a shorter one (at least 360 mm) does it in two overlapping halves
- Digital caliper

**Consumables:** IPA (isopropyl alcohol) of 90 % or stronger, a lint-free cloth and nitrile gloves. The plate's protective film goes in the bin.

**Read first**

- **The heater pad and the thermal fuse are already on your plate.** Manual p.55 and p.56 become inspections: do not peel, re-seat or re-screw anything.
- **You get one try at the magnet.** Read all of Step 03.9 before you peel anything, and cut it clear of the four screw holes straight after you press it down, before any screw goes in.
- **Use M3×20 SHCS, not the manual's M3×16.** This plate and its spacers are thicker.
- **Tighten only one of the four screws.** The manual leaves the other three slightly loose so the plate can grow as it heats without extra stress.
- **Wire nothing, and feed no lead through the deck.** The plate's three leads stay loose above the deck for Ch 09 and Ch 10. If a part is missing, damaged or wrong, stop and ask (see the notes below).

<!-- reference -->

**Printed parts**


| STL | Qty | Colour |
|---|---|---|
| — none — | 0 | — |

**Hardware** (chapter totals)

| Fastener / part | Qty | Note |
|---|---|---|
| Build plate, cast 5083, 355×355×10 mm, heatpad and 125 °C fuse pre-applied | 1 | [LDO 350 Rev D+ BOM](https://web.archive.org/web/20260630002705/https://docs.ldomotors.com/en/voron/voron2/350_BOM/Rev_D+) |
| Magnetic Pad 2.4-350 | 1 | laminated in this chapter, unless it arrives pre-installed |
| Spring Steel Flex Plate 2.4-350 | 1 | drops on, no fasteners |
| M3×20 SHCS | 4 | **not** the manual's M3×16 |
| M4 knurled thumb nut | 4 | used as the spacer, not as a nut |
| M3 roll-in T-nut, 2020 | 6: 4 top slots + 2 parked | 4 in the bed extrusion top slots; 2 parked in the right bed extrusion's inner slot for the Ch 09 nozzle probe |
| M5 roll-in T-nut, 2020 | 2: parked | in the left bed extrusion's inner slot for the Ch 09 bed WAGO mount (LDO wiring guide: two M5×10 BHCS) |
| M4×6 BHCS (bed PE) | 0: pre-fitted to the plate | verify only, do not remove; serrated washer under it |

**Notes behind "Read first"**

- The heater pad (p.55) and the thermal fuse (p.56) are already on your plate. Both pages are **verify-only**. Do not peel, re-seat or re-bolt anything. [src](https://docs.ldomotors.com/voron/voron2/build-faq)
- Trim the magnet at the four bolt holes **immediately after** you roll it down and **before** you bolt anything. Discovering it at p.59 means peeling the magnet or drilling through it (survey §5.2 W6).
- Use **M3×20 SHCS**, not the manual's M3×16 — this plate and these spacers are thicker. [src](https://docs.ldomotors.com/voron/voron2/build-faq)
- The magnet goes on with the hinge method at Step 03.9 — one shot; read the whole step before you peel anything.
- Only one of the four bolts gets tightened (p.59): the loose three let the plate expand as it heats "without putting additional stress on the plate".
- A part missing, damaged or wrong: stop, photograph it and ask Fabreeko. Questions about LDO's own parts go to [`#ldo_motors`](https://discord.com/channels/460117602945990666/710952853514223617). Both are set up at [Step 00.31](00-before-you-start.md#step-0031-join-the-three-lifelines-now).
- No wiring happens here, and **no bed lead goes through the deck**. Manual p.60 feeds the bed wires through the opening; this kit's plate leads end at the bed WAGO breakout above the deck (Ch 09), and only the kit's extension leads go below, in Ch 10. Leave the three leads loose above the deck. [src](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#wiring-the-bed-heater)

**Sources for this chapter:**

- [Voron 2.4r2 assembly manual (pinned `de7e89d`)](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf) pages 52–61 — plate orientation, magnet, bed-extrusion verification, spacers, the DON'T TIGHTEN rule
- [LDO Build Notes (Rev D)](https://docs.ldomotors.com/voron/voron2/build-faq) — p.55 and p.56 skipped (heater and fuse pre-applied), M4×6 PE screw, M3×20 instead of M3×16, trim the magnet now
- [LDO 350 Rev D+ BOM](https://web.archive.org/web/20260630002705/https://docs.ldomotors.com/en/voron/voron2/350_BOM/Rev_D+) — plate, magnetic pad, flex plate and thermal-fuse line items
- [LDO wiring guide § Wiring the Bed Heater](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#wiring-the-bed-heater) — where the three bed cables actually terminate (Ch 10)
- [magnet lamination demo](https://voron.link/rm6tpld) — the lamination demo the manual links from p.54
- [survey](../voron-build-instructions-survey.md) §5.2 W6
- The two mirrored images in this chapter, the plate's underside at Step 03.4 and the build-plate mapping at Steps 03.12, 03.14 and 03.19, are LDO Motors', used with attribution; see `assets/remote/03-build-plate/SOURCES.txt` and `assets/remote/10-wiring/SOURCES.txt`. Each original URL stays on its step's `Source:` line.

**Video coverage (Steve Builds, pre-release LDO kit — differs from Rev D+):** [Part 1 @0:45:02](https://www.youtube.com/watch?v=feTxcc0LIWM&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=2702s) (+5m)

---

## Lesson 1 — Inspecting what the factory fitted

This session teaches you to read a part before you work on it: which face is the top, and what is already fitted underneath. The heater pad runs on mains power, the thermal fuse cuts that power for good if the plate overheats, and the earth screw bonds the plate to earth. On this kit all three come fitted, so your job is to look at each one and leave it exactly as you found it, and to stop and ask if something looks wrong.

### Step 03.1 — Unpack the plate and read the end state

![Voron manual p.52](assets/manual-pages/manual-p052.png)

**What you're looking at:** The picture shows the finished bed in three layers. The **build plate** is a cast aluminium slab, 355 × 355 × 10 mm, with a mains (AC) heater pad bonded underneath. The **magnetic pad** is stuck on top, and the **flex plate**, a removable spring-steel sheet, is what you print on.

**Parts:**

- staged: build plate ×1
- staged: magnetic pad ×1
- staged: spring steel flex plate ×1

**Do:**

1. Lift the plate out flat, never on its edge: a dropped corner dents a 10 mm cast slab.
2. Lay it on a clean towel. It ends up on the two bed extrusions, cables above the deck.

**Check:** Three cables leave the middle of the back edge, with the M4×6 earth screw and its serrated washer beside them, and you have noted whether the magnet is already on top.

Source: [Voron manual p.52](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=52) · [LDO 350 Rev D+ BOM](https://web.archive.org/web/20260630002705/https://docs.ldomotors.com/en/voron/voron2/350_BOM/Rev_D+) · [Video: Part 1 @0:44:56](https://www.youtube.com/watch?v=feTxcc0LIWM&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=2696s)

---

### Step 03.2 — Work out which side is which

![Voron manual p.53](assets/manual-pages/manual-p053.png){ crop="0.48 0.26 0.87 0.89" }

**What you're looking at:** The top is the face where the four mounting holes are **counterbored**: widened at the surface so a screw head sits level with it or below. The bottom carries the heater, the thermal fuse and the earth screw.

**Parts:**

- staged: build plate
- consumable: masking tape
- staged: M3×20 SHCS ×1, fit test, back in its tray

**Do:**

1. Find the four mounting holes, two by the front edge and two by the back. The face where they are counterbored is the top.
2. The face with the heater, thermal fuse and earth screw holes is the bottom.
3. Mark the back edge, where the cables leave, with masking tape.

**Check:** An M3×20 SHCS (socket head cap screw) dropped in from the top sinks its head into the counterbore, and from the other side its head sits above the surface.

**Helper:** Points to the magnet side and the heater side and names each one.

Source: [Voron manual p.53](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=53)

---

### Step 03.3 — Strip the protective film

![Voron manual p.54](assets/manual-pages/manual-p054.png)

**What you're looking at:** The top face comes under a protective film. The Voron manual never mentions it; LDO adds this step [src](https://docs.ldomotors.com/voron/voron2/build-faq). It has to come off now, because the magnet's adhesive will not bond through it. Underneath, the aluminium is Blanchard-ground: machined flat by a spinning grinder, which leaves a swirl pattern. If your magnet came already fitted, skip this step, 03.7 and 03.8.

**Parts:**

- staged: build plate

**Do:**

1. Peel the blue or clear film off the top face, starting at one corner, and throw it away.
2. Do not use a metal tool on the ground surface.

**Check:** The surface is bare, matte metal with the swirl showing, and no film is left in the counterbores or under the edges.

Source: [Voron manual p.54](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=54) · [LDO Build Notes (Rev D)](https://docs.ldomotors.com/voron/voron2/build-faq)

---

### Step 03.4 — Verify the heater pad (do not apply one)

![LDO — build-plate underside, heater pad and thermal fuse pre-applied (Rev C guide photo: 300 mm / 220 VAC pad; your 350 pad differs)](assets/remote/03-build-plate/build_plate_bottom_view.jpg)
![Voron manual p.55](assets/manual-pages/manual-p055.png)

**What you're looking at:** On this kit the heater pad comes bonded on, as on every kit since Rev C, so skip manual p.55 and only inspect it [src](https://docs.ldomotors.com/voron/voron2/build-faq). The photo is LDO's plate from below: pad screwed down, fuse patch, cable exit. It is a 300 mm plate, so compare layout, not ratings.

**Parts:** none.

**Do:**

1. Turn the plate bottom-up.
2. Check the pad is flat and centred, with no lifted corner, wrinkle or trapped air, and every pad screw there.
3. Do not tighten the screws, add adhesive or press down a lifted edge.

**Check:** The pad is flat and centred, every pad screw is present and untouched (head type not published: verify on bench), and nothing is peeling at the cable exit.

**Helper:** Counts the pad screws aloud and points out any lifted corner.

While the plate is bottom-up, write down the volts, watts and ohms printed on the pad: Step 10.13 needs them, and the plate hides the label once it is mounted.

If the pad really is lifting, stop and ask in `#ldo_motors` before you fasten the plate down. [wiring guide § Wiring the Bed Heater](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#wiring-the-bed-heater)

Source: [Voron manual p.55](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=55) · [LDO Build Notes (Rev D)](https://docs.ldomotors.com/voron/voron2/build-faq) · [LDO wiring guide § Wiring the Bed Heater](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#wiring-the-bed-heater) · [image: LDO `build_plate_bottom_view.jpg`](https://raw.githubusercontent.com/MotorDynamicsLab/LDOVoron2/main/Images/WiringGuide/RevC/build_plate_bottom_view.jpg)

---

### Step 03.5 — Verify the thermal fuse (do not fit one)

![The plate's underside at the back edge: the thermal fuse held flat by one screw and washer on a bare aluminium strip beside the cable exit, its two legs joined under heat-shrink](assets/diagrams/307-fuse-check.svg)
![Voron manual p.56](assets/manual-pages/manual-p056.png)

**What you're looking at:** The **thermal fuse** is a one-time safety cut-out: wired in series with one heater lead, it opens for good at 125 °C, so a runaway heater loses its power. It works only pressed flat against the aluminium. It comes fitted, so skip manual p.56, its M3×12 SHCS and M3 washer [src](https://docs.ldomotors.com/voron/voron2/build-faq).

**Parts:** none.

**Do:**

1. Find the fuse on the bottom face, by the cable exit.
2. Check its body is pressed flat to the aluminium and its single screw and washer are tight.
3. It is wired in line with one heater lead: leave it alone.

**Check:** The fuse sits flat on the plate, its screw is tight, and neither of its legs is strained where it joins the heater wire.

Source: [Voron manual p.56](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=56) · [LDO Build Notes (Rev D)](https://docs.ldomotors.com/voron/voron2/build-faq)

---

### Step 03.6 — Verify the PE screw and identify the three cables

![Voron manual p.57](assets/manual-pages/manual-p057.png)

**What you're looking at:** Three cables leave the plate here: two thick braided mains leads, **N** and **Bed L**, and a thin two-pin **BED TH** lead from the thermistor, the plate's temperature sensor. Beside them an M4×6 BHCS and serrated washer are the **PE** (protective earth) point that bonds the plate to earth.

**Parts:** none.

**Do:**

1. Identify the three cables: **N**, **Bed L**, and **BED TH**, from an ATC Semitec 104NT thermistor.
2. Find the M4×6 BHCS beside them and leave it in place until Ch 10.
3. Wire nothing here: not the earth, the heater leads or the thermistor.

**Check:** The three cables are labelled, with no chafe or cut in the braid and no bare wire showing, and the earth screw is present and snug.

The manual asks for an M3×6 BHCS you supply. Your plate ships with the M4×6 BHCS already fitted: use that one. [src](https://docs.ldomotors.com/voron/voron2/build-faq)

The bed wiring is a breakout design. The plate's L and N land on the bed WAGO mount above the deck and its thermistor on a small joining board, the 2×2 XH splicer PCB, both in Ch 10, and extension leads carry on below. [src](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#wiring-the-bed-heater)

Source: [Voron manual p.57](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=57) · [LDO Build Notes (Rev D)](https://docs.ldomotors.com/voron/voron2/build-faq) · [LDO wiring guide § Wiring the Bed Heater](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#wiring-the-bed-heater)

**You can now:** tell the top of the plate from the bottom, and inspect a factory-fitted part by looking at it, without loosening, re-seating or wiring anything.

Pause: ~30 min since the last pause — the plate is unpacked, you know its top from its bottom, the film is off, and the factory-fitted heater, thermal fuse and earth screw are inspected and left alone. The magnet is still in its liner. Do not start Step 03.9 until you can do 03.8 to 03.10 in one go: you get only one try at sticking the magnet down.

---

## Lesson 2 — Jobs you get one try at

Some jobs cannot be undone, and sticking the magnet down is one of them. This session teaches the habit that goes with such a job: check what it will hide, clean the surface, read the whole step first, and do the follow-up work while it is still easy. Once the magnet is on, a dip in the plate is hidden for good, and a screw hole left covered costs you the magnet.

### Step 03.7 — Check the plate for flatness before the magnet goes on

![Voron manual p.53](assets/manual-pages/manual-p053.png)

**What you're looking at:** Once the magnet is on, a dip (a dish) or a hump (a crown) in the bare aluminium is hidden for good. The **bed mesh**, the printer's map of bed heights, only partly makes up for it in software [src](https://www.klipper3d.org/Bed_Mesh.html), and **QGL**, which levels the gantry, cannot.

**Parts:**

- staged: build plate
- tool: steel rule or straightedge

**Do:**

1. Stand the straightedge on its edge on the bare face and look along it toward a light.
2. Check one centreline and one diagonal, in two overlapping halves if your straightedge is under 500 mm.

**Check:** Paper will not slide under the straightedge anywhere; a thin line of light alone is fine. No flatness tolerance is published: if paper slides under, stop and ask in `#ldo_motors`.

**Helper:** Holds a torch behind the straightedge and says if any light shows under it.

If the magnet came already fitted, this check cannot be done: skip it.

The plate is cast 5083 aluminium, 10 mm thick and Blanchard-ground. A dish you can see here is one the mesh has to work around on every print. [src](https://web.archive.org/web/20260630002705/https://docs.ldomotors.com/en/voron/voron2/350_BOM/Rev_D+)

Source: [Voron manual p.53](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=53) · [LDO 350 Rev D+ BOM](https://web.archive.org/web/20260630002705/https://docs.ldomotors.com/en/voron/voron2/350_BOM/Rev_D+)

---

### Step 03.8 — Clean the top face

![Voron manual p.54](assets/manual-pages/manual-p054.png)

**What you're looking at:** Oil, dust or a fingerprint left on the top face becomes a permanent bump under the magnet, an adhesive sheet you cannot lift again. Clean it with IPA (isopropyl alcohol) and a lint-free cloth.

**Parts:**

- staged: build plate
- consumable: IPA
- consumable: lint-free cloth
- consumable: nitrile gloves

**Do:**

1. Put on nitrile gloves first, and keep them on from here on.
2. Wipe the whole top face with IPA.
3. Let it dry off completely, so no solvent is trapped under the adhesive.

**Check:** The surface is dry, with no lint and no residue in the counterbores.

**Helper:** Holds the plate flat on the towel and checks afterwards for missed patches.

If the magnet came already fitted, skip this step: the cleaning is for the magnet's adhesive.

Source: [Voron manual p.54](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=54)

---

### Step 03.9 — Apply the magnet sheet

![The magnet laid with a tape hinge: lined up and taped at the back edge, folded back to cut off a 40 to 50 mm liner strip, then pressed down while the liner is pulled out to the front](assets/diagrams/301-magnet-hinge.svg)
![Voron manual p.54](assets/manual-pages/manual-p054.png)

**What you're looking at:** The **magnetic pad**, magnetised rubber with an adhesive back under a liner, holds the flex plate. Fabreeko says it ships fitted [Fabreeko](https://www.fabreeko.com/products/ldo-voron-v2-4-kit); if yours is on, skip to 03.10.

**Parts:**

- Magnetic Pad 2.4-350 ×1
- consumable: masking tape
- tool: plastic squeegee or card
- tool: knife or scissors for the liner

**Do:**

1. Measure the pad: at 355 mm, set it flush with the back edge and one side; if smaller, centre it.
2. Lay it liner side (the sticky side) down and tape the **back** edge as a hinge.
3. Fold it back, cut off 40–50 mm of liner and squeegee that strip, lifting it at once if crooked. Pull the liner out forward, pad held up ahead of the squeegee, then peel off the hinge tape.

**Check:** The pad lies square, with no bubbles or wrinkles, and the hinge tape is off.

Expect the pad not to move once more than the first strip is stuck, and work bubbles out to the nearest edge as you go: one left in the middle tends to stay.

Manual p.54 only says to press the magnet down firmly with a plastic edge or a small roller, and links a video guide. That video was not checked for this step, so nothing here rests on it: the tape hinge, the liner strip, the edge alignment and the notes on bubbles are our own way of doing what p.54 asks.

Source: [Voron manual p.54](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=54) · [LDO 350 Rev D+ BOM](https://web.archive.org/web/20260630002705/https://docs.ldomotors.com/en/voron/voron2/350_BOM/Rev_D+) · [magnet lamination demo](https://voron.link/rm6tpld) (linked from p.54, not checked)

---

### Step 03.10 — Trim the magnet at the four bolt holes

![One screw hole from above with the knife cutting round the dimple, and cut through: the screw head flush below the magnet, the hex key in it](assets/diagrams/302-trim-counterbore.svg)
![Voron manual p.54](assets/manual-pages/manual-p054.png)

**What you're looking at:** The hex key has to reach the four screw heads in the plate's counterbored holes, so the magnet is cut away over each one. Do it now: finding the holes covered at manual p.59 costs the magnet [src](https://docs.ldomotors.com/voron/voron2/build-faq).

**Parts:**

- reused: the applied magnetic pad
- tool: sharp craft knife
- staged: M3×20 SHCS ×1, fit test
- tool: 2.5 mm hex key

**Do:**

1. Press on the magnet to find the four holes as dimples. If one hides, push the hex key gently up through it from underneath.
2. Cut the magnet away over each one, following the counterbore, in light repeated passes, away from the hand that steadies the plate.
3. Do not gouge the aluminium: a rough raised edge (a **burr**) stops the screw head sitting flush.

**Check:** All four counterbores are fully open, each tested with an M3×20 SHCS and the hex key.

A factory-fitted magnet may come with its holes already cut (verify on bench). Cut only where one is still covered.

Source: [Voron manual p.54](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=54) · [LDO Build Notes (Rev D)](https://docs.ldomotors.com/voron/voron2/build-faq)

**You can now:** prepare for a job you cannot undo: check what it will hide, clean the surface, and finish the follow-up work before you move on.

Pause: ~30 min since the last pause — the top face is clean, the magnet is stuck down with no bubbles, and all four screw holes are cut clear through it and tested with an M3×20 and the hex key. The magnet is fully stuck, so nothing is half done. Lay the plate flat, magnet up, and cover it.

---

## Lesson 3 — Letting a hot plate grow

Aluminium grows as it heats, while the frame under the plate stays cooler. This session teaches how to fasten something that changes size: one screw fixes its position, and the other three only locate it, so the plate can grow without extra stress. You start by checking the bed extrusions again, because everything in this session sits on them.

### Step 03.11 — Verify the bed extrusion position

![Voron manual p.20](assets/manual-pages/manual-p020.png){ crop="0.22 0.18 0.92 0.83" }

**What you're looking at:** The two bed extrusions carry the plate's four mounting points, so check that they are still where Ch 01 put them: 65 mm either side of the printer's centreline, measured to each inner face.

**Parts:** none.

**Do:**

1. With the printer upright, measure the clear gap between the two inner faces: it should be **130 mm**.
2. Make sure the gap is centred, 65 mm from the centreline to each inner face.
3. Measure at both ends; both must match.

**Check:** The clear gap between the inner faces is 130 mm, so 150 mm centre to centre, with 65 mm from the centreline to each, the same at both ends.

**Helper:** Holds the rule on one inner face and reads the gap at each end.

Source: [Voron manual p.58](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=58) · [Voron manual p.20](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=20)

---

### Step 03.12 — Load the eight bed extrusion T-nuts

![The bed extrusions from above: four M3 T-nuts in the top slots, the front pair 25 mm behind the front extrusion, and in the rear half two M3 in the right extrusion's inner slot and two M5 in the left's](assets/diagrams/305-tnut-plan.svg)
![Voron manual p.58](assets/manual-pages/manual-p058.png){ crop="0.15 0.18 0.51 0.71" }
![Voron manual p.58, plan view: the front T-nuts 25 mm behind the front rail](assets/manual-pages/manual-p058.png){ crop="0.46 0.68 0.84 0.90" }
![LDO build-plate mapping, seen from above, rear at the top: the nozzle probe on the right bed extrusion's inner face and the bed WAGO mount on the left one's, both in the rear half](assets/remote/10-wiring/ldo-build-plate-mapping.png)

**What you're looking at:** A **roll-in T-nut** drops into an extrusion's slot and turns to lock. Four M3 go in the top slots and two M3 and two M5 in the inner side slots for the Ch 09 nozzle probe and bed WAGO mount, while no plate covers them.

**Parts:**

- M3 roll-in T-nut, 2020 ×6
- M5 roll-in T-nut ×2

**Do:**

1. Top slots, two M3 per extrusion: front pair 25 mm behind the front extrusion's inner face, rear pair behind them by the plate's hole spacing, centre to centre.
2. Inner side slots, rear half: two M3 on the right extrusion, two M5 on the left.
3. Leave all eight loose.

**Check:** Four T-nuts sit in the top slots and four in the inner slots, M3 right and M5 left, and none can fall out.

⚠ Never force a T-nut. Extrusions and roll-in T-nuts fit tightly in this kit, and a forced nut galls the slot, tearing up its metal. Test-fit each; if one is stiff, try another. If every nut sticks in that slot, stop and ask in `#ldo_motors`: the bed extrusions are fastened now, so you cannot turn them to an easier face. [src](https://docs.ldomotors.com/voron/voron2/build-faq)

Source: [Voron manual p.58](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=58) · [LDO Build Notes (Rev D)](https://docs.ldomotors.com/voron/voron2/build-faq) · [Voron manual p.161: probe T-nuts](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=161) · [LDO wiring guide § Wiring the bed heater: two M5×10 BHCS](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#wiring-the-bed-heater) · [LDO wiki build-plate mapping](https://docs.ldomotors.com/_files/v2-wire-guide/build-plate-mapping.png)

---

### Step 03.13 — Fit the four thumb nuts as spacers

![One plate screw cut through: magnet, 10 mm plate, M3×20 head flush in its counterbore, thumb nut collar up and knurled rim down, T-nut in the extrusion's top slot](assets/diagrams/303-plate-stack.svg)
![Voron manual p.58](assets/manual-pages/manual-p058.png){ crop="0.56 0.22 0.96 0.59" }

**What you're looking at:** A **thumb nut** has a ridged (knurled) rim you turn by hand. These four M4 ones are spacers, not nuts: they hold the plate a fixed height above the extrusions, and the M3 screw passes through each one's hole into the T-nut below. A substitute must be the same length and heat-resistant.

**Parts:**

- M4 knurled thumb nut ×4

**Do:**

1. Stand one M4 thumb nut over each top-slot T-nut, its wide knurled rim down and narrow collar up, its hole centred on the T-nut's thread.
2. Do not screw anything into the thumb nut: the M3 screw passes straight through it.

**Check:** Four thumb nuts stand on the extrusions, none tipped, each lined up with the T-nut under it, and all four are the same height.

Source: [Voron manual p.58](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=58)

---

### Step 03.14 — Lower the plate on, cables above the deck

![LDO build-plate mapping, seen from above, rear at the top: the plate's leads end at the red bed WAGO mount on the left bed extrusion](assets/remote/10-wiring/ldo-build-plate-mapping.png)
![Voron manual p.60: the manual feeds the wires through the deck hole, which this kit does not](assets/manual-pages/manual-p060.png){ crop="0.16 0.26 0.58 0.55" }

**What you're looking at:** The Voron manual feeds the bed wires through the deck here; this kit does not. The plate's three short leads stay above the deck and end at LDO's bed WAGO mount, a holder for lever connectors on the left bed extrusion, so the plate can lift off [src](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#wiring-the-bed-heater).

**Parts:**

- build plate, magnet applied ×1

**Do:**

1. Hold the plate flat with two hands, magnet up, cables at the **back**.
2. Lay the three leads toward the left bed extrusion, none through the deck.
3. Lower the plate onto the four thumb nuts, keeping the cables clear.

**Check:** The plate rests on all four thumb nuts with none knocked over, and all three leads lie loose above the deck, none through it and none trapped.

**Helper:** Holds the three leads toward the left extrusion while you lower the plate.

Only the extension leads fitted in Ch 10 go below the deck, and Ch 10 says which deck opening each one takes.

Source: [Voron manual p.60](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=60) · [LDO wiki build-plate mapping](https://docs.ldomotors.com/_files/v2-wire-guide/build-plate-mapping.png) · `review/2026-09-23-bay-mods/layout-v2/layout-v2.md` § How each requirement is met · [Video: Part 2 @1:36:04](https://www.youtube.com/watch?v=2U0YahE8w_0&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=5764s)

---

### Step 03.15 — Start the four bolts

![One plate screw cut through: the M3×20 passes through the plate and the thumb nut and threads only the T-nut in the top slot](assets/diagrams/303-plate-stack.svg)
![Voron manual p.59](assets/manual-pages/manual-p059.png){ crop="0.11 0.18 0.64 0.56" }

**What you're looking at:** Four M3×20 SHCS hold the plate. The Voron manual uses M3×16, but this plate is 10 mm thick and the spacer stack is taller, so an M3×16 is too short [src](https://docs.ldomotors.com/voron/voron2/build-faq). Start them by hand so the T-nuts can slide to meet them.

**Parts:**

- M3×20 SHCS ×4

**Do:**

1. Start an M3×20 by hand through each trimmed hole and thumb nut into the T-nut below.
2. If a screw misses the thread, nudge the T-nut along its slot.
3. Stop turning each one when its head touches the plate: the plate must still slide next.

**Check:** All four screws are engaged and turn freely, the plate still sits flat on its spacers, and none is cross-threaded, started at an angle so the threads bind.

Source: [Voron manual p.59](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=59) · [LDO Build Notes (Rev D)](https://docs.ldomotors.com/voron/voron2/build-faq)

---

### Step 03.16 — Set the 38 mm front offset and centre the plate

![Voron manual p.60](assets/manual-pages/manual-p060.png){ crop="0.14 0.59 0.84 0.89" }

**What you're looking at:** A front edge 38 mm behind the front of the frame puts the plate where the print head can reach it. Sideways, the screws hold it over the bed extrusions, so the side gaps are only checked.

**Parts:**

- tool: steel rule
- tool: caliper

**Do:**

1. With the screws loose, slide the plate until its front edge is **38 mm behind the frame's front edge**.
2. Check the left and right gaps match. The screws allow almost no sideways play, so a clear difference means the bed extrusions are off centre: go back to Step 03.11.
3. Run a finger all the way round the plate's edge.

**Check:** The plate is 38 mm back at both front corners, with equal side gaps, touching no vertical or Z rail.

**Helper:** Reads the rule at each corner and calls the number back to you.

Source: [Voron manual p.60](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=60)

---

### Step 03.17 — Tighten one bolt only

![The plate from above: the front-left screw tight, the other three slightly loose, and the plate growing away from the tight one as it heats](assets/diagrams/306-one-screw-tight.svg)
![Voron manual p.59](assets/manual-pages/manual-p059.png){ crop="0.12 0.57 0.83 0.89" }

**What you're looking at:** The manual's DON'T TIGHTEN rule holds for this kit. One screw fixes the plate's position; the other three stay slightly loose so the aluminium can grow as it heats while the frame under it stays cooler. The manual's reason: it expands "without putting additional stress on the plate".

**Parts:**

- reused: the four M3×20 SHCS
- tool: 2.5 mm hex key

**Do:**

1. Tighten any one screw fully; use the front-left, so you remember which.
2. **Leave the other three slightly loose.** They locate the plate; they do not clamp it.
3. No torque is specified: snug it by hand feel, no torque driver.

**Check:** One screw is tight, and each other one turns under a fingertip on the hex key, its head touching the plate without clamping it.

Source: [Voron manual p.59](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=59)

**You can now:** explain why one screw is tight and three are left slightly loose, and fasten a plate so it can grow as it heats.

Pause: ~40 min since the last pause — the plate sits on its four thumb-nut spacers, 38 mm behind the frame's front edge and centred, with one screw tight and three loose on purpose and its cables loose above the deck. Four T-nuts wait in the inner slots for Ch 09. The plate is fastened and stable, so this is the natural place to stop. Do not tighten the other three screws.

---

## Lesson 4 — Equal gaps and slack leads

A check is strongest when it compares things that should match. This session measures the same gap at all four corners, so a tipped spacer shows up as one number that differs from the rest. Then you lay the plate's three leads along their route with slack, connecting nothing, and cover the bed for the chapters that follow.

### Step 03.18 — Verify the plate floats level

![Side view at a front screw: the caliper's inside jaws in the gap between the extrusion top and the plate underside, and an eye sighting along the plate](assets/diagrams/304-gap-caliper.svg)
![CAD render — the four gaps that have to match](assets/cad/03-18-a.png)
![CAD render — the four gaps that have to match, in place](assets/cad/03-18-b.png)

**What you're looking at:** The plate rests on four thumb nuts, so the gap under each screw should be one thumb nut's height, the same at all four. A high corner is a permanent tilt every bed mesh has to fight.

**Parts:**

- tool: caliper

**Do:**

1. At each screw, measure the gap between the extrusion top and the plate's underside with the caliper.
2. Look along the plate at eye level, from the front and from the side.
3. A high corner or a rocking plate means a tipped thumb nut or a T-nut sitting raised under one: loosen all four screws, reseat the plate and repeat from Step 03.15.

**Check:** All four gaps read the same, and pressing each corner in turn gives no rock and no click.

**Helper:** Reads the caliper at each corner and writes the four gaps down.

Do not level the plate to the gantry by hand. QGL does that in software in Ch 13; this step only proves the plate floats evenly.

The CAD pictures show the smaller 250 printer: a 254 mm (10 in) cast plate on 370 mm bed extrusions. Yours is a 355 mm plate on 470 mm ones, with the same four screws and four gaps.

Source: [Voron manual p.59](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=59) · [Voron manual p.58](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=58) · CAD: Voron 2.4r2 STEP @ de7e89d

---

### Step 03.19 — Dress the bed leads above the deck

![LDO build-plate mapping, seen from above, rear at the top: Bed L, N and TH run to the red bed WAGO mount on the left bed extrusion](assets/remote/10-wiring/ldo-build-plate-mapping.png)

**What you're looking at:** To dress a cable is to lay it along its route. The plate's three leads stay loose above the deck, and nothing is connected in this chapter: they end at the bed WAGO mount Ch 09 fits on the left bed extrusion; Ch 10 connects them.

**Parts:** none.

**Do:**

1. Lay the three leads toward the rear half of the left bed extrusion, generous slack at the plate end.
2. Keep them out of the deck's round hole and notch, and off every thumb nut.
3. Do not zip-tie or connect anything yet.

**Check:** The leads loop slack at the plate, none is under tension, through the deck or touching a cut edge, the thermal fuse's legs are undisturbed, and nothing is tied down.

The bed wiring is a breakout design so that the plate can be lifted off the top of the deck panel later. The bed WAGO mount is Ch 09; the connections, the extension leads and the Omron SSR (solid-state relay) are Ch 10. [src](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#wiring-the-bed-heater)

Source: [Voron manual p.60](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=60) · [LDO wiki build-plate mapping](https://docs.ldomotors.com/_files/v2-wire-guide/build-plate-mapping.png) · [LDO wiring guide § Wiring the Bed Heater](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#wiring-the-bed-heater)

---

### Step 03.20 — Fit the flex plate, then cover the bed

![Voron manual p.52](assets/manual-pages/manual-p052.png)

**What you're looking at:** The **flex plate** is the removable spring-steel sheet you print on; it clicks onto the magnet. The Voron manual's print-bed section ends at p.60 without fitting it, but it is in the LDO kit [src](https://web.archive.org/web/20260630002705/https://docs.ldomotors.com/en/voron/voron2/350_BOM/Rev_D+). It goes on once to prove it sits flat, then back in its sleeve: the magnet is not something you can resurface.

**Parts:**

- Spring Steel Flex Plate 2.4-350 ×1
- consumable: a sheet of cardboard

**Do:**

1. Drop the flex plate onto the magnet, coated side up, square to the edges. No screws.
2. Take it straight back off and put it in its sleeve.
3. Lay cardboard over the magnet for the next six chapters.

**Check:** The flex plate sits flat with no rocking and does not overhang the magnet on any side, and the bed is covered.

Lift the cardboard off before the printer is turned over in Ch 09, or it falls inside the frame.

Source: [Voron manual p.52](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=52) · [LDO 350 Rev D+ BOM](https://web.archive.org/web/20260630002705/https://docs.ldomotors.com/en/voron/voron2/350_BOM/Rev_D+)

**You can now:** check that a part sits evenly by comparing four measurements, and dress a lead along its route with slack and without connecting it.

Pause: ~20 min since the last pause — the four corner gaps are checked, the plate's leads lie loose above the deck with nothing tied or connected, and the flex plate has been tried, taken off, and the bed covered with cardboard. Work through Checkpoint 03; the cover stays on for the next six chapters.

---

## Checkpoint 03

**Built:** the heated bed, floating level on four spacers

- [ ] The protective film is off, the top face is clean, and the magnet is on, stuck down here or fitted at the factory, with no bubbles or wrinkles.
- [ ] All four screw holes are cut clear through the magnet, and a 2.5 mm hex key reaches each screw head.
- [ ] The heater pad is flat and centred, with its pad screws present and untouched: inspected, not re-applied.
- [ ] The thermal fuse is flat against the plate, its screw tight, in line with a heater lead: inspected, not re-fitted.
- [ ] The M4×6 BHCS and serrated washer are on the plate as the PE (earth) point, with nothing wired to it.
- [ ] Four M3 roll-in T-nuts are in the bed extrusions' top slots with four M4 thumb nuts standing over them as spacers, and two M3 T-nuts wait in the right extrusion's inner slot and two M5 in the left's, for Ch 09.
- [ ] Four **M3×20** SHCS are fitted, not M3×16: **one** tight, three loose on purpose.
- [ ] The plate's front edge is 38 mm behind the front edge of the frame at both corners.
- [ ] The gap is equal under all four corners, the plate does not rock, and it clears every vertical and Z rail.
- [ ] The straightedge check was done before the magnet went on, with no gap you could slide paper under, or the magnet came factory-fitted and the check was skipped.
- [ ] The three bed leads lie loose **above** the deck with slack, none through it, nothing connected, pinched or tied.
- [ ] The flex plate was tried and taken off, and the bed is covered for the rest of the build.

## Common mistakes

- **Sticking the magnet over the screw holes and noticing only at p.59.** Then the fix is peeling the magnet off for a new one or drilling through it, and both are bad. Cut the holes clear at Step 03.10.
- **Using the M3×16 the manual calls for.** Through a 10 mm plate plus a spacer it catches barely any thread, and it strips the T-nut the first time you tighten it. Use M3×20.
- **Tightening all four screws because three loose ones feel wrong.** The plate then cannot grow freely as it heats, and the manual leaves three loose to keep that stress off it (p.59). Loosen all but the front-left one.
- **Trying to "fix" the factory-fitted heater or fuse.** Peeling a bonded heater pad to re-seat it ruins it. Inspect only, and ask in `#ldo_motors` if something looks wrong.
- **Wiring the bed here, or feeding its leads through the deck.** The plate's leads end at the bed WAGO mount above the deck (Ch 09) and are connected in Ch 10. Connecting or threading them now means undoing them later.
- **Leaving the magnet uncovered while you build above it.** The gantry and belts of the next six chapters go together right over it, so dropped hex keys, metal shavings and threadlocker land on it, and the shavings cling. Keep the cardboard on. The magnet is not a print surface either: you print on the flex plate.

## Next

Ch 04 — A/B drives and idlers (manual p.62–81): the two gantry drive units and the front idlers, built on the bench with the bed covered.
