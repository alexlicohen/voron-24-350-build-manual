# Chapter 13 — Initial startup

<!-- style: plain -->

You switch the wired machine on for the first time and prove that every part of it works, one at a time, in the order the Voron startup wizard sets: temperatures, heaters, fans, motors, endstops, homing, probe, PID, QGL, Z=0 and bed mesh. Partway through you hand off to gantry squaring, then come back for the first print.

**What you're building in this chapter:** Nothing new is put together. You prove, one part at a time and in the wizard's order, that what the earlier chapters built works, from the safest test to the most dangerous. You read the three **temperature sensors** cold, run each **heater** briefly and watch it stop, switch every **fan** on and off and every **light** on, and buzz each of the seven **motors** a millimetre to prove the right cable is in the right socket. You press each **endstop** (limit switch) and the **probe** by hand. Only then does the machine move on its own, in the **homing** sequence. Calibration follows: locating the bed and the 0,0 origin, the Z-endstop position, PID tuning, a heat soak, quad gantry levelling, a hand-off to Ch 06b for cold squaring, then Z=0 by the paper test and a bed mesh. It ends with the first print, a 30 mm cube that Ch 14 measures. Part L is an optional silicone nozzle scrubber behind the plate, wired into `PRINT_START`; its parts are printed only after Part L has measured this machine and decided which fit.

```mascot
pose: screen
caption: First power on. Prove one subsystem at a time, so there is only ever one suspect.
```

**Time:** 2.5–4.0 h hands-on, first build (survey §5.1 P13 / §7.2). Add about 30 min of PID runs that need no hands and 10–20 min of heat-soak wall clock, plus about 1 h for the cube print at the end. The ~15 min PrusaSlicer printer profile (Step 13.41) fits inside the 13.31 soak. The optional scrubber add-on (Part L) adds about 2 h hands-on, plus a ~2.5 h Core One+ print in the middle of it.

**Sessions:** 10 × ~30 min hands-on, 14 with Part L. Each stopping point gives its own minutes; every figure is a first-build estimate taken from the Time range and the step count, and leaves out the unattended PID runs, the heat soak and the cube print.

**Prerequisites:**

- **Ch 10 (Wiring):** **Checkpoint 10 passed**, LDO's Checkpoint #1 and the dead meter sweep, with a multimeter, machine unplugged. This is a hard gate: if you have not done it, stop and do it. [src](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d)
- **Ch 12 (Software):** Klipper, Moonraker and Mainsail installed; `leviathan-printer-rev-d-sbv2.cfg` fetched as `printer.cfg` (`grep -c gpio printer.cfg` → 0); both MCU serial IDs filled in; the 350 mm options uncommented. The boards were first powered at Ch 12 Step 12.11, with the hand-on-switch drill; Step 13.3 repeats it.
- **[Ch 06 Part A, Z axis](06-z-axis-and-gantry-squaring.md)** (gantry in, Z belts on) and **[Ch 07, A/B belts](07-ab-belts.md)** at provisional tension. The gantry is *not* squared yet: that is Ch 06 Part B (06b), which runs from the middle of this chapter at Step 13.34, with cold squaring and a provisional A/B re-tension only. Final tension, the closed-chamber soak and the hot Z-joint lock are Ch 14 Steps 14.4–14.6.
- **Ch 11 (Skirts and panels):** bottom panel and skirts on (Ch 11 Part A). The bottom door swings down once, with the machine dead, at Step 13.2 for an eyes-only look at the bay's LEDs, and closes, dead, at 13.8. **Back, side and top panels off**, and they stay off (Ch 11 Part B comes after this chapter, before Ch 14): you need to reach the gantry for Ch 06b, and you want to see and smell everything at power-up. So the heat soaks in this chapter run with the front open, and their gate is probe repeatability, not a chamber temperature.
- **Print batches:** none. You *print* `Voron_Design_Cube_v7` at the end of this chapter, on the new machine. Part L only: one Bambu A1 nozzle wiper in hand. The scrubber parts are **not** printed ahead: Step 13.47 decides them from this machine's numbers, and Step 13.48 prints them on the Core One+.

**Tools**

- Laptop or tablet on the same network, with the Mainsail console open, and a second window with **`M112`** already typed and not sent: that is your software emergency stop. Mainsail's red **Emergency Stop** button in the top bar and the touchscreen's E-stop send the same thing. `RESTART` is **not** a stop: a console command normally waits its turn behind the move that is running. Type `M112` and **nothing else on the line**: Mainsail turns exactly that into the same emergency-stop call as its red button (and KlipperScreen's E-stop), which skips the command queue. `RESTART`, or `M112` with a comment or a second command on the line, waits its turn behind the move. After an `M112`, `FIRMWARE_RESTART` brings Klipper back.
- A sheet of ordinary printer paper (~0.1 mm) for the Z=0 paper test
- Digital caliper, steel rule and masking tape (rotation distance, Step 13.40)
- Brass brush, for cleaning the hot nozzle tip (Steps 13.36 and 13.40)
- 2 mm and 2.5 mm hex keys (Z endstop position, probe height)
- Phone with a belt-tension spectrum app, for the Ch 06b return leg
- A dried spool of Prusament ASA, the PTFE reverse-bowden fitted (Ch 11 Steps 11.42–11.43), and the laptop with PrusaSlicer for Step 13.41

**Consumables:** a spool of ASA, dried and warm from the dryer (survey §7.3). Nothing else is used up.

**Read first**

- **`M112` is the stop. `RESTART` is not.** Before every first move, have `M112` typed alone on the line, not sent, in a second console window. Test it once at Step 13.22, before the first homing move.
- **Every `RESTART`, `FIRMWARE_RESTART` and `SAVE_CONFIG` lets go of all seven motors and turns the heaters off.** Once anything has moved, raise the nozzle to Z30 or higher first and keep a hand under the gantry as you send it: the gantry sinks when the Z motors let go.
- **Never unplug or plug in a stepper motor with the power on.** Before any connector change at a board: Pi shut down, rocker off, plug out, and the meter holding 0 V for ten seconds, as at [11.67](11-skirts-panels-door.md#step-1167-shut-down-unplug-and-prove-it-dead). Afterwards close the panel and power on as at 13.9: door shut, one adult, nobody else within reach.
- **PID tuning comes before QGL, and QGL runs hot.** Do not trust a QGL until `PROBE_ACCURACY` shows σ < 0.003 mm with no trend across the 10 samples; from cold that takes 10–20 minutes of soak.
- **Check the config file is the right one.** `grep -c gpio ~/printer_data/config/printer.cfg` must print **0**. A full `G28` refusing to run because of the `-10,-10` placeholder is expected until Step 13.26.

<!-- reference -->

**Printed parts**

| STL | Qty | Colour |
|---|---|---|
| Scrubber add-on, Part L only: brush bracket, stop bracket, purge bucket, generated and printed inside Part L after the decision step | 1 each | Black |

**Hardware** (chapter totals)

| Fastener / part | Qty | Note |
|---|---|---|
| M3×8 SHCS | 6 | Part L only: scrubber brackets and their two sheet stops. Otherwise nothing is fastened in this chapter except re-positioning the Z endstop and the probe, both already installed in Ch 09/Ch 10 |
| M3 roll-in T-nut | 4 | Part L only |
| 6×3 mm neodymium magnet | 4 | Part L only: kit spares |

**Notes behind "Read first"**

- **PID tuning comes before QGL, and QGL is run hot.** A thermally unstable machine will not QGL repeatably. Do not reorder this. (survey §3.3, §4.4 #16)
- **Do not trust a QGL until `PROBE_ACCURACY` shows σ < 0.003 mm with no trend across the 10 samples.** From cold, that takes 10–20 minutes of soak at temperature. (survey §4.4 #16)
- **Never unplug or re-plug a stepper with the power on.** Every connector swap or re-pin at a board in this chapter means the touch rule of [00a.11](00a-mains-safety.md#step-00a11-know-the-two-power-on-rituals-before-either-one-arrives): Pi shut down, rocker off, unplug wall then inlet, cord out of the room; on its right side, open the bottom panel and meter +V to −V at 0 V held ten seconds, as at [11.67](11-skirts-panels-door.md#step-1167-shut-down-unplug-and-prove-it-dead). Then swap, close the panel, and power on as at [13.9](#step-139-hotend-fan-stealthburner-bottom-fan): door shut, one adult, nobody else within reach. (survey §4.4 #10)
- **The stock LDO config ships every build-size option commented out and `[safe_z_home] home_xy_position` set to the placeholder `-10,-10`.** A full `G28` will refuse to run until you replace it with a real coordinate — that is Step 13.26, not a fault. (survey §4.4 #15)
- **If Ch 12 loaded `leviathan-printer-rev-d.cfg` instead of `leviathan-printer-rev-d-sbv2.cfg`, stop now.** Every `nhk:` pin differs. Klipper refuses the V1 file on this toolboard (with the 350 mm edits made it stops at `Pin 'gpio21' is not a valid pin name on mcu 'nhk'`; before them, at `Option 'probe_points' in section 'resonance_tester' must be specified`), so you will not mis-drive anything — but you will not get past Step 13.4 either. The check is not the serial ID (you pasted that yourself, and it is right in both files); it is `grep -c gpio ~/printer_data/config/printer.cfg` over SSH: **0** is the V2 file, **20** is the V1 file. (survey §4.1 ①, §5.2 W13)
- **`M112` is the stop. `RESTART` is not.** Have `M112` typed — alone on the line — and unsent in a second console window before every first move — the homing steps say so each time. Test it once, at Step 13.22, before the first homing move.
- **Every `RESTART`, `FIRMWARE_RESTART` and `SAVE_CONFIG` releases all seven motors, exactly as `M84` does, and turns the heaters off.** Once anything has moved, raise the nozzle to Z30 or higher first (`G0 Z30` when homed) and keep a hand under the gantry as you send it: it sinks when the Z motors release. Each step that sends one says so. [src](https://github.com/Klipper3d/klipper/blob/f0892d8/klippy/extras/stepper_enable.py)

**Sources for this chapter:**

- [Voron initial-startup wizard](https://docs.vorondesign.com/build/startup/startup.html) — the spine of this chapter; every step links its exact wizard section
- [Voron docs — V2 gantry squaring](https://docs.vorondesign.com/build/mechanical/v2_gantry_squaring.html) (step 13.34, handed off to Ch 06b) and [first print](https://docs.vorondesign.com/build/slicer/first_print.html)
- [Klipper G-Codes](https://www.klipper3d.org/G-Codes.html) and [Config Reference](https://www.klipper3d.org/Config_Reference.html) for every command this chapter sends, plus [Bed Mesh](https://www.klipper3d.org/Bed_Mesh.html), [Manual Level](https://www.klipper3d.org/Manual_Level.html) and [Rotation distance](https://www.klipper3d.org/Rotation_Distance.html)
- Klipper source at commit `f0892d8` where a number is quoted: [`thermistor.py`](https://github.com/Klipper3d/klipper/blob/f0892d8/klippy/extras/thermistor.py#L73) (the 4700 Ω `pullup_resistor` default), [`probe.py`](https://github.com/Klipper3d/klipper/blob/f0892d8/klippy/extras/probe.py), [`manual_probe.py`](https://github.com/Klipper3d/klipper/blob/f0892d8/klippy/extras/manual_probe.py)
- [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg) at commit `667521d` — line ranges for every section a step reads or edits
- [LDO wiring guide, Rev D](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d) — Checkpoint #1, the nozzle probe, steppers, fans and the LED strip
- [Ellis' Print Tuning Guide — first layer squish](https://ellis3dp.com/Print-Tuning-Guide/articles/first_layer_squish.html) — **linked only**; no licence, nothing from it is copied or mirrored
- Step images mirrored into `assets/remote/13-initial-startup/` from [Voron-Documentation](https://github.com/VoronDesign/Voron-Documentation/tree/36b876b) (GPL-3.0) and LDOVoron2 (`8270e8c`, LDO Motors' work, mirrored with attribution) — see that folder's `SOURCES.txt`

**Video coverage (Steve Builds, pre-release LDO kit — differs from Rev D+):** [Part 9 @1:36:00](https://www.youtube.com/watch?v=dmNwxUm4oik&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=5760s) (+4m), [Part 9 @1:39:33](https://www.youtube.com/watch?v=dmNwxUm4oik&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=5973s) (+16m), [Part 9 @1:50:46](https://www.youtube.com/watch?v=dmNwxUm4oik&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=6646s) (+3m), [Part 9 @2:49:00](https://www.youtube.com/watch?v=dmNwxUm4oik&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=10140s) (+5m), [Part 9 @5:16:40](https://www.youtube.com/watch?v=dmNwxUm4oik&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=19000s) (+9m), [More Extras! @3:20:30](https://www.youtube.com/watch?v=D_44fDp9xt8&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=12030s) (+5m), [More Extras! @3:44:05](https://www.youtube.com/watch?v=D_44fDp9xt8&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=13445s) (+15m)

---

## Part A — Power-on and connect

### Step 13.1 — Clear the machine and stage the bench

![Voron 2.4 reference render](assets/remote/13-initial-startup/voron-v2-reference-render.png)

**Lesson 1 — Prove it dead before you trust it.** This session teaches the habit that guards every power-on: the settings that do lasting damage are read again, against a table, on a machine the meter has proven dead. A switch that looks off is not proof; a meter holding 0 V for ten seconds is.

**What you're looking at:** Before the first power-on the chamber must be empty: anything left in it can be crushed or set alight. The render is a stock Voron 2.4, with the gantry across the top, four Z drives in the corners, the bed on its own frame and the electronics bay under the deck.

**Parts:** none.

**Do:**

1. Clear the chamber of tools, offcuts, zip-tie tails, spare screws and nuts, and the filament spool.
2. Pull off any rubber rail stoppers.
3. Put a fire extinguisher within reach, clear the bench of paper and IPA, and confirm the side and top panels are off.

**Check:** You can see the toolhead and all four Z drives without moving anything.

The bay opens at 13.2, with the machine dead.

Source: [Voron docs image v2render.png](https://raw.githubusercontent.com/VoronDesign/Voron-Documentation/36b876b/build/startup/images/v2render.png) · [Voron startup wizard § Preparation](https://docs.vorondesign.com/build/startup/startup.html#preparation)

---

### Step 13.2 — Re-confirm the Checkpoint #1 result and the PSU voltage selector

![LDO Rev D bay, wiring complete](assets/remote/13-initial-startup/ldo-revd-vs9-finished-bay.jpg)

**What you're looking at:** Before mains goes back on, re-read three settings that do lasting damage if wrong: the PSU's red voltage slider, the SSR's numbered terminals and the Leviathan's voltage jumpers. The photo is LDO's finished Rev D bay from below.

**Parts:** none.

**Do:**

1. Once 11.21's VHB has had a day, take the cord out of the room and, with two people, lay the machine on its **right** side, bay toward you, inlet rocker at the top left. Swing the door down and hold the meter at 0 V for ten seconds, as at [11.67](11-skirts-panels-door.md#step-1167-shut-down-unplug-and-prove-it-dead).
2. Re-read all three against the table.

| Item | Must be |
|---|---|
| PSU 115/230 V selector | matches your mains |
| SSR INPUT 3 / INPUT 4 | control red **+** / control black **−** |
| SSR LOAD 1 / LOAD 2 | bed live / mains brown |
| Leviathan jumpers | exactly two: **Fan2** and **Fan3**, both on the **24 V** pins |
| Probe, Fan0, Fan1 | bare, no jumper |

**Check:** The meter held 0 V, the table matches, no bare copper shows, the mains covers are on and the rocker is in reach.

The door and the machine stay as they are until 13.8.

⚠ LDO: *"Mixing voltage will permanantly damage the controller and attached components."*

Rev D+ / LDO: this kit has **no 5 V PSU**: the Leviathan supplies the Pi's 5 V through the Pi HAT adapter. If you are looking for a second supply, you have the wrong manual pages (manual p.152, p.172 and p.190 are all SKIP). (survey §4.2)

Source: [LDO wiring photo VS9 finished bay](https://raw.githubusercontent.com/MotorDynamicsLab/LDOVoron2/8270e8c/Images/WiringGuide/RevD/VS9_Final.jpg) · [LDO wiring guide § Checkpoint 1](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#checkpoint-1) · [LDO wiring guide § Preparing the power supply unit](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#preparing-the-power-supply-unit)

**You can now:** re-check the settings that can destroy the electronics on a machine you have proven dead with a meter, not one you assume is dead.

Pause: ~15 min since the last pause — bench cleared, tools and meter staged, Checkpoint #1 re-read and the PSU voltage selector confirmed for the third time. **The cord is out of the room**, the machine on its side with the bottom door swung down, proven dead. The next segment is the power-on and runs straight through to the fan and light checks: do not start it with less than 45 minutes free.

---

### Step 13.3 — Power on again, hand on the switch

![The machine on its right side with the live bay toward you, rear end on your left and the inlet at the top of it: one adult stands beside the rear end, hand on the inlet rocker, looking into the bay without reaching in](assets/diagrams/1306-power-on-hand-on-rocker.svg)

**Lesson 2 — One suspect at a time.** This session teaches how to bring a new machine to life: switch on with a hand ready to switch off, then wake each part alone, from the safest test to the most dangerous, so that when something is wrong there is only one suspect. Each test asks a part to do one thing and then stop, and the stop matters as much as the start. The live-bay part, up to the end of the bed test, is one adult's alone; the helper comes back once the cord is out of the room.

**What you're looking at:** This first power-on has a live `printer.cfg` that can drive heaters and motors. Your hand rests on the rocker in the C14 inlet module beside the mains lead: the machine's only mains switch; the inlet pins stay live until unplugged.

**Parts:** none.

**Do:**

1. One adult stands at the switch; nobody else is within reach.
2. Plug the mains lead in, stand to the side, and switch on at the IEC inlet rocker.
3. Keep your hand on it for ten seconds. Look into the bay, listen, and smell.

**Check:** The PSU light is green, the Pi shows power and activity, and the toolboard's **3V3** and **24V** LEDs are lit unless the cover hides them. Nothing clicks, buzzes or smells hot, and no stepper hums.

⚠ If any of that is wrong, switch the rocker off at once, then unplug at the wall, and go back to Ch 10.

⚠ **Live, bay open: eyes only until 13.8 proves it dead, [00a.11](00a-mains-safety.md#step-00a11-know-the-two-power-on-rituals-before-either-one-arrives).** No hand, tool or probe goes in the bay; do not move, tilt or close it. She stays out of the room, [00a.2](00a-mains-safety.md#step-00a2-write-the-who-is-in-the-room-rule-and-post-it-on-the-wall). Anything to touch: rocker off, unplug, and the meter holding 0 V for ten seconds first.

Klipper switches on no stepper until something moves, so every motor should be at room temperature here. Feel one only after 13.8 has the machine dead.

Source: [LDO wiring guide § Checkpoint 1](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#checkpoint-1) · [Voron startup wizard § Preparation](https://docs.vorondesign.com/build/startup/startup.html#preparation) · [Ch 12 Step 12.11](12-software.md#step-1211-gate-power-the-bay-and-confirm-both-mcus-enumerate) · [Ch 00a Step 00a.11](00a-mains-safety.md#step-00a11-know-the-two-power-on-rituals-before-either-one-arrives) · [Klipper `stepper_enable.py`](https://github.com/Klipper3d/klipper/blob/f0892d8/klippy/extras/stepper_enable.py) (motors disabled until the first move)

---

### Step 13.4 — Connect Klipper and confirm both MCUs

![Simulated printer: the Mainsail console answering STATUS with Klipper state: Ready](assets/screens/mainsail-console-status.png)
![Mainsail console](assets/remote/13-initial-startup/voron-startup-mainsail-console.png)

(no image of your own printer yet — simulated printer: your numbers differ)

**What you're looking at:** The **Console** tab in the screenshots is where you type every command in this chapter and read every reply. `FIRMWARE_RESTART` restarts the host *and* both microcontrollers, so a clean `Ready` after it means the whole software stack is talking to the whole machine.

**Parts:** none.

**Do:**

1. Open the web interface at the Pi's address and go to the **Console** tab.
2. Send `FIRMWARE_RESTART`, then `STATUS`.

```
Send: FIRMWARE_RESTART
Recv: // Klipper state: Shutdown
Recv: // Klipper state: Ready
Send: STATUS
Recv: // Klipper state: Ready
```

**Check:** The reply is `Ready`, with no `mcu 'nhk': Unable to open serial port` and no `Option 'serial' in section 'mcu' must be specified`. Any error here is a Ch 12 problem, not a Ch 13 one.

Rev D+ / LDO: over SSH, `ls /dev/serial/by-id/*` must show exactly two Klipper devices: one `usb-Klipper_stm32f446xx_…` (the Leviathan; `stm32h743xx` on a V1.3 board; the LDO guide's `stmf446xx` is a typo, Ch 12 Step 12.12) and one `usb-Klipper_stm32g0b1xx_…` (the Nitehawk-SB **V2**). The Rev D wiring guide tells you to look for `rp2040`: that is the V1 board, not the one you have. (survey §4.1 ②)

Source: [Voron docs image mainsail_terminal.png](https://raw.githubusercontent.com/VoronDesign/Voron-Documentation/36b876b/build/startup/images/mainsail_terminal.png) · [Voron startup wizard § Mainsail and Fluidd](https://docs.vorondesign.com/build/startup/startup.html#mainsail-and-fluidd) · [Klipper docs § FIRMWARE_RESTART](https://www.klipper3d.org/G-Codes.html#firmware_restart)

---

### Step 13.5 — Prove the 350 mm config edits are live

(no image — see text)

**What you're looking at:** You ask the *running* Klipper what it believes the machine's size is, rather than trusting the file on disk. Moonraker answers that in a browser; Mainsail has no panel for the limits, and `GET_POSITION` prints positions, not limits.

**Parts:** none.

**Do:**

1. In Mainsail's config editor, confirm that every line in the table below is uncommented.
2. Then, in a browser, open the address below: it asks the running Klipper, not the file.

| What it sets | Must be uncommented |
|---|---|
| X size | `[stepper_x] position_endstop: 350` and `position_max: 350` |
| Y size | `[stepper_y]` the same |
| Z height | `[stepper_z] position_max: 330` |
| Gantry levelling | `[quad_gantry_level] gantry_corners: -60,-10 / 410,420` and `points: 50,25 / 50,275 / 300,275 / 300,25` |
| Level macro | `[gcode_macro G32]` park line `G0 X175 Y175 Z30 F3600` |
| Resonance test | `[resonance_tester] probe_points: 175, 175, 20` |

```
http://voron.local/printer/objects/query?toolhead=axis_maximum
```

**Check:** The browser shows `"axis_maximum": [350.0, 350.0, 330.0, 0.0]` from the *running* config. `250` or `300` in the first two places means the wrong size pair is live.

With every size commented out Klipper refuses to start, so if it is running, one pair is live. Step 13.23 proves it: `M114` must read `X:350.000 Y:350.000`. (survey §5.2 W14)

Source: [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L47-235) · [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L471-524) · [Voron startup wizard § Preparation](https://docs.vorondesign.com/build/startup/startup.html#preparation) · [Moonraker API § Query printer object status](https://moonraker.readthedocs.io/en/latest/external_api/printer/)

---

## Part B — Temperatures, heaters, fans, lights

### Step 13.6 — Verify the three temperature readings at room temperature

![Simulated printer: Mainsail's Temperatures panel, extruder, bed and chamber at room temperature, flat graph](assets/screens/mainsail-temperatures-room.png)
![Mainsail temperature graph](assets/remote/13-initial-startup/voron-startup-mainsail-temp-graph.png)

(no image of your own printer yet — simulated printer: your numbers differ)

**What you're looking at:** A sensor that reads room temperature and stays there is wired and set up correctly. The screenshot is the temperature panel, one line per sensor, and you expect three: the hotend, the bed, and the chamber sensor on the toolboard.

**Parts:** none.

**Do:**

1. Look at the temperature panel. There should be exactly three sensors: `extruder`, `heater_bed` and `chamber_temp`.
2. Read them, then do nothing else for thirty seconds.

**Check:** Extruder, bed and chamber all read within a couple of degrees of room temperature, and **none of them is climbing**.

⚠ A temperature that rises with nothing commanded means a heater is switched on through a wiring fault: cut power at the switch.

⚠ Rev D+ / LDO: the hotend and chamber thermistors (temperature sensors) plug into the **Nitehawk V2** through **JST-PH2.0** connectors, not the XH2.5 the Rev D wiring guide names. A spare lead crimped to XH2.5 will not fit, and a PH2.0 housing can be forced into the wrong header. (survey §4.1 ③)

The extruder and bed sensors are `ATC Semitec 104NT-4-R025H42G` with `pullup_resistor: 2200`. The chamber sensor is on the toolboard's `CT` port, whose 4.7 kΩ pull-up is Klipper's default, so it carries no `pullup_resistor` line.

Room temperature cannot prove the chamber sensor type. The kit file says `ATC Semitec 104NT-4-R025H42G`, LDO's Nitehawk-SB V2 board file says `Generic 3950`, and both read alike near 25 °C; at 45–60 °C a 3950 read as a 104NT would read about 1–3 °C low, by a beta-curve estimate. The board file lists the chamber thermistor type as a setting to check. Which part the kit ships: (verify on bench). [src](https://github.com/MotorDynamicsLab/Nitehawk-SB-V2/blob/42ae497/Configs/nitehawk-sbv2.cfg)

Source: [Voron docs image mainsail_temp_graph.png](https://raw.githubusercontent.com/VoronDesign/Voron-Documentation/36b876b/build/startup/images/mainsail_temp_graph.png) · [Voron startup wizard § Verify temperature](https://docs.vorondesign.com/build/startup/startup.html#verify-temperature) · [Klipper docs § Common thermistors](https://www.klipper3d.org/Config_Reference.html#common-thermistors) · [Klipper `thermistor.py`](https://github.com/Klipper3d/klipper/blob/f0892d8/klippy/extras/thermistor.py#L73) (the 4700 Ω default)

---

### Step 13.7 — Short heat test: hotend to 50 °C

![Heater verification](assets/remote/13-initial-startup/voron-startup-heater-verification.gif)

**What you're looking at:** A short heat proves the hotend heater and its thermistor are a pair, as the animation shows. The low target does not limit a mismatched pair: that heater runs until Klipper's heater check stops it, about 20 s after its sensor fails to climb, or you switch off. [src](https://www.klipper3d.org/Config_Reference.html#verify_heater)

**Parts:** none.

**Do:**

1. Put your hand back on the power switch.
2. Set the **Extruder** target to 50 and press enter.
3. Watch the graph and, if the toolhead cover leaves it visible, the toolboard's **HE0** LED.

**Check:** The extruder climbs within about 10 s, with **HE0** lit if you can see it, and after you set the target to **Off** it falls back toward room temperature.

⚠ If a *different* sensor heats, the thermistor or heater pairs are swapped. If nothing climbs and you can see **HE0**: lit means the heater side (cartridge lead, ferrules, the HE0 screw terminal), dark means the pin or config side (`[extruder] heater_pin: nhk:PA7`). If the cover hides it, check both.

Source: [Voron docs image heaters.gif](https://raw.githubusercontent.com/VoronDesign/Voron-Documentation/36b876b/build/startup/images/heaters.gif) · [Voron startup wizard § Verify heaters](https://docs.vorondesign.com/build/startup/startup.html#verify-heaters)

---

### Step 13.8 — Short heat test: bed to 50 °C, and watch the SSR

![LDO close-up of the SSR and its indicator LED (Rev C bay — terminal blocks instead of your WAGOs)](assets/remote/13-initial-startup/SSR_Close_Up.jpg)

**What you're looking at:** The same test on the bed, plus the SSR's LED, which tells a mains-side bed fault from a control-side one.

**Parts:** none.

**Do:**

1. Eyes only: set the **Bed** target to 50; watch the SSR's LED and the graph.
2. Set the bed to **Off**. Press Mainsail's **Shutdown**; once the Pi's green LED has flashed its last (red stays lit), switch the rocker off, unplug, take the cord out of the room. [src](https://github.com/raspberrypi/documentation/blob/master/documentation/asciidoc/computers/configuration/led_blink_warnings.adoc)
3. Hold the meter at 0 V for ten seconds. Close the door, stand the machine up with two people, refit a bagged probe shaft.

**Check:** The SSR LED lit and went out at **Off**, the bed climbed, and the meter held 0 V, as at [11.67](11-skirts-panels-door.md#step-1167-shut-down-unplug-and-prove-it-dead), before the door closed.

⚠ **The eyes-only window ends here.** No hand goes into the bay, and the machine is not stood up, until the meter has held 0 V. From here the bay stays closed for the rest of the chapter; the next power-on is 13.9's, with the door shut. She may come back in once the cord is out.

`[heater_bed] max_power: 0.6` in the LDO config is deliberate: it limits warping on a 350 plate. Do not raise it because 100 °C feels slow.

Source: [LDO wiring photo SSR_Close_Up.jpg](https://raw.githubusercontent.com/MotorDynamicsLab/LDOVoron2/8270e8c/Images/WiringGuide/RevC/SSR_Close_Up.jpg) · [Voron startup wizard § Verify heaters](https://docs.vorondesign.com/build/startup/startup.html#verify-heaters) · [LDO wiring guide § Connecting 24V](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#connecting-24v) · [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L288-307) · [Video: Part 9 @1:36:02](https://www.youtube.com/watch?v=dmNwxUm4oik&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=5762s) · [Ch 00a Step 00a.11](00a-mains-safety.md#step-00a11-know-the-two-power-on-rituals-before-either-one-arrives) · [Ch 11 Step 11.67](11-skirts-panels-door.md#step-1167-shut-down-unplug-and-prove-it-dead)

---

### Step 13.9 — Hotend fan (Stealthburner **bottom** fan)

(no image — see text)

**What you're looking at:** The Stealthburner's **bottom** fan is the hotend fan. It cools the heatsink above the nozzle and runs by itself whenever the hotend is hot; a hotend heated with this fan dead clogs within one print.

**Parts:** none.

**Do:**

1. With the door shut and the machine upright, power on as at 13.3: hand on the switch, one adult, nobody else within reach.
2. At **Ready**, set the Extruder target to 50 again, and leave it there for this step and the next.

**Check:** The **bottom** fan spins up as soon as the hotend is active and stays on above 50 °C.

⚠ If the *top* 5015 fan answers the hotend instead, and the bottom fan answers `M106` at Step 13.10, swap `pin: nhk:PD0` and `pin: nhk:PA15` between `[heater_fan hotend_fan]` and `[fan]`, move the commented `tachometer_pin` lines `PD1`/`PD2` with them, `RESTART`, and re-run 13.9–13.10. Do **not** re-plug P2/P4 or re-crimp anything.

This fan is `[heater_fan hotend_fan]` on `nhk:PD0` with `heater_temp: 50.0`.

Source: [Voron startup wizard § Hotend fan](https://docs.vorondesign.com/build/startup/startup.html#hotend-fan) · [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L337-347) · [Step 13.3](#step-133-power-on-again-hand-on-the-switch) · [Ch 00a Step 00a.11](00a-mains-safety.md#step-00a11-know-the-two-power-on-rituals-before-either-one-arrives)

---

### Step 13.10 — Part cooling fan (Stealthburner **top** fan)

(no image — see text)

**What you're looking at:** The **top** fan is the part-cooling fan: it blows down through the printed ducts onto the plastic just laid. Only the slicer or a manual `M106` turns it on; the hotend's temperature has no effect on it.

**Parts:** none.

**Do:**

1. Send `M106 S255`, then `M107`.
2. Set the **Extruder** target to **Off**, whatever the fans did.

**Check:** The **top** fan spun to full, you felt air under the nozzle, `M107` stopped it, and the Extruder target reads **Off**.

This fan is `[fan]` on `nhk:PA15`; `off_below: 0.10` sends zero below 10 %, which is expected. If the **bottom** fan answered `M106`, apply Step 13.9's fix and run 13.9 and this step again: each run ends here with the hotend **Off**.

⚠ Rev D+ / LDO: the 2×5 (10-pin) board-to-board header between the Stealthburner fan adapter and the toolboard has **reversed gender and is keyed** on Rev D+. If a toolhead fan does nothing at all, do not press the connector harder: check that it seated with the key, not against it. (survey §4.1 ④)

Source: [Voron startup wizard § Part cooling fan](https://docs.vorondesign.com/build/startup/startup.html#part-cooling-fan) · [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L327-336)

---

### Step 13.11 — Bay fan and filter fan

(no image — see text)

**What you're looking at:** Two fans that are not on the toolhead: the 6020 pair in the electronics bay, which runs while a bed target is set or any stepper is enabled, and the Nevermore filter blower, which Ch 12 made a fan you command rather than one that follows a heater.

**Parts:** none.

**Do:**

1. Set the **Bed** target to 60; the bay fan pair starts within a second.
2. Set the bed back to **Off**; the pair keeps running for about 30 s, then stops.
3. Send `SET_FAN_SPEED FAN=nevermore SPEED=1`, confirm it runs, then send `SET_FAN_SPEED FAN=nevermore SPEED=0`.

**Check:** The bay fan pair starts the moment a bed target is set and runs on for 30 s after **Off**, and the Nevermore runs only when commanded.

Rev D+ / LDO: the LDO config names `FAN3/PF9` `[heater_fan exhaust_fan]`, but that port drives the **Nevermore filter fan**; the kit has no exhaust fan. Ch 12 Step 12.32 replaced it with `[fan_generic nevermore]`, so there is no `heater_temp: 60` trigger, and nothing happens at bed 60 °C. (survey §3.2, §4.2 p.250–253)

`[controller_fan controller_fan]` on `FAN2/PF7` switches on with the heater's non-zero **target** or any enabled stepper, not with temperature, and runs on for `idle_timeout`, 30 s by default. The Nevermore is `FAN3/PF9`.

Source: [Voron startup wizard § Controller fan](https://docs.vorondesign.com/build/startup/startup.html#controller-fan) · [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L348-383) · [Klipper `controller_fan.py`](https://github.com/Klipper3d/klipper/blob/f0892d8/klippy/extras/controller_fan.py) · [LDO wiring guide § Connecting the fans and the LED strip](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#connecting-the-fans-and-the-led-strip)

---

### Step 13.12 — Lights

(no image — see text)

**What you're looking at:** Two separate lighting systems. The COB strips on the chamber ceiling are plain LEDs on a dimmable output, switched with `SET_PIN`. The three Stealthburner LEDs are addressable, each with its own tiny controller, so they take a colour command rather than a brightness.

**Parts:** none.

**Do:** Send `SET_PIN PIN=caselight VALUE=0`, then `SET_PIN PIN=caselight VALUE=1`, then `SET_LED LED=rgb_light RED=1 GREEN=1 BLUE=1 WHITE=1`.

**Check:** The chamber COB strips, dim since Klipper started, go dark and then come on full, and all three Stealthburner LEDs light.

**Helper:** Presses the light buttons in Mainsail and says which lamps came on.

The strips are `[output_pin caselight]` on `PE6`. Colours that come out wrong, rather than missing, mean `color_order` only; the LDO config's `chain_count: 3`, `color_order: GRBW` is correct for the supplied LEDs. (survey §4.4 #12)

Source: [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L384-410) · [LDO wiring guide § Connecting the fans and the LED strip](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#connecting-the-fans-and-the-led-strip) · [Klipper docs § neopixel](https://www.klipper3d.org/Config_Reference.html#neopixel)

**You can now:** wake a heater, a fan or a light on its own, and tell from what it does, and from when it stops, whether it is wired to the right place.

Pause: ~40 min since the last pause — the machine has been powered, Klipper reports `Ready` with both MCUs, all three temperatures read room temperature, both heaters proved they climb and stop, every fan has been switched on and off, and every light has been switched on. Nothing has moved yet. Heaters off, machine idle.

---

## Part C — Motors

### Step 13.13 — `STEPPER_BUZZ` the four Z motors

![Voron V2 stepper locations and configuration guide](assets/remote/13-initial-startup/voron-v2-motor-configuration-guide.png)
![STEPPER_BUZZ motor-direction cheat sheet](assets/diagrams/10-stepper-buzz-directions.svg)

**Lesson 3 — Right socket, right way round.** Check a motor's wiring by watching the machine, not the screen: a tiny back-and-forth move shows which motor answers and which way it goes first. Four faults look almost the same from the console and each has its own cause, so you name the symptom before you reach for a fix.

**What you're looking at:** `STEPPER_BUZZ` moves the named motor 1 mm forward and back ten times, proving each cable is in its socket. On a 2.4 the bed is bolted to the frame, so what rises 1 mm is that corner of the **gantry**. Voron's map and the diagram name each corner, command and port.

**Parts:** none.

**Do:**

1. Push the toolhead to mid-bed by hand; the gantry must be clear of both ends of its travel. [src](https://www.klipper3d.org/Config_checks.html#verify-stepper-motors)
2. Run the four Z commands one at a time, watching the machine, not the console.
3. Sight along the X extrusion against the frame to see which corner rises.

```
Send: STEPPER_BUZZ STEPPER=stepper_z
Send: STEPPER_BUZZ STEPPER=stepper_z1
Send: STEPPER_BUZZ STEPPER=stepper_z2
Send: STEPPER_BUZZ STEPPER=stepper_z3
```

**Check:** Exactly one motor answers each command, moving cleanly up and back, and it lifts the corner named below **first**.

**Helper:** Watches each Z corner and calls out which one just moved.

| Command | Motor | Corner that must rise first |
|---|---|---|
| `STEPPER_BUZZ STEPPER=stepper_z` | Z0, `STEPPER-0` | front **left** |
| `STEPPER_BUZZ STEPPER=stepper_z1` | Z1, `STEPPER-1` | rear **left** |
| `STEPPER_BUZZ STEPPER=stepper_z2` | Z2, `STEPPER-2` | rear **right** |
| `STEPPER_BUZZ STEPPER=stepper_z3` | Z3, `STEPPER-3` | front **right** |

The wizard's V2 table said "bed" until Voron corrected it to "gantry" on 2026-09-16.

Source: [Voron docs image V2-motor-configuration-guide.png](https://raw.githubusercontent.com/VoronDesign/Voron-Documentation/36b876b/build/startup/images/V2-motor-configuration-guide.png) · [Voron startup wizard § Stepper motor check](https://docs.vorondesign.com/build/startup/startup.html#stepper-motor-check) · [Klipper docs § STEPPER_BUZZ](https://www.klipper3d.org/G-Codes.html#stepper_buzz) · [Video: Part 9 @1:42:04](https://www.youtube.com/watch?v=dmNwxUm4oik&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=6124s)

---

### Step 13.14 — `STEPPER_BUZZ` the A and B motors

![Stepper buzz](assets/remote/13-initial-startup/voron-startup-stepper-buzz.gif)
![STEPPER_BUZZ motor-direction cheat sheet](assets/diagrams/10-stepper-buzz-directions.svg)

**What you're looking at:** A and B are the two rear-corner motors that drive the gantry through the crossed CoreXY belts, so neither moves a single axis by itself. The animation shows the command being sent from the console, and the diagram's A/B panel names both: `[stepper_x]` is motor B, `[stepper_y]` is motor A.

**Parts:** none.

**Do:** Run the two gantry commands below.

```
Send: STEPPER_BUZZ STEPPER=stepper_x
Send: STEPPER_BUZZ STEPPER=stepper_y
```

**Check:** `stepper_x` moves the **rear-left** motor B on `HV-STEPPER-0` and `stepper_y` the **rear-right** motor A on `HV-STEPPER-1`, both cleanly, with no grinding.

**Helper:** Watches the two rear motors and calls out which one moved for each command.

The wizard expects each A/B motor to turn clockwise first but does not say seen from which side, so change no `dir_pin` on that alone. The XY homing chart at Step 13.22–13.23 settles A/B direction.

Source: [Voron docs image verifysteppers.gif](https://raw.githubusercontent.com/VoronDesign/Voron-Documentation/36b876b/build/startup/images/verifysteppers.gif) · [Voron startup wizard § Motor configuration guide for the Voron V2](https://docs.vorondesign.com/build/startup/startup.html#motor-configuration-guide-for-the-voron-v2) · [Klipper docs § STEPPER_BUZZ](https://www.klipper3d.org/G-Codes.html#stepper_buzz) · [Video: Part 9 @1:53:47](https://www.youtube.com/watch?v=dmNwxUm4oik&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=6827s)

---

### Step 13.15 — `STEPPER_BUZZ` the extruder

(no image — see text)

**What you're looking at:** The extruder motor sits on the toolhead and drives the Clockwork 2.5's pair of geared wheels that grip the filament. With no filament loaded, you only look for those gears turning back and forth.

**Parts:** none.

**Do:** Send `STEPPER_BUZZ STEPPER=extruder` with no filament loaded.

**Check:** The Clockwork 2.5 gears turn back and forth. Direction is not tested here; it is tested when you first extrude, at Step 13.40.

**Helper:** Watches the Clockwork 2.5 gears and says whether they turned both ways.

If nothing moves, check `[extruder] step_pin: nhk:PB8 / dir_pin: nhk:PB9 / enable_pin: !nhk:PC14`. Those are the **V2** pins; the V1 config's `gpio23/24/25` are not pins on this board, and Klipper would not have started with them.

Source: [Voron startup wizard § Stepper motor check](https://docs.vorondesign.com/build/startup/startup.html#stepper-motor-check) · [Klipper docs § STEPPER_BUZZ](https://www.klipper3d.org/G-Codes.html#stepper_buzz) · [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L236-287)

---

### Step 13.16 — Correct any wrong motor or wrong direction

(no image — see text)

**What you're looking at:** Four faults look almost the same from the console, and each has its own fix: nothing at all is power or pins, a buzz without travel is coil wiring, the wrong motor is the wrong port, and the wrong direction is one character in the config.

**Parts:** none.

**Do:** Fix what Steps 13.13–13.15 found, one cause at a time, from the table.

| Symptom | Fix |
|---|---|
| Nothing moved | Check `enable_pin` and `step_pin`, and that the driver has power |
| Buzzed but did not travel 1 mm cleanly | Coil pairs transposed in the connector. **Unplug and meter 0 V for ten seconds** as at [11.67](11-skirts-panels-door.md#step-1167-shut-down-unplug-and-prove-it-dead), then re-pin it so each coil is a pair |
| The wrong motor answered | Motors in the wrong ports. **Unplug and meter 0 V for ten seconds** as at [11.67](11-skirts-panels-door.md#step-1167-shut-down-unplug-and-prove-it-dead) before moving any stepper connector |
| It moved the wrong way | Invert that stepper's `dir_pin`: add a `!` so `dir_pin: PD3` becomes `dir_pin: !PD3`, or remove an existing `!`. `RESTART` and re-run the buzz |

**Check:** All seven motors answer the right command and move cleanly, and the four Z motors turn the right way. Do not go on with a known-bad axis.

Source: [Voron startup wizard § Motor configuration guide for the Voron V2](https://docs.vorondesign.com/build/startup/startup.html#motor-configuration-guide-for-the-voron-v2) · [LDO wiring guide § Connecting steppers](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#connecting-steppers) · [Video: Part 9 @2:23:56](https://www.youtube.com/watch?v=dmNwxUm4oik&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=8636s)

**You can now:** say from what a motor did whether the fault is power or pins, coil wiring, the wrong port or the wrong direction, and which of those needs the machine unplugged to fix.

Pause: ~20 min since the last pause — every motor buzzed, identified and turning the right way, and any swap has been fixed **at the connector, not in the config**. The machine still has not homed.

---

## Part D — Endstops and probe

### Step 13.17 — `QUERY_ENDSTOPS` with everything released

![Front view: a hand flat under each end of the gantry while M84 lets the motors go, the gantry lowered evenly to about 100 mm above the plate (callout 1), then the toolhead pushed to the middle (2)](assets/diagrams/1301-hand-under-gantry-m84.svg)
![Simulated printer: the Mainsail console, QUERY_ENDSTOPS answering stepper_x:open stepper_y:open stepper_z:open](assets/screens/mainsail-console-query-endstops.png)
![Simulated printer: Mainsail's Endstops panel, all three steppers and the probe OPEN](assets/screens/mainsail-machine-endstops.png)

(no image of your own printer yet — simulated printer: your numbers differ)

**Lesson 4 — What a switch is telling you.** Here you learn to read a limit switch: you press each one by hand and ask the machine what it sees, so the switch, its cable and its port are tested as one chain with no motor involved. These switches are wired normally closed, so a switch that reads pressed when nobody touches it has a broken circuit, not a setting to flip. The inductive probe gets the same test, with a piece of metal instead of a finger.

**What you're looking at:** `QUERY_ENDSTOPS` reports each limit switch's present state without moving anything; `open` means not pressed. Stock Voron endstops are wired normally-closed to ground (the circuit is complete until the switch is pressed), so `TRIGGERED` on an untouched switch means a broken circuit, not a reversed one.

**Parts:** none.

**Do:**

1. Two people: one puts a hand under each end of the gantry, the other sends `M84`. Lower it slowly and evenly, both ends together, to a third of its travel, nozzle about 100 mm above the plate.
2. Push the toolhead to the middle of the bed by hand, then send `QUERY_ENDSTOPS`.

```
Send: QUERY_ENDSTOPS
Recv: // stepper_x:open stepper_y:open stepper_z:open
```

**Check:** All three read `open`. A `TRIGGERED` reading with nothing pressing it is a wiring fault, not a missing `!`.

**Helper:** Reads the endstop states off the screen and calls each one back.

⚠ `M84` releases all seven motors, and the Z motors are the only thing holding the gantry: keep a hand under each end. Lowered by one end, it tilts. This, Step 13.24 and the QGL `max_adjust` What-if row are the only places to send `M84` on purpose; every restart does the same (Read first). Elsewhere disable just `stepper_x`/`stepper_y` with `SET_STEPPER_ENABLE` and leave Z holding.

⚠ Rev D+ / LDO: if your XY endstop cables are labelled **"X Stop / Y Stop"** instead of **"XES / YES"**, you have the mis-pinned batch, and both X and Y will misbehave here. Re-pin them per LDO's guide before going further. [src](https://docs.ldomotors.com/en/guides/xy-endstop-cable-reconnecting-guide) (survey §4.4 #14)

Source: [Voron startup wizard § Endstop check](https://docs.vorondesign.com/build/startup/startup.html#endstop-check) · [Klipper docs § QUERY_ENDSTOPS](https://www.klipper3d.org/G-Codes.html#query_endstops) · [Klipper `safe_z_home.py`](https://github.com/Klipper3d/klipper/blob/f0892d8/klippy/extras/safe_z_home.py) · [LDO XY endstop reconnecting guide](https://docs.ldomotors.com/en/guides/xy-endstop-cable-reconnecting-guide)

---

### Step 13.18 — X endstop by hand

(no image — see text)

**What you're looking at:** The X endstop is one of the two small click switches on the gantry pod, pressed by the toolhead at the right-hand end of its travel. Pushing it by hand tests the switch, its cable and its board port as one chain, with no motor involved.

**Parts:** none.

**Do:** Push the toolhead all the way to the **right** until you hear the endstop pod click, hold it there, and send `QUERY_ENDSTOPS`.

```
Send: QUERY_ENDSTOPS
Recv: // stepper_x:TRIGGERED stepper_y:open stepper_z:open
```

**Check:** Only `stepper_x` changes, and it goes back to `open` when you push the toolhead back to the middle.

**Helper:** Sends QUERY_ENDSTOPS while the adult holds the toolhead on the switch, then reads the reply aloud.

If the toolhead cannot reach the switch, look for a rubber rail stopper still on the rail, then for a racked gantry.

Source: [Voron startup wizard § Endstop check](https://docs.vorondesign.com/build/startup/startup.html#endstop-check) · [Klipper docs § QUERY_ENDSTOPS](https://www.klipper3d.org/G-Codes.html#query_endstops)

---

### Step 13.19 — Y endstop by hand

(no image — see text)

**What you're looking at:** The Y endstop is the other switch on the same pod, pressed when the whole gantry reaches the back of the machine. Same three-part chain, same test.

**Parts:** none.

**Do:** Push the gantry all the way to the **back** until the endstop clicks, hold it, and send `QUERY_ENDSTOPS`.

```
Send: QUERY_ENDSTOPS
Recv: // stepper_x:open stepper_y:TRIGGERED stepper_z:open
```

**Check:** Only `stepper_y` changes, and it releases when you move the gantry forward again.

**Helper:** Sends QUERY_ENDSTOPS while the adult holds the gantry at the back, then reads the reply aloud.

Source: [Voron startup wizard § Endstop check](https://docs.vorondesign.com/build/startup/startup.html#endstop-check) · [Klipper docs § QUERY_ENDSTOPS](https://www.klipper3d.org/G-Codes.html#query_endstops)

---

### Step 13.20 — Z endstop (the LDO nozzle probe) by hand

![LDO nozzle probe, finished, on the bench and not yet on the machine](assets/remote/13-initial-startup/ldo-nozzle-probe-installed.jpg)

**What you're looking at:** The photo is LDO's finished nozzle probe on the bench, off the machine: a sprung 5 mm shaft with a D2F microswitch under it. On yours it sits on the right bed extrusion just behind the plate. The nozzle presses that shaft at the end of every Z homing move, so this part, not the inductive probe, defines Z=0.

**Parts:** none.

**Do:** Press the nozzle probe's sliding shaft down with a finger until the D2F switch clicks, hold it, and send `QUERY_ENDSTOPS`.

```
Send: QUERY_ENDSTOPS
Recv: // stepper_x:open stepper_y:open stepper_z:TRIGGERED
```

**Check:** Only `stepper_z` changes, and the shaft springs back up **freely** to read `open` again.

**Helper:** Sends QUERY_ENDSTOPS while the adult holds the probe shaft down, then reads the reply aloud.

If the shaft is sticky, back off the probe body's set screw a quarter turn. That screw only stops the shaft falling out; it must not grip it.

Source: [LDO wiring photo z_stop_final.jpg](https://raw.githubusercontent.com/MotorDynamicsLab/LDOVoron2/8270e8c/Images/WiringGuide/z_stop_final.jpg) · [LDO wiring guide § Assembling the nozzle probe](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#assembling-the-nozzle-probe) · [Voron startup wizard § Endstop check](https://docs.vorondesign.com/build/startup/startup.html#endstop-check)

---

### Step 13.21 — `QUERY_PROBE` on the inductive probe

![Simulated printer: the Mainsail console, QUERY_PROBE answering probe: open](assets/screens/mainsail-console-query-probe.png)
![LDO photo of the inductive probe's fibreglass tape — front and sides only, sensing face bare](assets/remote/13-initial-startup/Probe_Insulation.jpg)

(no image of your own printer yet — simulated printer: your numbers differ)

**What you're looking at:** The Omron inductive probe senses metal without touching it; on this build it is used only to level the gantry and shape the mesh. The photo shows the fibreglass heat shield it must wear: front and sides only, sensing face bare.

**Parts:** none.

**Do:**

1. With the gantry still high and well clear of the bed, send `QUERY_PROBE`.
2. Hold a steel offcut or the flex plate up under the probe face and send it again.

```
Send: QUERY_PROBE
Recv: // probe: open

  (metal close to the probe)

Send: QUERY_PROBE
Recv: // probe: TRIGGERED
```

**Check:** The probe reads `open` when metal is far and `TRIGGERED` when metal is close.

**Helper:** Reads the probe state off the screen after each QUERY_PROBE and calls it back.

Stuck one way means wiring: check ground, signal and 24 V, and that `[probe] pin: nhk:PC15` matches the port. Only a reading that changes but is backwards takes `pin: !nhk:PC15`.

⚠ Rev D+ / LDO: the PROBE port is **JST-PH2.0** on Rev D+ and is **24 V only**. Also confirm the probe body still carries the supplied fibreglass tape on the **front and sides only, not the back and not the bottom**; tape on the sensing face changes the trigger height. (survey §4.1 ③, §4.2 p.143)

Source: [LDO wiring photo Probe_Insulation.jpg](https://raw.githubusercontent.com/MotorDynamicsLab/LDOVoron2/8270e8c/Images/WiringGuide/RevC/Probe_Insulation.jpg) · [Voron startup wizard § Probe check](https://docs.vorondesign.com/build/startup/startup.html#probe-check) · [Klipper docs § QUERY_PROBE](https://www.klipper3d.org/G-Codes.html#query_probe) · [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L308-326)

**You can now:** test any endstop or probe by hand, and explain why a normally closed switch that reads triggered untouched points to the wiring.

Pause: ~20 min since the last pause — all three endstops and the inductive probe answer correctly to `QUERY_ENDSTOPS` / `QUERY_PROBE`, tested by hand with nothing homed. Do not stop halfway through the endstop set: the value of this pass is seeing all four in one sitting.

---

## Part E — Homing and machine coordinates

### Step 13.22 — Home X, with an abort ready

![Mainsail control panel](assets/remote/13-initial-startup/voron-startup-mainsail-controls.png)

**Lesson 5 — Homing, with the stop in your hand.** How does a machine find itself? Each axis drives toward its switch until it touches, and only then does the machine know where it is. The Z homing move ends only when its switch trips, so you test the emergency stop before the first move and keep it ready for every one after. You also learn that the origin is set indirectly, by telling each axis how far its switch sits from it.

**What you're looking at:** The machine's first homing move, so the stop is tested first. `M112` typed alone on the line goes round the command queue while a move runs, because Mainsail sends it as its emergency-stop call; `RESTART` waits behind the move. The screenshot is the jog and homing panel.

**Parts:** none.

**Do:**

1. Two people: one owns the stop, one watches, hands out.
2. Test each stop, with `FIRMWARE_RESTART` after each: `M112` alone on the line, Mainsail's red **Emergency Stop**, and the touchscreen E-stop.
3. Put `M112` typed and unsent in a second window, then send `G28 X`.

**Check:** Each stop put Klipper in Shutdown, and the toolhead lifted 10 mm, travelled **right** to the X endstop, backed off 5 mm and touched again.

⚠ Before `G28 X`, confirm the gantry is still a third of the way up, where Step 13.17 left it: every homing move before Z is homed lifts it another 10 mm. Z is still released: if it has sunk, lift it slowly and evenly, a hand under each end, back to about 100 mm above the plate.

The 10 mm lift is `[safe_z_home] z_hop: 10`. If it moves any other way: `M112`, `FIRMWARE_RESTART`, note what happened, and still test Y before changing anything; you need both results to read the chart.

Source: [Voron docs image mainsail_controls.png](https://raw.githubusercontent.com/VoronDesign/Voron-Documentation/36b876b/build/startup/images/mainsail_controls.png) · [Voron startup wizard § XY homing check](https://docs.vorondesign.com/build/startup/startup.html#xy-homing-check) · [Klipper docs § M112](https://www.klipper3d.org/G-Codes.html#g-code-commands) · [Mainsail `src/store/printer/actions.ts`](https://github.com/mainsail-crew/mainsail/blob/develop/src/store/printer/actions.ts) (`sendGcode`: a line that is exactly `M112`, trimmed and case-insensitive, is sent as `printer.emergency_stop`; anything else goes to `printer.gcode.script` and queues) · [Klipper `webhooks.py`](https://github.com/Klipper3d/klipper/blob/f0892d8/klippy/webhooks.py) (the `emergency_stop` endpoint calls `invoke_shutdown` directly, without the G-code mutex)

---

### Step 13.23 — Home Y, then read the chart

![Voron V2 stepper locations and configuration guide](assets/remote/13-initial-startup/voron-v2-motor-configuration-guide.png)

**What you're looking at:** Homing Y and comparing what X and Y really did against Voron's chart sorts out the cause. The chart's upper block is a direction problem, fixed with one character in the config; the lower orange block means the two motors are swapped, fixed with the power off.

**Parts:** none.

**Do:**

1. With `M112` ready, send `G28 Y`. It lifts another 10 mm first, because Z is still not homed.
2. Compare what X and Y actually did against the chart, then send `M114`.

**Check:** The toolhead travelled to the **back** until it hit the Y endstop, and `M114` reads `X:350.000 Y:350.000`.

| Observation | Fix |
|---|---|
| Matches a column in the **upper** block of the chart | Invert `dir_pin` on the stepper that column marks *Inverted*. `[stepper_x]` is motor **B**, `[stepper_y]` is motor **A** |
| Matches the **lower (orange)** block | The motors themselves are swapped: **unplug and meter 0 V for ten seconds** as at [11.67](11-skirts-panels-door.md#step-1167-shut-down-unplug-and-prove-it-dead), exchange the A and B connectors at the board, close the bay, power on as at [13.9](#step-139-hotend-fan-stealthburner-bottom-fan), re-test |
| Gantry moves *downward* first instead of sideways | Z stepper directions are reversed. Go back to Step 13.16 |

Source: [Voron docs image V2-motor-configuration-guide.png](https://raw.githubusercontent.com/VoronDesign/Voron-Documentation/36b876b/build/startup/images/V2-motor-configuration-guide.png) · [Voron startup wizard § XY homing check](https://docs.vorondesign.com/build/startup/startup.html#xy-homing-check)

---

### Step 13.24 — Bed locating: line up the Z endstop and set the bed gap

![From above, the toolhead jogged left along the rear to the nozzle probe; from the side, rear to the left, the probe slid on its two M3×25 screws until the shaft is under the nozzle, 2 to 3 mm behind the plate's rear edge](assets/diagrams/1303-probe-under-nozzle.svg)
![LDO — the probe body in the hand with its PCB screwed on; not the machine](assets/remote/13-initial-startup/ldo-nozzle-probe-installation.jpg)

**What you're looking at:** Two things have to line up: the probe shaft directly under the nozzle, and 2–3 mm of clearance between that shaft and the back edge of the build plate. The photo is LDO's bench shot of the probe body, not how it sits on the extrusion.

**Parts:** none.

**Do:**

1. With `M112` ready, send `G28 X Y`, then jog the toolhead left along the rear until the nozzle lines up with the probe.
2. Loosen the probe's two M3×25 SHCS, slide it until the shaft is **directly under the nozzle**, and tighten them again.

**Check:** The nozzle tip is over the middle of the probe shaft, with a 2–3 mm gap to the plate's back edge across its travel.

⚠ Each `G28 X Y` lifts the gantry another 10 mm until Z is homed at Step 13.27. If it is getting near the top, lower it as at 13.17: one person with a hand under each end of the gantry (it sinks when the Z motors release), the other sending `M84`; lower it evenly and re-home.

If the bed fouls the shaft, loosen the bed and shift it forward. This is the last chance to do it easily.

Source: [LDO wiring photo z_stop_install_3.jpg](https://raw.githubusercontent.com/MotorDynamicsLab/LDOVoron2/8270e8c/Images/WiringGuide/z_stop_install_3.jpg) · [Voron startup wizard § Bed locating](https://docs.vorondesign.com/build/startup/startup.html#bed-locating) · [LDO wiring guide § Assembling the nozzle probe](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#assembling-the-nozzle-probe)

---

### Step 13.25 — Define the 0,0 point

(no image — see text)

**What you're looking at:** 0,0 is the machine's origin: the nozzle position Klipper calls X0 Y0. You set it indirectly, by telling each axis how far its endstop sits from that origin, which is why `position_endstop` and `position_max` always move together.

**Parts:** none.

**Do:**

1. Send `SET_STEPPER_ENABLE STEPPER=stepper_x ENABLE=0` and `SET_STEPPER_ENABLE STEPPER=stepper_y ENABLE=0`, never `M84`.
2. Push the toolhead by hand to the front-left corner. If it binds before the nozzle reaches the corner, stop.
3. With `M112` ready, send `G28 X Y`, then jog to X0 Y0, watching for skipping near the corner.

**Check:** The nozzle sits over the plate, within about 5 mm of the front-left corner, with no skipping on the way.

| Symptom | Fix |
|---|---|
| Nozzle too far **into** the bed | **Increase** `position_endstop` and `position_max` together, on that axis only. +2 mm on `[stepper_x]` moves 0,0 2 mm left |
| Nozzle **beyond** the bed edge | **Decrease** both together |
| Skips as it nears X0 or Y0, with nothing in the way and no racking: this machine has slightly less travel than stock | Send `G28 X Y`, then jog one axis at a time to 0 to find which one skips. **Decrease** both together on that axis until it stops |

Binding before the corner is racking or a mechanical fault, not a config problem. After any config edit: hand under the gantry, `FIRMWARE_RESTART`, then check again.

Source: [Voron startup wizard § Define 0,0 point](https://docs.vorondesign.com/build/startup/startup.html#define-00-point)

---

### Step 13.26 — Record the Z endstop coordinate into `[safe_z_home]`

(no image — see text)

**What you're looking at:** `M114` reports where Klipper believes the nozzle is. Parked over the probe shaft, its two numbers turn the deliberate placeholder in `[safe_z_home]` into a measured position: the one the toolhead moves to before every Z home from now on.

**Parts:** none.

**Do:**

1. With `M112` ready, send `G28 X Y`, jog the nozzle back to directly over the probe shaft from 13.24, and send `M114`.
2. Copy the X and Y values into `[safe_z_home] home_xy_position:`, replacing the placeholder `-10,-10`.
3. Put a hand under the gantry, then send `FIRMWARE_RESTART`.

```
Send: M114
Recv: X:236.000 Y:350.000 Z:10.000 E:0.000
```

**Check:** The values are yours, not the example above `(verify on bench)`.

**Helper:** Reads the M114 X and Y values aloud while the adult types them into safe_z_home.

Until you do this, a full `G28` fails with `Move out of range: -10.000 -10.000 …`, because the placeholder is outside `position_min: 0`. Set these again if you ever re-calibrate the X or Y endstop.

Source: [Voron startup wizard § Z endstop pin location](https://docs.vorondesign.com/build/startup/startup.html#z-endstop-pin-location) · [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L458-470)

---

### Step 13.27 — Full `G28`

(no image — see text)

**What you're looking at:** The full homing sequence: X to its switch, Y to its switch, then a move to the position you just recorded and a slow two-touch descent onto the nozzle probe. The stock `position_endstop: -0.5` is only a placeholder, so Z0 is not yet the plate.

**Parts:** none.

**Do:**

1. Have `M112` typed and unsent, and someone watching the nozzle.
2. Send `G28`: X goes right, Y goes back, then the nozzle descends slowly onto the nozzle probe at the `[safe_z_home]` position.
3. **Stop the descent with `M112`** if the nozzle is going to miss the shaft.

**Check:** Z homes on the probe: a first touch at `homing_speed: 8`, a 3 mm retract, and a second touch at 3 mm/s, with the nozzle pressing the shaft, not the printed body.

⚠ The Z homing move only ends when the switch trips. Beside the pin there is nothing to trip it: `position_min: -5` does not stop it, and the move runs on for up to 1.5 times the Z travel, about 500 mm, driving the nozzle into whatever is under it. [src](https://github.com/Klipper3d/klipper/blob/f0892d8/klippy/kinematics/corexy.py#L57-L60)

The stock `[stepper_z] position_endstop: -0.5` is a placeholder that Step 13.36 replaces, and its Z0 can sit at or below the plate. Do not send the nozzle to Z0 yet.

Source: [Voron startup wizard § Z endstop pin location](https://docs.vorondesign.com/build/startup/startup.html#z-endstop-pin-location) · [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L458-470) · [Klipper docs § SET_KINEMATIC_POSITION](https://www.klipper3d.org/G-Codes.html#set_kinematic_position)

**You can now:** home the machine with a tested stop ready, and explain how the distance from each switch to the origin decides where 0,0 lands.

Pause: ~30 min since the last pause — **homing works.** X, Y and Z home, the bed is located, 0,0 is defined, the `[safe_z_home]` position is written into `printer.cfg`, and a full `G28` completes without a crash. Klipper came back clean after the edits (commit them: `cd ~/printer_data/config && git add -A && git commit -m "13.26 safe_z_home"`). This is the biggest milestone in the chapter, and a good place to stop.

---

## Part F — Probe accuracy, cold

### Step 13.28 — `PROBE_ACCURACY` at the bed centre, cold

(no image — see text)

**Lesson 6 — Scatter, drift and steady heat.** Repeatability means this: do the same thing ten times and read the spread, because random scatter and a steady drift one way have different causes. It also teaches why heat comes before levelling: a tuned control loop holds each heater steady, and the frame only stops changing size once it has warmed through.

**What you're looking at:** `PROBE_ACCURACY` probes the same spot ten times and reports how far the readings scattered. It measures the machine's repeatability, not the bed: a small standard deviation (σ, the typical scatter) means the gantry comes back to the same height every time.

**Parts:** none.

**Do:**

1. Send `G28`, then `G0 X175 Y175 Z10 F6000`.
2. Step the nozzle down (`G0 Z9`, `G0 Z8`, …, then 0.5 mm steps below Z3), sending `QUERY_PROBE` after each, until it reads `TRIGGERED`. Stop if the nozzle nears the plate first.
3. Note that Z, send `G0 Z10`, then `PROBE_ACCURACY`.

```
Send: PROBE_ACCURACY
Recv: // PROBE_ACCURACY at X:175.000 Y:175.000 Z:10.000 (samples=10 retract=3.000 speed=10.0 lift_speed=10.0)
Recv: // probe: at 175.000,200.000 bed will contact at z=2.077500
      ... (8 more)
Recv: // probe: at 175.000,200.000 bed will contact at z=2.075000
Recv: // probe accuracy results: maximum 2.080000, minimum 2.075000, range 0.005000,
      average 2.077250, median 2.077500, standard deviation 0.001803
```

**Check:** The probe triggered with the nozzle still clear of the plate, the standard deviation is **< 0.003 mm**, and the ten values are not marching steadily one way.

**Helper:** Reads the range and the standard deviation off the screen and writes them down.

`PROBE_ACCURACY` drives down until the probe fires, so the step-down proves first that it fires before the nozzle lands, as the wizard's probe check does. The Z you noted is roughly the nozzle's height when the probe fires; Z0 is still the placeholder. Nozzle at the plate and no trigger: the What-if row "Probe triggers too late". [src](https://docs.vorondesign.com/build/startup/startup.html#probe-testing)

Values that trend one way are mechanical: Z pulley set screws, Z belt tensions. Random scatter is usually the probe mounting or its cable. The hot test at Step 13.32 is the QGL gate.

`[probe] y_offset: 25.0`, so the probe sits 25 mm behind the nozzle: that is why the probe Y reads 200 when the nozzle is at 175. Older Klipper prints these lines as `probe at 175.000,175.000 is z=2.077500`: the nozzle's X,Y rather than the probe's, and the same z. [src](https://github.com/Klipper3d/klipper/blob/v0.12.0/klippy/extras/probe.py#L139)

Source: [Voron startup wizard § Probe accuracy check](https://docs.vorondesign.com/build/startup/startup.html#probe-accuracy-check) · [Klipper docs § PROBE_ACCURACY](https://www.klipper3d.org/G-Codes.html#probe_accuracy) · [Klipper `probe.py`](https://github.com/Klipper3d/klipper/blob/f0892d8/klippy/extras/probe.py)

---

## Part G — PID, before QGL

### Step 13.29 — PID tune the bed at 100 °C

(no image — see text)

**What you're looking at:** PID is the control loop that holds a heater at its set temperature without overshooting or hunting. `PID_CALIBRATE` deliberately swings the heater above and below the target, measures how it responds, and computes the three numbers that steady it. Nothing else can happen while it runs.

**Parts:** none.

**Do:**

1. Move the nozzle to the bed centre, 5–10 mm above the surface.
2. Run the calibration. It takes about 10 minutes; leave it alone.

```
Send: G0 X175 Y175 Z10 F6000
Send: PID_CALIBRATE HEATER=heater_bed TARGET=100
      ... ~10 min ...
Recv: // PID parameters: pid_Kp=58.437 pid_Ki=2.347 pid_Kd=363.769
Recv: // The SAVE_CONFIG command will update the printer config file
Recv: // with these parameters and restart the printer.
```

**Check:** Klipper printed the bed's `pid_Kp/Ki/Kd`. Your numbers will differ: Klipper since October 2026 prints about half the example's values for the same heater. [src](https://github.com/Klipper3d/klipper/blob/master/docs/Config_Changes.md) Do **not** `SAVE_CONFIG` yet: 13.30 saves both tunes at once. [src](https://docs.vorondesign.com/build/startup/)

Source: [Voron startup wizard § PID tune heated bed](https://docs.vorondesign.com/build/startup/startup.html#pid-tune-heated-bed) · [Klipper docs § PID_CALIBRATE](https://www.klipper3d.org/G-Codes.html#pid_calibrate) · [Klipper docs § SAVE_CONFIG](https://www.klipper3d.org/G-Codes.html#save_config)

---

### Step 13.30 — PID tune the hotend at 245 °C with the part fan at 25 %

(no image — see text)

**What you're looking at:** The same procedure on the hotend, with the part fan at 25 % on purpose: that fan is a disturbance the heater faces in every real print, so tuning against it gives numbers that hold while printing.

**Parts:** none.

**Do:**

1. With the nozzle still over the bed centre from 13.29, set the part fan to 25 %, then run the hotend calibration, about 5 minutes.
2. Send `M107` and `G0 Z30`, put a hand under the gantry, then send `SAVE_CONFIG`: it saves both tunes and restarts.

```
Send: M106 S64
Send: PID_CALIBRATE HEATER=extruder TARGET=245
      ... ~5 min ...
Recv: // PID parameters: pid_Kp=26.213 pid_Ki=1.304 pid_Kd=131.721
Send: M107
Send: G0 Z30
Send: SAVE_CONFIG
```

**Check:** Klipper has restarted, and the bed and hotend `pid_Kp/Ki/Kd` are both in the auto-generated block. The hotend numbers differ from the example for the same reason as the bed's in 13.29.

Source: [Voron startup wizard § PID tune hotend](https://docs.vorondesign.com/build/startup/startup.html#pid-tune-hotend) · [Klipper docs § PID_CALIBRATE](https://www.klipper3d.org/G-Codes.html#pid_calibrate) · [Klipper `configfile.py`](https://github.com/Klipper3d/klipper/blob/f0892d8/klippy/configfile.py) (`SAVE_CONFIG` writes every pending value at once, then restarts)

---

## Part H — Quad gantry level

### Step 13.31 — Heat soak: bed 100 °C, hotend 150 °C

(no image — see text)

**What you're looking at:** A heat soak waits for the **frame** to warm up, not the bed. Aluminium extrusions grow as they warm, which moves the gantry relative to the bed, so anything measured cold was measured on a different machine.

**Parts:** none.

**Do:**

1. Send `SET_IDLE_TIMEOUT TIMEOUT=7200`, then `G28`.
2. Set the bed to 100 °C and the hotend to 150 °C.
3. Wait 10–20 minutes from cold. While it soaks, make 13.41's printer profile and slice the cube at the laptop, in the room; 13.41 then only checks it.

**Check:** The bed holds 100 °C without hunting and the hotend 150 °C, and `chamber_temp` rises only a few degrees with the machine open.

⚠ The LDO config ships `[idle_timeout] timeout: 1800`, and Klipper's idle timeout runs `TURN_OFF_HEATERS` then `M84` after 30 minutes without a move, which is exactly what a still soak looks like. `RESTART`, `FIRMWARE_RESTART` and every `SAVE_CONFIG` put it back to 1800.

150 °C is below `min_extrude_temp: 170` on purpose: hot enough to expand the toolhead, cool enough that nothing oozes. The soak gate at Step 13.32 is probe repeatability, not a chamber number.

Source: [Voron startup wizard § QGL with heated bed and chamber](https://docs.vorondesign.com/build/startup/startup.html#qgl-with-heated-bed-and-chamber) · [Klipper docs § SET_IDLE_TIMEOUT](https://www.klipper3d.org/G-Codes.html#set_idle_timeout) · [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L455-456)

**You can now:** read a repeatability test for spread and for drift, and explain why the heaters are tuned and the frame soaked before anything is levelled.

Pause: ~20 min since the last pause — cold `PROBE_ACCURACY` is in range, both PID tunes are saved, and the machine is holding its heat soak at bed 100 °C / hotend 150 °C. The soak is a real wait: leave it soaking, but do not leave the room with the heaters on.

---

### Step 13.32 — `PROBE_ACCURACY` hot — the gate on everything downstream

(no image — see text)

**Lesson 7 — Gates and shrinking numbers.** This session teaches you to treat one measurement as a gate: nothing after it is trusted until it passes, because a drifting probe lets levelling report success on a gantry that is still tilted. Then you watch a loop correct itself and judge it by one number that should get smaller on every pass.

**What you're looking at:** The same ten-probe repeatability test as 13.28, now hot, and the gate on everything after it. A probe still drifting makes gantry levelling report success while leaving the gantry tilted, and every later measurement inherits that error.

**Parts:** none.

**Do:**

1. With the printer at temperature, send `G0 X175 Y175 Z10 F6000` and run `PROBE_ACCURACY` again.
2. If the values are still drifting, wait another 5 minutes and repeat. **Do not run QGL until this passes.**
3. Write down how long it took to settle: that is your print-start soak time from now on.

**Check:** σ is **< 0.003 mm**, with no trend across the ten samples.

A drifting probe produces a QGL that looks like it converged and is not level. (survey §4.4 #16)

Source: [Voron startup wizard § Probe accuracy check](https://docs.vorondesign.com/build/startup/startup.html#probe-accuracy-check) · [Klipper docs § PROBE_ACCURACY](https://www.klipper3d.org/G-Codes.html#probe_accuracy)

---

### Step 13.33 — `QUAD_GANTRY_LEVEL`

(no image — see text)

**What you're looking at:** [QGL](16-glossary.md#q) probes four points near the bed's corners, works out how far each of the four Z motors must move to bring the gantry parallel to the bed, moves them one by one, and repeats. The number to watch is `Probed points range`: it should shrink on every pass.

**Parts:** none.

**Do:** Send `QUAD_GANTRY_LEVEL`. It probes the four points `50,25 / 50,275 / 300,275 / 300,25`, works out each Z motor's height against the gantry corners, adjusts, and repeats until the probed range is inside `retry_tolerance: 0.0075` or it runs out of `retries: 5`.

```
Send: QUAD_GANTRY_LEVEL
Recv: // Gantry-relative probe points:
Recv: // 0: 0.052500 1: 0.031250 2: -0.018750 3: 0.005000
Recv: // Actuator Positions:
Recv: // z: 0.061250 z1: 0.030000 z2: -0.022500 z3: 0.008750
Recv: // Average: 0.019375
Recv: // Making the following Z adjustments:
Recv: // stepper_z = -0.041875
Recv: // stepper_z1 = -0.010625
Recv: // stepper_z2 = 0.041875
Recv: // stepper_z3 = 0.010625
Recv: // Retries: 0/5 Probed points range: 0.071250 tolerance: 0.007500
      ... repeats ...
Recv: // Retries: 2/5 Probed points range: 0.005250 tolerance: 0.007500
```

**Check:** `Probed points range` **shrinks** on every pass and ends below 0.007500. Watch that number, not the single adjustments.

If it grows, Klipper aborts with `Retries aborting: Probed points range is increasing. Possibly Z motor numbering is wrong`: recheck the 13.13 Z map first, as the wizard says. If the map is right, or the range stalls well above the tolerance, the gantry is racked (pushed out of square): go to Step 13.34 now rather than retrying. [src](https://github.com/Klipper3d/klipper/blob/f0892d8/klippy/extras/quad_gantry_level.py)

Source: [Voron startup wizard § Quad gantry level](https://docs.vorondesign.com/build/startup/startup.html#quad-gantry-level) · [Voron startup wizard § Common QGL problems](https://docs.vorondesign.com/build/startup/startup.html#common-qgl-problems) · [Klipper docs § QUAD_GANTRY_LEVEL](https://www.klipper3d.org/G-Codes.html#quad_gantry_level) · [Video: Part 9 @2:49:11](https://www.youtube.com/watch?v=dmNwxUm4oik&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=10151s)

**You can now:** hold back the next step until its gate passes, and tell a correction that is converging from one that stalls or grows.

Pause: ~15 min since the last pause — hot `PROBE_ACCURACY` passed and **QGL converges**. Heaters can go off; `SET_IDLE_TIMEOUT TIMEOUT=1800` puts the timeout back (Ch 06b raises it again at Step 06b.1). Do not stop mid-QGL with the gantry at an unknown tilt; let the macro finish. If you had to stop it with `M112`, send `FIRMWARE_RESTART` with a hand under the gantry, heat up again, then send `G28` and `QUAD_GANTRY_LEVEL`.

---

### Step 13.34 — Hand off to Ch 06b: square the gantry, then re-tension A/B

![Fully release A/B tension before squaring](assets/remote/13-initial-startup/voron-gantry-squaring-ab-tension-release.png)

**Lesson 8 — What levelling cannot fix.** Level and square are different things: software can tilt the gantry parallel to the bed, but it cannot straighten a gantry that is pushed out of square. A racked gantry that levels is still a levelled parallelogram, so you leave this chapter to square it by hand, then come back.

**What you're looking at:** Squaring the gantry needs exactly what you now have, a printer that homes and runs QGL, so you leave here for Ch 06b. Squaring undoes belt tension: Ch 07's tension was provisional, Ch 06b puts back only a working tension, and final tension belongs to Ch 14. The diagram shows the A/B tensioners fully released, where squaring begins.

**Parts:** none.

**Do:**

1. Leave this chapter here and run [**Ch 06b gantry squaring**](06-z-axis-and-gantry-squaring.md#part-b-chapter-06b-gantry-squaring).
2. Do not skip it even if QGL converged: a QGL that converges on a racked gantry is a levelled parallelogram.

**Check:** Ch 06b's checkpoint is ticked and the A/B belts are back at its provisional tension.

Ch 06b fully releases A/B belt tension and drops the lower Z joints, then leaves the gantry square, cold, with the A/B belts at a provisional tension. (survey §5.2 W1)

**Final** belt tensions are [Ch 14 Steps 14.4–14.6](14-calibration.md#part-b-belts-final-tension): A/B 110 Hz, Z 140 Hz, both over 150 mm, cold with the door open.

Source: [Voron docs image Gantry-ABTension.png](https://raw.githubusercontent.com/VoronDesign/Voron-Documentation/36b876b/build/mechanical/images/v2_gantry_squaring/Gantry-ABTension.png) · [Voron docs — V2 gantry squaring](https://docs.vorondesign.com/build/mechanical/v2_gantry_squaring.html)

**You can now:** explain why a gantry that levels can still be out of square, and why squaring it undoes the belt tension set before.

Pause: ~10 min since the last pause — you are handed off to **Ch 06b**: A/B tension fully released, Z joints dropped, gantry squared cold to the manual's procedure and the A/B belts back at a provisional tension. Come back to 13.35 with Checkpoint 06b ticked. Do not re-run QGL until A/B tension is restored.

**Next:** [Ch 06b Step 06b.1](06-z-axis-and-gantry-squaring.md#step-06b1-raise-the-stepper-idle-timeout)

---

### Step 13.35 — Re-heat and re-QGL after squaring

(no image — see text)

**Lesson 9 — Measure the machine as it will print.** A measurement belongs to the state it was taken in: everything measured before squaring is out of date, and Z=0 and the mesh are taken hot and after levelling because the plate and the gantry change shape with temperature. You set the nozzle height by feel with a sheet of paper, then check it by going back to the same spot and feeling again. The nozzle and the plate are hot for most of it, so the paper is held by its far edge and fingers stay off the plate and the toolhead.

**What you're looking at:** Everything measured before squaring is now out of date, so the soak, the probe check and the levelling are all repeated on the squared machine. QGL runs twice, as Voron's squaring guide runs it several times to settle the gantry.

**Parts:** none.

**Do:**

1. With the machine still open and no panels on, send `SET_IDLE_TIMEOUT TIMEOUT=7200` again.
2. Set the bed to 100 °C and the hotend to 150 °C, and soak for the time you recorded at 13.32.
3. Send `G28` and `G0 X175 Y175 Z10 F6000`, run `PROBE_ACCURACY` until σ is under 0.003 mm, then `QUAD_GANTRY_LEVEL` twice.

**Check:** Both runs end with `Probed points range` below 0.007500 and no retry error.

A `Too many retries` or tolerance error now often means Z joints left a little too loose: snug them slightly and run it again. A range that still stalls means the squaring did not take: go back to Ch 06b. [src](https://docs.vorondesign.com/build/mechanical/v2_gantry_squaring.html#method)

Ch 06b's `RESTART` put `[idle_timeout]` back to 1800 s. Stay hot through 13.39: one `SAVE_CONFIG` there keeps Z=0 and the mesh together.

Source: [Voron startup wizard § QGL with heated bed and chamber](https://docs.vorondesign.com/build/startup/startup.html#qgl-with-heated-bed-and-chamber) · [Klipper docs § QUAD_GANTRY_LEVEL](https://www.klipper3d.org/G-Codes.html#quad_gantry_level)

---

## Part I — Z offset (Z=0)

### Step 13.36 — `Z_ENDSTOP_CALIBRATE` and the paper test

![The paper under the nozzle, the three TESTZ step sizes, and the three feels: slides free, light drag to ACCEPT at, pinned](assets/diagrams/1304-paper-test-testz.svg)
![Mainsail manual probe dialog](assets/remote/13-initial-startup/voron-startup-mainsail-manual-probe.png)

**What you're looking at:** `Z_ENDSTOP_CALIBRATE` steps the nozzle down in known amounts until a sheet of paper just drags under it, then records that height as Z=0; the screenshot is its manual-probe dialog. The paper is ~0.1 mm thick, so this Z=0 sits one paper-thickness above the plate.

**Parts:**

- tool: printer paper, one sheet

**Do:**

1. Hot and levelled: send `G28`, then `G0 X175 Y175 Z10 F6000`, check the tip is clean, and slide the paper under it.
2. Run `Z_ENDSTOP_CALIBRATE`. Step down with `TESTZ Z=-1` until close, then `TESTZ Z=-0.1`; `TESTZ Z=0.1` backs off.
3. Send `ACCEPT` at the first drag. No `SAVE_CONFIG` yet: 13.39 saves it with the mesh.

```
Send: Z_ENDSTOP_CALIBRATE
Recv: // Starting manual Z probe. Use TESTZ to adjust position.
Recv: // Finish with ACCEPT or ABORT command.
Recv: // Z position: ?????? --> 10.000 <-- ??????
Send: TESTZ Z=-1
Recv: // Z position: ?????? --> 9.000 <-- 10.000
      ... down to ...
Send: TESTZ Z=-0.1
Recv: // Z position: 0.150 --> 0.250 <-- 0.350
Send: ACCEPT
Recv: // stepper_z: position_endstop: -0.750
Recv: // The SAVE_CONFIG command will update the printer config file
Recv: // with the above and restart the printer.
```

**Check:** You accepted at a light drag, where the paper still slides but with resistance, and Klipper printed a new `position_endstop`.

⚠ **Hot: the nozzle is at 150 °C and the plate at 100 °C.** Hold the paper by its far edge, keep fingers off the plate and the toolhead, and clean the tip with a brass brush, never a finger.

The Voron wizard adds a `TESTZ Z=-0.1` when this is done hot. Do **not** here: Z homes with the nozzle itself pressing the probe pin, so the hot nozzle's growth cancels out, and 13.42 closes the paper gap on a real first layer.

Klipper prints `old position_endstop − the Z you accepted at`: stock `−0.5`, accept at `0.250`, gives `−0.750`. The small back-and-forth on tiny moves is deliberate backlash compensation. This sets Z=0 from the **nozzle probe**, not the inductive probe: `[probe] z_offset: 0` stays uncalibrated on purpose, because that probe is used only for QGL and mesh shape.

Source: [Voron docs image mainsail_manual_probe.png](https://raw.githubusercontent.com/VoronDesign/Voron-Documentation/36b876b/build/startup/images/mainsail_manual_probe.png) · [Voron startup wizard § Z offset adjustment](https://docs.vorondesign.com/build/startup/startup.html#z-offset-adjustment) · [Klipper docs § MANUAL_PROBE / TESTZ](https://www.klipper3d.org/G-Codes.html#manual_probe) · [Klipper `manual_probe.py`](https://github.com/Klipper3d/klipper/blob/f0892d8/klippy/extras/manual_probe.py) · [Video: More Extras! @3:53:57](https://www.youtube.com/watch?v=D_44fDp9xt8&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=14037s) (differs: Euclid probe (Klicky fitted later, Part 11); this kit uses the Omron inductive probe + LDO nozzle probe, Klicky bagged)

---

## Part J — Bed mesh

### Step 13.38 — Confirm the `[bed_mesh]` section from Ch 12

(no image — see text)

**What you're looking at:** `[bed_mesh]` is one config section, owned by Ch 12, and this step only confirms it survived. `PRINT_END` calls `BED_MESH_CLEAR`, which is why a missing section shows up as a console warning at the end of every print rather than as a failure.

**Parts:** none.

**Do:**

1. Still hot from 13.36, open `printer.cfg` and confirm the `[bed_mesh]` section from Ch 12 Step 12.34 is present and unchanged.
2. Do not edit or restart: a restart drops the heat and the accepted Z.

**Check:** `grep -A4 '^\[bed_mesh\]' ~/printer_data/config/printer.cfg` returns the block, and `BED_MESH_CLEAR` is accepted at the console.

The LDO config ships no `[bed_mesh]` section at all, so `PRINT_END` prints `Unknown command:"BED_MESH_CLEAR"` until one exists. A rejected section is a range error: fix it in Ch 12, not here. (survey §4.4 #15)

Source: [Klipper docs § bed_mesh](https://www.klipper3d.org/Config_Reference.html#bed_mesh) · [Klipper docs § Bed Mesh](https://www.klipper3d.org/Bed_Mesh.html) · [`leviathan-printer-rev-d-sbv2.cfg` `PRINT_END`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L629-652)

---

### Step 13.39 — `BED_MESH_CALIBRATE`

(no image — see text)

**What you're looking at:** `BED_MESH_CALIBRATE` probes a grid across the plate and stores the height at each point, so Klipper can correct Z all the time as the nozzle travels. It is taken hot and after levelling, because both the plate and the gantry change shape with temperature.

**Parts:** none.

**Do:**

1. Still hot and levelled from 13.35–13.36, send `BED_MESH_CALIBRATE`: 49 points, a few minutes.
2. Send `BED_MESH_OUTPUT`, then `G0 Z30`, put a hand under the gantry, and send `SAVE_CONFIG`: it saves the 13.36 Z=0 and this mesh, then restarts.
3. Over SSH, commit the saved file: `cd ~/printer_data/config && git add -A && git commit -m "13.39 Z=0, mesh, PID"`.

```
Send: BED_MESH_CALIBRATE
      ... 49 probes ...
Recv: // Mesh Bed Leveling Complete
Recv: // Bed Mesh state has been saved to profile [default]
Recv: // for the current session.  The SAVE_CONFIG command will
Recv: // update the printer config file and restart the printer.
Send: BED_MESH_OUTPUT
Send: G0 Z30
Send: SAVE_CONFIG
```

**Check:** `BED_MESH_OUTPUT` showed the whole plate inside roughly ±0.10 mm at 100 °C, the saved block holds `position_endstop` and the `default` mesh, and `git log` shows the commit.

A corner 0.3 mm out of line with the rest points at a bed screw tightened cold in Ch 03, not at a bad plate. Mesh **after** QGL, always, and mesh again whenever you change the bed or the plate.

This mesh is a hot mesh at 100 °C. It is not valid for a 60 °C PLA bed: take a second profile later if you print cold materials.

Source: [Voron startup wizard § Bed leveling](https://docs.vorondesign.com/build/startup/startup.html#bed-leveling) · [Klipper docs § BED_MESH_CALIBRATE](https://www.klipper3d.org/G-Codes.html#bed_mesh_calibrate) · [Klipper docs § Bed Mesh](https://www.klipper3d.org/Bed_Mesh.html) · [Klipper `configfile.py`](https://github.com/Klipper3d/klipper/blob/f0892d8/klippy/configfile.py) (`SAVE_CONFIG` writes every pending value at once)

---

### Step 13.37 — Sanity-check Z=0

(no image — see text)

**What you're looking at:** The same sheet of paper, now a check rather than a measurement: the nozzle goes to the Z=0 you just saved, and the paper should behave the same way. A **larger** `position_endstop` puts the nozzle closer to the bed.

**Parts:**

- tool: the same sheet of paper

**Do:**

1. Straight after 13.39's restart, set the bed to 100 °C and the hotend to 150 °C again.
2. Once both are back, send `G32`, then `G0 X175 Y175 Z0 F1200`, and slide the paper under the nozzle.

**Check:** The paper drags but is not pinned or torn, and the nozzle has not touched the PEI: at Z0 it sits one paper-thickness above it.

⚠ **Hot again: the plate is at 100 °C and the nozzle at 150 °C.** Hold the paper by its far edge and keep fingers off the plate and the toolhead.

`SAVE_CONFIG` let the gantry sink, and `G28` alone homes Z at the nozzle-probe pin behind the plate, so any tilt shows up at the centre. `G32`, the LDO macro, homes, runs QGL and homes Z again, as 13.36's Z=0 was taken.

If it is wrong, re-heat and re-QGL as at 13.35, run Step 13.36 again, then park and `SAVE_CONFIG` as at 13.39. Do not hand-edit `position_endstop`: −0.700 is closer than −0.750.

Source: [Voron startup wizard § Z offset adjustment](https://docs.vorondesign.com/build/startup/startup.html#z-offset-adjustment) · [Klipper docs § Manual Level](https://www.klipper3d.org/Manual_Level.html)

**You can now:** set a nozzle height with a sheet of paper, check it a second time, and say why it is done hot and after levelling.

Pause: ~30 min since the last pause — re-heated and re-QGL'd after squaring, Z=0 set by the paper test and a hot mesh taken, both saved in one `SAVE_CONFIG` and committed, and Z=0 checked at the bed centre. Heaters off; the machine now knows where the bed is.

---

## Part K — First print

The first print is the last check in this chapter, not the start of tuning. You print the cube **once**, here. Step 13.40 loads the first filament and **measures** `rotation_distance`: that measurement belongs to this chapter, and Ch 14 Step 14.7 only re-checks and refines it after the first print. Measuring the cube is Ch 14's job and stays there. Keep the cube.

### Step 13.40 — Set the extruder rotation distance (Ch 14 procedure)

![The top of the Clockwork 2.5 with the PTFE lifted off: tape on the bare filament 120 mm above the collet, and after G1 E100 F60 the tape at R, about 20 mm](assets/diagrams/1302-rotation-distance-tape.svg)

**Lesson 10 — Every flow number rests on one measurement.** Measure what the extruder really pushes before trusting any print, because extrusion error looks like a first-layer problem. Then the first print, where you set the first layer while it prints and save it only once the print has finished, and a shutdown in the right order, so the file holding every calibration is never cut off mid-write.

**What you're looking at:** `rotation_distance` is how far the filament moves per drive-gear turn; every flow number rests on it. [src](https://www.klipper3d.org/Rotation_Distance.html#using-a-gear_ratio)

**Parts:**

- consumable: Prusament ASA, dried
- tool: steel rule or caliper
- consumable: masking tape

**Do:**

1. Add `max_extrude_only_distance: 150` to `[extruder]`; `G0 Z30` if homed, a hand under the gantry, `RESTART`.
2. Feed the filament, tip cut square, down the PTFE to the gears. Send `G28`, then `LOAD_FILAMENT TEMP=260`. Not grabbing? Open the latch, push it through, close it, resend.
3. Park: `G0 X175 Y10 Z50 F6000`. Unclip the collet, press its ring down, and slide the PTFE out and up. Tape the filament **120 mm** above the collet, run the lines below, watching the gears, and measure to the tape: R.
4. Push the PTFE back in and refit its clip.

```
M83
G1 E100 F60
```

**Check:** R reads about 20 mm, so 100 mm went in, within **0.5 %**.

Plastic curling out sideways (a partial clog) or a clicking gear (skipping) spoils the reading: fix it and measure again. Ellis runs the test more than once to see that R repeats.

⚠ **Hot: the nozzle stays at 260 °C for this whole step.** The load macro heats it and nothing turns it off. Brush the blob off with a brass brush, never a finger, and work only at the top of the toolhead.

⚠ Watch the gears. If the filament is pushed *back up* the tube, invert `[extruder] dir_pin` by adding or removing the `!` on `nhk:PB9`; hand under the gantry, `RESTART`, `G28`, and send the macro again. That is the extruder direction test.

Klipper's default limit is **50 mm**, so without that config line a single `G1 E100` errors out with "Extrude only move too long". The load macro heats and waits. Park still at 260 °C and extrude slowly, in relative mode, at 1 mm/s. The tape must sit on bare filament, and the reverse-bowden covers it right up to the collet, so the tube comes off for this measurement. It has to slide about 130 mm up the filament to clear the tape (verify on bench); if it will not, park nearer to where the tube leaves the frame and try again. [src](https://ellis3dp.com/Print-Tuning-Guide/articles/extruder_calibration.html)

Write the value you end on into `[extruder] rotation_distance`; hand under the gantry, `RESTART`, and commit. Get it right before the first print: extrusion error looks like a first-layer problem.

??? note "The arithmetic, how to iterate, and the two classic mistakes"

    ```
    actual_extruded       = 120 − R
    new_rotation_distance = old_rotation_distance × (actual_extruded / 100)
    ```

    R is what the rule reads, **not** the amount extruded: forgetting the subtraction is
    the classic way to land a rotation distance five times too small. The other one:
    always use your *current* `rotation_distance` in the formula, never the original.
    And remember **a higher value means less filament comes out.**

    Iterate without restarting using
    `SET_EXTRUDER_ROTATION_DISTANCE EXTRUDER=extruder DISTANCE=<value>`, then write the
    final number into `[extruder] rotation_distance` and `RESTART`, a hand under the gantry. `M83` before every
    `G1 E100`: in absolute mode the move only extrudes 100 mm if E happens to be 0.

    Extruding slowly is deliberate: it removes the pressure-related error a fast extrude
    introduces. If you would rather not raise `max_extrude_only_distance`, the Voron
    guide's way is to extrude 50 mm twice instead.

    With `gear_ratio` set, Klipper counts `rotation_distance` per turn of the drive gear,
    not per motor turn.

    The published starting value for Clockwork 2.5, which keeps Clockwork 2's Bondtech
    gears, is `rotation_distance: 22.6789511` with `gear_ratio: 50:10`, in both LDO's
    config and Voron's
    ([src](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L244-L249),
    [src](https://github.com/VoronDesign/Voron-2/blob/7b32e40/firmware/klipper_configurations/Octopus/Voron2_Octopus_Config.cfg#L241-L246));
    expect to land within
    about ±2 % of that. If you are 5 %+ off and the run showed no skipping or clog,
    check the `gear_ratio` (50:17 is Clockwork **1**) before calibrating further.

Source: [Voron startup wizard § Extruder calibration (e-steps)](https://docs.vorondesign.com/build/startup/startup.html#extruder-calibration-e-steps) · [Klipper docs § Rotation distance](https://www.klipper3d.org/Rotation_Distance.html) · [Klipper docs § SET_EXTRUDER_ROTATION_DISTANCE](https://www.klipper3d.org/G-Codes.html#set_extruder_rotation_distance) · [Ellis' Print Tuning Guide — extruder calibration](https://ellis3dp.com/Print-Tuning-Guide/articles/extruder_calibration.html) · [`leviathan-printer-rev-d-sbv2.cfg` `LOAD_FILAMENT`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L723-L746)

---

### Step 13.41 — Make the Voron printer profile and slice the cube

(no image — see text)

**What you're looking at:** `Voron_Design_Cube_v7` is a 30 mm test cube that batch B00 already printed on the Prusa. Everything so far was sliced with the Core One+ profile. The Voron profile is four things: the 350 mm bed, the Klipper flavour, a start G-code calling `PRINT_START`, and a physical printer.

**Parts:**

- tool: the laptop with PrusaSlicer 2.9.8
- tool: the `Voron_Design_Cube_v7.stl` file

**Do:**

1. Reselect CORE One HF0.4 unmodified and save it as `Voron 2.4 350`: 350 × 350, height 330, Klipper, Z offset 0; untick binary G-code and auto temperatures.
2. Set the Start G-code below and the End to `PRINT_END`; add the physical printer `voron.local` and press **Test**.
3. Slice the cube at 260/110, compensations off, seam at the rear.

```
PRINT_START BED=[first_layer_bed_temperature] EXTRUDER=[first_layer_temperature] CHAMBER=0 FILAMENT={filament_type[initial_tool]}
```

**Check:** A `.gcode` file starts `PRINT_START BED=110 EXTRUDER=260 CHAMBER=0 FILAMENT=ASA`, with no `M190`/`M109` before it and `EXCLUDE_OBJECT_DEFINE` inside; Z offset 0, seam rear, **Test** passed.

The cube is [`Voron_Design_Cube_v7.stl`](https://github.com/VoronDesign/Voron-2/tree/Voron2.4/STLs/Test_Prints), the same file batch B00 printed on the Prusa, exactly **30.000 × 30.000 × 30.000 mm**. Slice it at **hotend 260 °C, bed 110 °C, XY size compensation 0, shrinkage compensation 0 %**, no supports, seam to the rear: the same overrides the Prusa profile uses, so the two cubes can be compared. Chamber temperature is **not** a slicer setting on this machine yet: with **Emit temperature commands automatically** off, the filament's chamber values emit no `M141`/`M191`; the chamber is `CHAMBER=` on `PRINT_START`, kept at **0**, a timed soak, until Ch 14 has measured what the closed chamber reaches.

If export is refused with "Machine limits cannot be emitted to G-Code when Klipper firmware flavor is used", set **How to apply limits** back to **Use for time estimate**. A `.bgcode` file instead of `.gcode` means **Supports binary G-code** is still ticked.

Where things are: pick `Prusa CORE One HF0.4 nozzle` again from the printer list and **discard** changes, because a plate project leaves it "(modified)" with this project's `z_offset` **+0.08**, which a Save as would carry onto the Voron. Then **Printer Settings** → **Save as…**, bed origin **0, 0**, **General → Z offset 0**; **G-code flavor: Klipper** under General → Firmware, then OK its dialog; **Supports binary G-code** under General → Firmware in Expert mode; **Emit temperature commands automatically** under Custom G-code. The Start and End G-code each replace everything in their box. The physical printer is the icon next to the printer preset → *Add physical printer*, no API key.

??? note "Why each setting"

    Why: the flavor dialog switches **Machine limits → How to apply limits** to **Use for time estimate**, because Klipper takes no machine limits from G-code. The Core One preset ships binary G-code ticked, and Klipper reads only plain `.gcode`. Unticking the automatic temperature commands stops PrusaSlicer adding `M104`/`M190` before `PRINT_START`, which would heat the hotend before homing and home Z on the nozzle-probe pin through hot ooze. `FILAMENT=` passes the filament type, so `PRINT_START` runs the Nevermore only for materials that need it. Saving as a copy keeps the Prusament ASA and STRUCTURAL presets from [print/00-slicer-setup.md](print/00-slicer-setup.md) compatible with it. **Extruder 1**: nozzle **0.4** stays; leave retraction at the copied value and tune it with Ellis' retraction section after Ch 14 `(verify on bench)`.

    The Voron slicer guide's own starting point is 240 °C / 100 °C / 92 % flow for ABS. Use 260/110 here anyway: it is the Prusament ASA figure, and it makes this cube comparable with the B00 reference you caliper it against at [Ch 14 Step 14.11](14-calibration.md#step-1411-caliper-the-cube-against-the-prusa-printed-one).

**Host Type** is **Klipper (via Moonraker)**. Already made the profile during the 13.31 soak? Just run the Check.

Source: [Voron-2 `STLs/Test_Prints/`](https://github.com/VoronDesign/Voron-2/tree/de7e89d/STLs/Test_Prints) · [Voron docs — first print](https://docs.vorondesign.com/build/slicer/first_print.html) · [Voron docs — slicer setup](https://docs.vorondesign.com/build/slicer/) · [Moonraker configuration § octoprint_compat](https://moonraker.readthedocs.io/en/latest/configuration/#octoprint_compat) · [PrusaSlicer `PrintConfig.cpp`](https://github.com/prusa3d/PrusaSlicer/blob/version_2.9.7/src/libslic3r/PrintConfig.cpp#L2501-L2509) (the Host Type list) · [PrusaSlicer 2.9 `LabelObjects.cpp`](https://github.com/prusa3d/PrusaSlicer/blob/version_2.9.2/src/libslic3r/GCode/LabelObjects.cpp) (Firmware-specific labels are `EXCLUDE_OBJECT_DEFINE` under Klipper) · [print/00-slicer-setup.md](print/00-slicer-setup.md) (the project's +0.08 `z_offset`) · [Ch 12 Step 12.36](12-software.md#step-1236-replace-print_start-with-a-skeleton-that-waits-on-the-chamber)

---

### Step 13.42 — Print it, and set the first-layer squish

![First-layer lines cut across: round with gaps when too high, touching but each still visible when right, a ridged glassy sheet when too low; callout 2 marks the Z_ADJUST step for each fault](assets/diagrams/1307-first-layer-squish.svg)
![Voron cereal](assets/remote/13-initial-startup/voron-slicer-cereal-test-print.png)

**What you're looking at:** Aim for the middle picture: lines that touch with no gaps but stay visible. Babystepping moves Z live while the layer prints; `Z_OFFSET_APPLY_ENDSTOP` saves that live change. The cereal is Voron's reward for a first print.

**Parts:**

- reused: the flex plate, cleaned
- consumable: Prusament ASA, already loaded
- consumable: IPA

**Do:**

1. Upload from the slicer using the physical printer from 13.41, start it, and **watch the whole first layer**.
2. Adjust Z live in 0.01 mm steps with the lines below; Mainsail's "Z Offset" babystep control does the same.
3. Note the total you end on and **let the cube finish.** Only then save it: `Z_OFFSET_APPLY_ENDSTOP`, then, a hand under the gantry, `SAVE_CONFIG`.

```
SET_GCODE_OFFSET Z_ADJUST=-0.01 MOVE=1     ; closer to the bed
SET_GCODE_OFFSET Z_ADJUST=0.01 MOVE=1      ; further away
```

**Check:** On smooth PEI the bottom has **no gaps between the lines and no ridging**, and you can still see each line.

As the print starts, the console shows `Unknown command:"M572"` and `Unknown command:"M142"`: two Prusa-only codes in the Prusament ASA filament preset's start G-code. Klipper reports them and carries on, so they are harmless. [src](https://github.com/Klipper3d/klipper/blob/f0892d8/klippy/gcode.py#L316)

Mainsail shows the total next to the Z-offset buttons. `SAVE_CONFIG` restarts Klipper and would abort a running print: never send it mid-print. Keep the cube.

Do **not** use `Z_OFFSET_APPLY_PROBE`: this machine's Z reference is the LDO nozzle probe, not the inductive probe. After the save, `stepper_z: position_endstop` in the saved block has moved by the amount you babystepped; babystepping alone is lost on restart. (survey §3.3) Completely featureless and glassy is too much squish. Do not touch input shaper or pressure advance until this print has finished successfully.

Source: [Voron docs image voron_cereal.png](https://raw.githubusercontent.com/VoronDesign/Voron-Documentation/36b876b/build/slicer/images/voron_cereal.png) · [Voron docs — first print](https://docs.vorondesign.com/build/slicer/first_print.html) · [Ellis' Print Tuning Guide — first layer squish](https://ellis3dp.com/Print-Tuning-Guide/articles/first_layer_squish.html)

---

### Step 13.43 — Shut down properly

(no image — see text)

**What you're looking at:** The Pi's files can be corrupted by losing power mid-write, and the file at risk holds every calibration in this chapter, so the Pi shuts down first and mains goes off after.

**Parts:** none.

**Do:**

1. Commit the config: `cd ~/printer_data/config && git add -A && git commit -m "Ch 13 done: PID, Z endstop, mesh, rotation_distance"`.
2. In a terminal on the laptop, copy it off the Pi, typing your Pi user name in place of `<youruser>`, brackets included: `scp -r <youruser>@voron.local:printer_data/config ./voron-config-ch13`.
3. Once the hotend reads under 50 °C and its fan has stopped, use the web interface's **Shutdown**, wait a minute after Mainsail loses the printer, then switch off at the inlet.

**Check:** `git log` on the Pi shows this chapter's commits above the Ch 12 baseline, and the laptop holds a copy of the directory.

**Helper:** Watches Mainsail, says when it loses the printer, and times the minute.

⚠ Pulling power on a running Pi corrupts the SD card and costs you Ch 12 all over again.

The hotend fan cools the heatsink only while Klipper runs and the nozzle is above 50 °C (`heater_temp: 50.0`, Step 13.9); shutting down hot stops it with the heat still in the hotend.

Source: [Voron startup wizard § Finish](https://docs.vorondesign.com/build/startup/startup.html#finish) · [Voron startup wizard § Next: slicer setup](https://docs.vorondesign.com/build/startup/startup.html#next-slicer-setup)

**You can now:** check an extruder against a measured length, set a first layer while it prints, and shut the machine down without putting its saved settings at risk.

Pause: ~30 min since the last pause — extruder rotation distance set, the Voron cube sliced, printed and its first-layer squish dialled in, and the machine shut down properly. Ready for Checkpoint 13, then Ch 11 Part B.

---

## Part L — Add-on: nozzle scrubber with sheet stops

This part is optional. It fits jinetix's silicone nozzle scrubber on the rear of the bed extrusions: a brush bracket and its magnetic purge bucket (a cup that catches the ooze) on the left, and a narrow stop bracket on the right. Nothing is printed until this part has measured the machine and decided which parts fit, or that none do. `PRINT_START` then wipes the nozzle before the Z home that counts.

### Step 13.44 — Inspect the plate edge and the room behind it

(no image — see text)

**Lesson 11 — Decide from your own numbers.** Let measurements decide whether an add-on fits before anything is printed: a published design is drawn around its author's machine, and yours sets the heights that matter. You take five measurements, and a calculator turns them into a decision, which can be no.

**What you're looking at:** Behind the plate, each bed extrusion needs a bare top for a 38 mm bracket that butts against the plate's rear edge. The brush sits on that edge outboard of (outside) the left extrusion, so the edge must be straight there.

**Parts:**

- tool: steel rule
- tool: digital caliper

**Do:**

1. With the machine off, check whether the plate's rear edge is straight outboard of the left bed extrusion.
2. Measure each extrusion top with the rule, from the plate edge back to the first obstacle.
3. Note what stands above either top there, probe collar included.

**Check:** The edge is straight, the left has at least 39 mm of bare top, and the right side's length and the collar are noted, all written down.

**Helper:** Holds the rule on each extrusion top and reads the clear length aloud.

A notched edge at the brush, or under 39 mm of bare top on the left, ends the add-on here. The right side only decides whether the narrow stop bracket is fitted.

Nothing is printed before the decision step, so these looks cost nothing. Bed leads, the WAGO mount and the Nevermore all belong inboard and below the tops.

Source: [Printables 796563 — jinetix, nozzle scrubber w/ sheet stops](https://www.printables.com/model/796563) · [Voron manual p.161](https://github.com/VoronDesign/Voron-2/blob/de7e89d/Manual/Assembly_Manual_2.4r2.pdf#page=161) · [LDO wiki build-plate mapping](https://docs.ldomotors.com/_files/v2-wire-guide/build-plate-mapping.png)

---

### Step 13.45 — Measure the sheet height and the wiper

![Seen from the machine's left, rear to the left: the caliper standing on its end on the flex plate at the rear edge, its depth rod down to the left bed extrusion top (H, callout 1); the A1 wiper's height w, base underside to bristle tips (callout 2)](assets/diagrams/1305-scrubber-measurements.svg)

**What you're looking at:** The printed parts are drawn from the bed-extrusion top up. The author's LDO stack puts the flex plate's top 20.05 mm above it; yours sets how far the brush stands above the sheet, and the wiper's own height adds to that. The wiper must be in hand for this step.

**Parts:**

- staged: Bambu A1 heatbed nozzle wiper ×1 — from bin 13-scrubber, bought at Ch 00
- tool: digital caliper

**Do:**

1. Stand the caliper's end on the flex plate's rear edge, depth rod just past it, and run the rod down to the left extrusion top: that is H.
2. Caliper the wiper from the underside of its base to the bristle tips: that is w.

**Check:** Both numbers are written down. Expect H near 20 mm, and w near 3.85 mm, or 4.0 mm for a clone.

**Helper:** Reads both caliper values aloud and writes them on the record card.

Ch 00's tool list carries the wiper's buy row.

Source: [Printables 796563 — height notes and BOM](https://www.printables.com/model/796563) · [Bambu Lab — Heatbed Nozzle Wiper A1/A2L](https://us.store.bambulab.com/products/heatbed-nozzle-wiper-a1)

---

### Step 13.46 — Measure the Omron height and the reach past the plate

![Seen from the machine's left, rear to the left: the Omron face d above the nozzle tip (callout 1), G above the left bed extrusion top (2), and the nozzle O past the plate's rear edge (3); d and G are read at Z10, less 10](assets/diagrams/1308-omron-height-and-reach.svg)

**What you're looking at:** The Omron rides 25 mm behind the nozzle, so it sweeps the strip behind the plate whenever the rear rows print. d and G are its height; O is how far the nozzle travels past the plate's rear edge.

**Parts:**

- tool: digital caliper

**Do:**

1. Power on with `M112` ready, send `G32`, then `G0 X175 Y175 Z10`. The Omron face to the plate, minus 10, is d.
2. At full Y, over the left extrusion, the Omron to the extrusion top, minus 10, is G.
3. At `Z1`, jog to the plate edge; `position_max` minus the `M114` Y is O. Then send `G0 Z30`.

**Check:** G is within 0.3 mm of H plus d, and d, G, O and that edge Y are written down.

**Helper:** Reads each caliper value and the M114 Y aloud and writes them down.

`G32` homes, levels the gantry and homes Z again, as `PRINT_START` does before every print, so d and G are read on a levelled gantry rather than one that sank at the last shutdown.

Source: [Klipper docs § probe](https://www.klipper3d.org/Config_Reference.html#probe) · [Klipper docs § M114](https://www.klipper3d.org/G-Codes.html#g-code-commands) · [Printables 796563 — Y overtravel note](https://www.printables.com/model/796563)

---

### Step 13.47 — Decide what to print, or stop

(no image — see text)

**What you're looking at:** The calculator checks the layout numbers, and the generator works the heights out from yours: how far to lower the wiper seat, how much to trim the bucket, and whether the sheet-stop screws fit. It can also say no-go.

**Parts:**

- tool: the laptop with this repo and its `venv-cq` Python

**Do:**

1. Fill in the calculator below. A failing row stops here or drops the stop bracket.
2. Run the generator with your five numbers and keep its printout.
3. With a hand under the gantry, shut the Voron down as at 13.43.

```
venv-cq/bin/python slicer/addons/scrubber-796563/remix.py --H 20.05 --w 3.85 --d 0.6 --G 20.65 --O 4.5
```

```gate-calc
id: scrubber-decide
title: Scrubber add-on — does it fit, and which parts
inputs:
  - key: edge
    label: Plate rear edge straight outboard of the left bed extrusion
    kind: yesno
    no: The brush would sit in a notch the nozzle cannot reach past. Leave the add-on off.
    why: The brush's front edge sits on the plate's rear edge, and the nozzle reaches only a few millimetres past it.
  - key: left
    label: Bare top on the left bed extrusion behind the plate (mm)
    min: 39
    low: The brush bracket does not fit. Re-dress what is in the way, or leave the add-on off.
    why: The brush bracket is 38.25 mm long and butts the plate edge.
  - key: right
    label: Bare top on the right bed extrusion behind the plate (mm)
    min: 39
    low: Leave the stop bracket and its screw off. The brush bracket still works.
    why: The stop bracket is 38.25 mm long, the same as the brush bracket.
  - key: collar
    label: Probe collar and body clear of the right extrusion's top edge
    kind: yesno
    no: Leave the stop bracket off. It would touch the collar, and a pin that cannot move freely drifts Z zero.
    why: The stop bracket overhangs the extrusion's inner face by 0.23 mm, right beside the nozzle-probe collar.
  - key: h
    label: "H: flex-plate top above the bed-extrusion top (mm)"
    max: 21.0
    high: The sheet-stop heads would sit below the flex plate. Fit the brackets but leave both upright screws out.
    why: The stop heads stand 20.47 mm above the extrusion top, and the flex plate's edge has to meet them.
  - key: w
    label: "w: wiper height, base underside to bristle tips (mm)"
    nominal: 3.95
    tol: 0.2
    low: Not an A1 wiper. Get the A1/A2L part before printing anything.
    high: Not an A1 wiper. Get the A1/A2L part before printing anything.
    why: The seat is the A1 wiper's 37 × 8 mm footprint; official ones measure 3.85 mm, clones about 4.0.
  - key: d
    label: "d: Omron face above the nozzle tip (mm)"
    min: 0.3
    low: The Omron sits too low for printing near anything. Correct its height in the What-if table, then measure again.
    why: The generator needs d for the scrub, when the Omron passes over the bucket walls.
  - key: g
    label: "G: Omron face above the left extrusion top at Z0 (mm)"
    min: 20.6
    low: Below 20.6 the generator leaves the sheet-stop screws out; below 19.75 it says no-go. Run it to see which.
    why: While the rear rows print, the Omron must clear the stop heads at 20.47 mm and the wiper top.
  - key: o
    label: "O: nozzle reach past the plate's rear edge (mm)"
    min: 3.5
    low: The nozzle cannot reach the brush. Leave the add-on off.
    why: The scrub starts 1.5 mm behind the edge and needs room for at least a 0.75 mm circle.
pass: Layout passes. Run the generator and print only the files it writes.
derive:
  expr: 17.87 + w - g
  label: Wiper-seat lowering before rounding, mm (0 or less is the stock seat)
  digits: 2
```

**Check:** The generator printed L, T and a sheet-stop line and wrote three files to `measured/`, or printed NO-GO and wrote nothing.

**Helper:** Reads each number off the record card while the adult types it in.

NO-GO means the add-on stays off and every step below is skipped. The files committed beside the generator are only its default for the expected numbers: print the set it writes for yours.

Source: `slicer/addons/scrubber-796563/README.md` and `remix.py` · [Printables 796563 — STEP files and height notes](https://www.printables.com/model/796563)

**You can now:** turn a set of measurements into a fit-or-no-fit decision, and accept a no when the numbers give one.

Pause: ~35 min since the last pause — H, w, d, G and O measured and written down, the decision made, the chosen files in `measured/` or NO-GO recorded, and the Voron shut down as at Step 13.43. Nothing printed yet.

---

### Step 13.48 — Print the chosen parts on the Core One+

(no image — see text)

**Lesson 12 — Print to the decision.** This session teaches you to keep the link between a measurement and a part: the file names carry the values chosen for your machine, so you check what is on the bed against the printout before the print starts. Checking names now costs less than finding the wrong part at the caliper afterwards.

**What you're looking at:** The parts print as one job on the Core One+, outside the plate run. The bracket and bucket file names carry the L and T the generator chose, so what lands on the bed matches your machine.

**Parts:**

- consumable: Galaxy Black ASA, about 40 g
- tool: the Core One+ with the satin sheet

**Do:**

1. In PrusaSlicer 2.9.8, load the files from `measured/` with `voron-coreone-asa.ini`, as oriented, no supports.
2. Leave the stop bracket out if the calculator said so.
3. Print on the satin sheet. Once the parts are cool, bag them in bin `13-scrubber`.

**Check:** The bed holds exactly the files the printout named, and the slice comes to about 2.5 h and 40 g.

**Helper:** Checks each file name on the bed against the printout and ticks it.

⚠ ASA: set Chamber Filtration to Adv. Filtration before starting, as for every ASA plate.

Source: [`print/README.md` § Add-on prints](print/README.md#add-on-prints-outside-the-plates) · [Printables 796563 — print settings](https://www.printables.com/model/796563)

**You can now:** match every part on a print bed to the measurement that chose it.

Pause: ~15 min since the last pause — the add-on print is running on the Core One+, about 2.5 h. Leave the parts on the sheet until it has cooled.

---

### Step 13.49 — Inspect the prints, then fit the magnets and the wiper

(no image — see text)

**Lesson 13 — Inspect, then fit.** Check a printed part against its expected numbers before it goes on the machine, then fit it without disturbing what is around it. The stop bracket sits beside the nozzle probe, and a probe pin that cannot move freely makes Z zero drift.

**What you're looking at:** Two caliper readings prove the parts match the decision before anything goes on the machine. The bucket hangs under the bracket on four magnets, so it lifts off for emptying.

**Parts:**

- 6×3 mm neodymium magnet ×4
- brush bracket, mirrored ×1 — from bin 13-scrubber
- purge bucket, mirrored ×1 — from bin 13-scrubber
- Bambu A1 heatbed nozzle wiper ×1 — from bin 13-scrubber, bought at Ch 00
- consumable: super glue
- tool: digital caliper

**Do:**

1. Press two magnets into the bracket's underside, then the bucket's two, each attracting the one above it.
2. Press the wiper into its seat, bristles up.
3. Caliper from the bracket base to the bristle tips, then the bucket's height.

**Check:** Both readings are within 0.2 mm of the printout's inspect line, the bucket hangs square, and the magnets sit flush.

**Helper:** Tests each magnet pair and hands them over the right way up.

A reading more than 0.2 mm off means the wrong file or a bad print: reprint before anything goes on the machine. The pockets are drawn for ASA shrinkage, so the magnets press in; any that falls out gets a drop of super glue.

Source: [Printables 796563 — BOM](https://www.printables.com/model/796563) · `slicer/addons/scrubber-796563/remix.py`

---

### Step 13.50 — Bolt both brackets to the bed extrusions

(no image — see text)

**What you're looking at:** The brackets sit on the bed extrusions just behind the plate, faces against its rear edge. The brush bracket goes on the left, away from the nozzle-probe pin; one upright M3×8 per bracket is a sheet stop, a head the flex plate stops against.

**Parts:**

- reused: the brush bracket with its bucket
- stop bracket ×1 — from bin 13-scrubber
- M3 roll-in T-nut ×4
- M3×8 SHCS ×6
- tool: 2.5 mm hex key

**Do:**

1. Power on, send `SET_IDLE_TIMEOUT TIMEOUT=7200`, `G28` and `G0 X175 Y60 Z150`. Roll two T-nuts into each bracket's extrusion slot behind the plate.
2. Fasten each bracket with two M3×8, its face on the plate edge, snug. Skip the stop bracket if 13.47 dropped it.
3. Fit the upright M3×8s unless the printout said no.

**Check:** Each fitted bracket sits flat, face on the plate edge, and the flex plate stops on any stop heads fitted.

**Helper:** Holds each bracket against the plate edge while the adult tightens it.

⚠ If the right bracket touches the probe collar or body after all, take it off. A pin that cannot move freely drifts Z zero.

The Parts list is the full fit; without the stop bracket, two fewer T-nuts and three fewer screws. The page lists the stop screws with no length and no T-nuts: M3×8 and the roll-in T-nuts are this remix's choice (verify on bench).

Source: [Printables 796563 — BOM](https://www.printables.com/model/796563) · [LDO wiring guide § Assembling the nozzle probe](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#assembling-the-nozzle-probe)

**You can now:** check a printed part with a caliper before fitting it, and fit a bracket clear of the parts that set the machine's zero.

Pause: ~25 min since the last pause — the add-on is fastened on, the bucket hangs on its magnets, and Klipper does not know about it yet. Do not run any scrub command before Step 13.52.

---

### Step 13.51 — Read the brush coordinates off the machine

(no image — see text)

**Lesson 14 — Numbers read off the machine.** Give a macro positions measured on this machine, never presets, and prove its path cold before it ever runs hot. The macros refuse to run until your numbers are in, and the dry run passes only if nothing touches except the nozzle on silicone.

**What you're looking at:** The macros work from numbers read off this machine, never presets: the X of both bristle edges, the plate-edge Y from the reach measurement, and the height of the bristle tops.

**Parts:**

- reused: the fitted scrubber
- tool: a sheet of printer paper

**Do:**

1. With `M112` ready, send `G32`, nozzle cold. Jog over the brush at `Z5` and read the `M114` X at its left and right bristle edges.
2. Lower over the bristles until the paper drags. That Z minus 0.5 is `z_scrub`.

**Check:** The two X values are about 35 mm apart, and `z_scrub` is within 0.3 mm of the printout's expected value.

**Helper:** Reads each M114 value aloud and writes it on the record card.

⚠ Below Z1, keep the nozzle over the brush. Over the plate's rear edge it digs into the flex plate.

`G32` levels the gantry first, as `PRINT_START` does before it scrubs. `brush_x_min` must be at least 10: the park moves 10 mm further left, over the bucket, and X cannot go below 0. Under 10, `NOZZLE_CLEAN` stops with `Move out of range` (verify on bench).

Source: [Printables 796563 — macro reference point](https://www.printables.com/model/796563) · [Klipper docs § M114](https://www.klipper3d.org/G-Codes.html#g-code-commands)

---

### Step 13.52 — Add the scrubber macros

(no image — see text)

**What you're looking at:** `[gcode_arcs]` lets Klipper run the small G2/G3 circles of the scrub. `_SCRUB` holds your numbers; `NOZZLE_PARK_BUCKET` and `NOZZLE_CLEAN` read them and refuse to run while any is still a placeholder.

**Parts:** none.

**Do:**

1. Paste the block below under `[gcode_macro PRINT_END]`.
2. Replace the four placeholder values with the numbers you wrote down.
3. Send `G0 Z30`, put a hand under the gantry, then press **SAVE & RESTART**.
4. With `M112` ready, send `G28`, then `NOZZLE_PARK_BUCKET`.

```ini
#####################################################################
#   Nozzle scrubber  — ADDED at Ch 13 (add-on). Geometry and macro logic
#   adapted from jinetix, "Voron 2.4 Silicone Nozzle Scrubber w/ Sheet
#   Stops", Printables 796563, macro revision 2025-12-22, CC BY-NC-SA 4.0.
#   Changes: one variable block instead of two copies; bucket on the LEFT
#   (mirrored fit); the circle radius and centre are clamped to this
#   machine's Y overtravel; XY moves happen at park height and Z drops only
#   over the bucket (the author's Z-then-XY order drags the nozzle at scrub
#   height); refuses to run until the values are measured.
#####################################################################

[gcode_arcs]
resolution: 0.1

[gcode_macro _SCRUB]
description: Scrubber geometry. Values only; read by NOZZLE_PARK_BUCKET and NOZZLE_CLEAN.
##  Every value marked (verify on bench) is measured on YOUR machine.
##  The placeholders below make both macros refuse to run.
variable_brush_x_min: -1.0     # (verify on bench) X, nozzle over the OUTBOARD (left) bristle edge
variable_brush_x_max: -1.0     # (verify on bench) X, nozzle over the INBOARD (right) bristle edge
variable_edge_y: -1.0          # (verify on bench) Y, nozzle tip exactly over the plate's rear edge
variable_z_scrub: 99.0         # (verify on bench) Z of the bristle tops minus 0.5
variable_bucket_offset: 10.0   # park this far outboard of brush_x_min, over the bucket
variable_park_z: 5.0
variable_circle_r: 2.0         # largest scrub circle; shrunk to fit the Y overtravel
variable_passes: 5
variable_circles: 2
variable_flicks: 5
variable_flick_depth: 3.0
variable_travel_speed: 9000
variable_flick_speed: 9000
variable_scrub_speed: 3000
variable_z_speed: 1500
gcode:
    {action_respond_info("_SCRUB only holds the scrubber's measured values")}

[gcode_macro NOZZLE_PARK_BUCKET]
description: Lift, then park the nozzle over the purge bucket.
gcode:
    {% set s = printer["gcode_macro _SCRUB"] %}
    {% if s.brush_x_min < 0 or s.brush_x_max <= s.brush_x_min or s.edge_y < 0 or s.z_scrub > 10 %}
      {action_raise_error("Scrubber not measured yet: fill in [gcode_macro _SCRUB]")}
    {% endif %}
    {% if printer.toolhead.homed_axes != "xyz" %}
      {action_raise_error("Scrubber: home all three axes first")}
    {% endif %}
    {% set ymax = printer.toolhead.axis_maximum.y - 0.5 %}
    {% set ylo = s.edge_y + 1.5 %}
    {% set r = [s.circle_r, (ymax - ylo) / 2.0]|min %}
    {% set cy = ylo + r %}
    G90
    G1 Z{[printer.toolhead.position.z, s.park_z]|max} F{s.z_speed}
    G1 X{s.brush_x_min - s.bucket_offset} Y{cy} F{s.travel_speed}
    G1 Z{s.park_z} F{s.z_speed}

[gcode_macro NOZZLE_CLEAN]
description: Flick ooze into the bucket, then scrub the nozzle on the silicone brush.
gcode:
    {% set s = printer["gcode_macro _SCRUB"] %}
    {% set ymax = printer.toolhead.axis_maximum.y - 0.5 %}
    {% set ylo = s.edge_y + 1.5 %}
    {% set r = [s.circle_r, (ymax - ylo) / 2.0]|min %}
    {% if r < 0.75 %}
      {action_raise_error("Scrubber: Y overtravel past the plate is too short for the brush")}
    {% endif %}
    {% set cy = ylo + r %}
    {% set bucket_x = s.brush_x_min - s.bucket_offset %}
    {% set flick_x = s.brush_x_min + s.flick_depth %}
    {% set x0 = s.brush_x_min + 0.5 %}
    {% set x1 = s.brush_x_max - 2 * r - 0.5 %}
    {% set dx = (x1 - x0) / (s.passes - 1) if s.passes > 1 else 0 %}
    NOZZLE_PARK_BUCKET
    G90
    G1 Z{s.z_scrub} F{s.z_speed}                ; down over the bucket, never over the brush
    {% for i in range(s.flicks) %}
      G1 X{flick_x} F{s.flick_speed}            ; into the outboard bristles
      G4 P20
      G1 X{bucket_x} F{s.flick_speed * 1.5}     ; snap back: the string drops in the bucket
    {% endfor %}
    {% for i in range(s.passes) %}
      {% set x = x0 + i * dx %}
      G1 X{x} Y{cy} F{s.travel_speed}
      {% for j in range(s.circles) %}
        {% if (i + j) % 2 == 1 %}
          G3 X{x} Y{cy} I{r} J0 F{s.scrub_speed}
        {% else %}
          G2 X{x} Y{cy} I{r} J0 F{s.scrub_speed}
        {% endif %}
      {% endfor %}
    {% endfor %}
    G1 Z{s.park_z} F{s.z_speed}                 ; lift straight up off the brush
```

**Check:** Klipper restarts without an error, and after `G28`, `NOZZLE_PARK_BUCKET` parks the nozzle over the bucket at Z5.

The macro sizes its scrub circles to fit your reach past the plate, from 2 mm radius down to 0.75 mm.

Source: [Printables 796563 — macros, revision 2025-12-22](https://www.printables.com/model/796563) · [Klipper docs § gcode_arcs](https://www.klipper3d.org/Config_Reference.html#gcode_arcs) · [Klipper docs § Command templates](https://www.klipper3d.org/Command_Templates.html)

---

### Step 13.53 — Dry-run the scrub cold

(no image — see text)

**What you're looking at:** A cold run shows the whole path before anything is hot: five flicks from the bucket into the brush edge, five rows of small circles on the bristles, then a straight lift. The Omron trails behind, over the bucket.

**Parts:** none.

**Do:**

1. With `M112` ready, send `G32`, then `NOZZLE_CLEAN`.
2. Watch the nozzle stay on the bristles and the Omron pass over the bucket without touching.

**Check:** Nothing touches except nozzle on silicone, the bucket stays hung, and the run ends at Z5.

**Helper:** Watches the Omron from the side and calls out if it touches anything.

⚠ If the Omron touches the bucket, send `M112`, measure d and G again and re-run the generator from the decision step. Fit nothing it did not choose.

Source: [Printables 796563 — macro behaviour](https://www.printables.com/model/796563)

---

### Step 13.54 — Scrub inside `PRINT_START`, then shut down

(no image — see text)

**What you're looking at:** The scrub runs after QGL, at the QGL temperature, between a provisional Z home and the one that counts. The nozzle probe measures the real tip, so a clean tip gives a true Z zero.

**Parts:** none.

**Do:**

1. In `PRINT_START`, insert the three lines below after `QUAD_GANTRY_LEVEL`, above the existing `G28 Z`.
2. Send `G0 Z30`, put a hand under the gantry, then **SAVE & RESTART**.
3. Print one small part and watch the scrub, then commit and shut down as before.

```ini
    G28 Z    ; provisional, tip not clean yet
    NOZZLE_PARK_BUCKET
    NOZZLE_CLEAN
```

**Check:** The tip leaves the brush clean, the string lands in the bucket, and the first layer matches the cube's.

⚠ The nozzle is at 150 °C during the scrub. Keep hands off the toolhead, and empty the bucket only cold, lifting it off its magnets.

Source: [Printables 796563 — macro placement](https://www.printables.com/model/796563) · [Ch 12 Step 12.36](12-software.md#step-1236-replace-print_start-with-a-skeleton-that-waits-on-the-chamber)

**You can now:** measure the positions a macro needs on the machine itself, and prove a new motion path with a cold dry run before it runs in a print.

Pause: ~30 min since the last pause — the scrubber runs inside `PRINT_START`, the config is committed and copied off the Pi, and the machine is shut down. Ready for Checkpoint 13, then Ch 11 Part B.

---

## What if — first-start failures and what they actually mean

| Symptom | Most likely cause | Fix |
|---|---|---|
| A temperature climbs with nothing commanded | Heater energised through a wiring fault | Cut power at the switch. Back to Ch 10: do not "just watch it" |
| Thermistor reads a wild or jumping value | Crimp, or a PH2.0 housing half-seated / in the wrong header | Re-seat, check continuity. Rev D+: uses **PH2.0**, not the guide's XH2.5 |
| Hotend heats when you command the bed (or vice versa) | Thermistor pair or heater pair swapped | Unplug and meter 0 V for ten seconds as at [11.67](11-skirts-panels-door.md#step-1167-shut-down-unplug-and-prove-it-dead), then swap at the board |
| Bed does not heat at 13.8, SSR LED **on** | Fault on the mains side of the SSR | Finish 13.8's shut-down: nothing is touched before the meter holds 0 V. Then LOAD 1 / LOAD 2 and the bed L/N, as mains work for the person named at [00a.1](00a-mains-safety.md#step-00a1-decide-who-is-doing-the-mains-work) |
| Bed does not heat at 13.8, SSR LED **off** | Control polarity reversed | Finish 13.8's shut-down to 0 V first, then Leviathan **+** → SSR **INPUT 3**, **−** → INPUT 4 |
| A fan never starts | Wrong port, wrong voltage jumper, or the keyed 2×5 (10-pin) toolhead header seated backwards | Check the port against the config; Rev D+: header is keyed: if it will not drop in, it is backwards. BLDC fans do not spin backwards on reversed polarity, they do nothing or burn out |
| **The wrong toolhead fan answers**: the top (5015) fan follows the hotend, the bottom (4010) fan follows `M106` | Fan adapter HEF/PCF assignment is the reverse of the config (the Ch 08 Step 08.46 source conflict) | Swap `pin: nhk:PD0` and `pin: nhk:PA15` between `[heater_fan hotend_fan]` and `[fan]`, `RESTART`, re-run 13.9–13.10. Do not re-plug or re-crimp |
| `STEPPER_BUZZ` moves nothing | `enable_pin`/`step_pin`, or no driver power | Check the pins; check the HV/24 V rail |
| `STEPPER_BUZZ` buzzes without travelling 1 mm | Stepper coil pairs transposed in the connector | Unplug and meter 0 V for ten seconds as at [11.67](11-skirts-panels-door.md#step-1167-shut-down-unplug-and-prove-it-dead), then re-pin the connector so each coil is a pair |
| **A motor moves the wrong way** | `dir_pin` polarity | Add or remove `!` on that stepper's `dir_pin`, `RESTART`, re-buzz |
| The wrong motor answers | Motors in the wrong ports | Unplug and meter 0 V for ten seconds as at [11.67](11-skirts-panels-door.md#step-1167-shut-down-unplug-and-prove-it-dead), move the connector, power on as at [13.9](#step-139-hotend-fan-stealthburner-bottom-fan). Never hot-swap a stepper |
| `G28 X` sends the gantry *down* first | Z stepper directions reversed | Fix Z `dir_pin`s before touching A/B |
| X and Y both move, but the toolhead goes diagonally / the wrong axis | A and B swapped, or one inverted | Read the V2 configuration chart; upper block → invert a `dir_pin`; lower (orange) block → physically swap A and B |
| An endstop reads `TRIGGERED` untouched | Wiring, not polarity | Stock Voron endstops are normally closed to ground, so a needed `!` usually means a wiring fault. Fix the wiring |
| Endstop unreachable by the toolhead | Rubber rail stopper still on the rail, or racked gantry | Remove stoppers; then Ch 06b |
| `G28` → `Move out of range: -10.000 -10.000 …` | `[safe_z_home] home_xy_position` still the `-10,-10` placeholder | Step 13.26 |
| Homing overshoots into the frame, or stops short | The wrong build-size pair is uncommented (there is no default: with all three commented Klipper does not start) | Step 13.5: the Moonraker query must show `350.0, 350.0, 330.0` |
| A `G28 X` or `G28 Y` stalls the Z motors against the frame, or drops the nozzle onto the bed | Gantry parked at its top stop (or a reversed Z `dir_pin`): every homing move before Z is homed lifts 10 mm from wherever the gantry is | Step 13.17's first Do line: two people, a hand under each end of the gantry, release the motors as it says, lower it evenly to a third of its travel; Step 13.16 for the `dir_pin` |
| `QUERY_PROBE` stuck `open` or stuck `TRIGGERED` (metal near the face changes nothing) | Ground/signal/24 V, wrong `[probe] pin`, or the probe plugged into the Leviathan's `Z-PROBE` header | A wiring fault: check all three wires and the pin name. Do not add `!`: it only flips the reading, and a stuck probe stays stuck. Do not home Z until both states read |
| `QUERY_PROBE` changes with metal but reads backwards (`TRIGGERED` far, `open` near) | The signal sense is inverted | `pin: !nhk:PC15`, then repeat Step 13.21 |
| **Probe triggers too early** (nozzle still several mm up at trigger, or the probe grazes the plate) | Probe mounted too low in the retainer bracket | Raise it in the bracket. It must clear the plate and any clips at every mesh point |
| **Probe triggers too late** (nozzle nearly touching at trigger) | Probe mounted too high in the retainer bracket, or fibreglass tape on the sensing face | Lower the probe in the bracket so it triggers with the nozzle ~2 mm above the plate; strip tape from the **back and bottom**: front and sides only |
| `PROBE_ACCURACY` σ high but stable | Probe mount, cable strain, or `[probe] speed` too fast | Check the bracket is tight; try a lower `speed` |
| `PROBE_ACCURACY` values trending one way | Thermal, or mechanical: Z pulley grub screws, uneven Z belts | Soak longer; then check all four Z belts and the pulley set screws |
| `Probe samples exceed samples_tolerance` | Same causes; `samples_tolerance: 0.006` is tight by design | Fix the cause, do not widen the tolerance |
| Bed and hotend switched themselves off mid-soak, motors released (gantry may have dropped) | `[idle_timeout] timeout: 1800` in the LDO config: 30 min without a move runs `TURN_OFF_HEATERS` + `M84`; not a fault | `SET_IDLE_TIMEOUT TIMEOUT=7200` before every soak (Steps 13.31, 13.35, Ch 14 Step 14.8; 99999 for Ch 14's long soak at Step 14.3); re-heat, `G28`, repeat the soak |
| **QGL does not converge**: `Probed points range` stalls well above the tolerance (if it grows, see the `Retries aborting` row first) | **Gantry racking** | Step 13.34 → Ch 06b (cold squaring, provisional A/B tension), then Step 13.35 re-QGL |
| A move will not stop when you send `RESTART` | `RESTART` queues behind the running move; only a line that is exactly `M112` goes round it, because Mainsail sends that as its emergency-stop call | Send `M112` alone on the line (or Mainsail's red Emergency Stop), then `FIRMWARE_RESTART` |
| QGL: `Retries aborting: Probed points range is increasing. Possibly Z motor numbering is wrong` | Z motors on the wrong drivers | Recheck the Z map: Z0 front-left → `STEPPER-0`, Z1 rear-left → `-1`, Z2 rear-right → `-2`, Z3 front-right → `-3` |
| QGL: `Aborting quad_gantry_level required adjustment … is greater than max_adjust` | Gantry too far out of level to correct in software | `M84` with a hand under each end of the gantry (it sinks when the Z motors release), level it slowly by hand against the frame, `G28`, retry |
| QGL "out of bounds" / cannot reach the probe point | Gantry far from level, or wrong `gantry_corners` | `FIRMWARE_RESTART` with a hand under each end of the gantry (it sinks when the Z motors release), level it slowly by hand against the frame, `G28`, retry; confirm the 350 corners `-60,-10 / 410,420` |
| `Unknown command:"BED_MESH_CLEAR"` at the end of a print | No `[bed_mesh]` section | Step 13.38. It is a warning, not a failure, but you have no mesh |
| First layer is right at the front and wrong at the back (or similar) | Meshed before QGL, or mesh taken cold | Re-run: `G28` → `QUAD_GANTRY_LEVEL` → `G28` → `BED_MESH_CALIBRATE`, hot |

---

## Checkpoint 13

**Built:** a machine that homes, levels and has printed its first cube

Tick every line before you start Ch 14.

- [ ] Checkpoint 10, with LDO's Checkpoint #1 in it, was passed before this chapter began, with a multimeter, unplugged.
- [ ] `STATUS` returns `Klipper state: Ready`, and both MCUs are present: `stm32f446xx` (or `stm32h743xx` on a V1.3 board) and `stm32g0b1xx`.
- [ ] `grep -c gpio ~/printer_data/config/printer.cfg` returns 0, so this is the `-sbv2` config.
- [ ] `M112` tested once (Step 13.22) and typed-and-unsent, alone on the line, before every first move; everyone in the room knows it is the stop and `RESTART` is not.
- [ ] Extruder, bed and chamber (three sensors) all read room temperature at rest, and none of them creeps upward untouched.
- [ ] Both heaters heat on command and switch off at **Off**; the toolboard HE0 LED follows the hotend, at 13.8 the SSR LED, watched eyes-only, followed the bed on and off, and the meter held 0 V before the bottom door closed.
- [ ] All four fan outputs checked and on the right fan: hotend (SB bottom), part cooling (SB top), bay PCB fan pair, Nevermore filter fan; plus the chamber LEDs and all three Stealthburner LEDs.
- [ ] All seven motors pass `STEPPER_BUZZ`: correct motor, clean motion, and correct direction for the four Z motors (A/B at 13.22–13.23, extruder at 13.40).
- [ ] `QUERY_ENDSTOPS` reads `stepper_x:open stepper_y:open stepper_z:open` at rest and each endstop triggers alone; the nozzle probe shaft springs back freely.
- [ ] `QUERY_PROBE` switches between `open` and `TRIGGERED` with metal and fires with the nozzle still clear of the plate (13.28), and the probe's fibreglass tape is on the front and sides only.
- [ ] `G28` completes on all three axes; 0,0 lands within 5 mm of the front-left corner of the plate with no skipping.
- [ ] `[safe_z_home] home_xy_position` holds your measured Z-endstop position, not `-10,-10`.
- [ ] Bed and hotend PID tuned and `SAVE_CONFIG`-ed; `PROBE_ACCURACY` hot shows σ < 0.003 mm with no trend, and you wrote down the soak time.
- [ ] Ch 06b cold gantry squaring done (Checkpoint 06b ticked), A/B belts back at its provisional tension, and QGL re-run and converged afterwards. Final tension is Ch 14 Steps 14.4–14.6, not here.
- [ ] `Z_ENDSTOP_CALIBRATE` done hot at the paper-drag height (no extra step down) and saved; bed mesh taken hot **after** QGL and saved.
- [ ] Filament loaded, extruder direction confirmed, `rotation_distance` measured here (Step 13.40) and written into `[extruder]`.
- [ ] PrusaSlicer has a `Voron 2.4 350` printer preset (350×350, Klipper flavour, limits for time estimate only, plain `.gcode`, `PRINT_START … FILAMENT=`/`PRINT_END`, physical printer test OK), and the Voron cube printed from it; first-layer squish saved with `Z_OFFSET_APPLY_ENDSTOP` + `SAVE_CONFIG` **after** the print ended, and the cube kept for Ch 14's measurement.
- [ ] `~/printer_data/config` committed at each point the steps name (13.26, 13.39, 13.40, 13.43) and copied off the Pi.
- [ ] Part L, if fitted: H, w, d, G and O written down and the Step 13.47 decision kept (L, T, sheet stops, or NO-GO); only the files it wrote were printed, both inspection readings within 0.2 mm; the cold dry-run touched nothing but silicone; `NOZZLE_CLEAN` runs in `PRINT_START` before the final `G28 Z`.

**Next:** [Ch 11 Part B, Step 11.52](11-skirts-panels-door.md#step-1152-foam-tape-the-back-panel): back, side and top panels and the door; then Ch 14.

---

## Common mistakes

- **Running QGL before PID, or cold.** A drifting probe gives a QGL that reports success and leaves the gantry out of level, and you then chase it through first-layer tuning for a week. PID first, soak to temperature, and gate on `PROBE_ACCURACY` σ < 0.003 mm. (survey §3.3, §4.4 #16)
- **Setting the Z offset and the bed mesh before squaring the gantry.** Ch 06b fully releases A/B tension and drops the Z joints, so everything measured before it is useless. Square first, re-tension, re-QGL, *then* Z=0 and mesh.
- **Adding a `!` to an endstop pin to make a `TRIGGERED` reading go away.** Every stock Voron endstop is normally closed to ground. If it needs inverting, you almost certainly have a wiring fault that will fail now and then later.
- **Moving a stepper connector with the power on.** Back-EMF from a spinning or hot-swapped motor kills drivers, and you will not find out until the next homing move. For every connector change, unplug and hold the meter at 0 V for ten seconds, as at [11.67](11-skirts-panels-door.md#step-1167-shut-down-unplug-and-prove-it-dead). (survey §4.4 #10)
- **Using `RESTART` as an emergency stop.** It waits its turn behind the move you are trying to stop. `M112` typed alone on the line (or the red button) is sent as Mainsail's emergency-stop call and goes round the queue; `M112 ; stop`, or `M112` after another command on the line, is just a queued command. `FIRMWARE_RESTART` afterwards.
- **"Correcting" the paper test for temperature.** The paper test leaves the nozzle one paper-thickness (~0.1 mm) high by design, hot or cold; Step 13.42's babystepping closes that gap on the real first layer. An extra `TESTZ Z=-0.1` puts Z=0 on the PEI and makes 13.37's check fail by construction.
- **`SAVE_CONFIG` during the first print.** It restarts Klipper and kills the print at layer one. Babystep, note the total, let the cube finish, then `Z_OFFSET_APPLY_ENDSTOP` + `SAVE_CONFIG`.
- **Trusting babystepping.** The Z Offset slider is lost on restart unless you save it with `Z_OFFSET_APPLY_ENDSTOP` followed by `SAVE_CONFIG`.

---

## Next

[**Ch 11 Part B**](11-skirts-panels-door.md): back, side and top panels and the Clicky-Clack door. Then [**Ch 14, Calibration and tuning**](14-calibration.md): final belt tension, the closed-chamber soak and the hot Z-joint lock; then caliper the cube against the Prusa-printed reference; then input shaper → pressure advance → extrusion multiplier → first-layer squish, in that order, and only now that a cube has printed.
