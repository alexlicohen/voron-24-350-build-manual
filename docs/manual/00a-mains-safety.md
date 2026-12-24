# Chapter 00a — Mains safety: read before Chapter 09

<!-- style: plain -->

This chapter settles everything you must decide, buy and agree *before* the electronics bay exists: who is allowed to do the mains work (the wiring that carries wall voltage), who is allowed in the room, what meter you need, where the protective earth runs in this machine, and what to do when it goes wrong. Nothing is built here. The point is that Ch 09 and Ch 10 never stop to ask a question that should already have an answer.

**What you're building in this chapter:** No hardware. You come out with four decisions and one purchase, each of which has to exist before a part goes in. **A named person** for the mains connections, and a written rule about who is in the room while they are made. **A multimeter with a category rating**, proved on a live outlet, because Ch 10's Checkpoint #1 rests on meter checks of the unplugged machine, and a meter that has quietly died reads every one of them as safe. **An RCD/GFCI outlet with a labelled breaker**, so the circuit can be killed from outside the room. And **a mental map of the parts you will meet in Ch 09–10**: the combined AC inlet (socket, switch and fuse in one body), the WAGO lever blocks that fan mains out to three destinations, the Meanwell PSU that makes the machine's 24 V, the solid-state relay that switches mains to the bed heater, and the protective-earth chain that ties the frame, the plate and the PSU back to the wall socket's earth pin.

```mascot
pose: warn
caption: Mains can kill. Unplug at the wall and prove it dead before you touch anything.
```

**Time:** 0.75–1.0 h hands-on, first build: reading, one shopping decision and one outlet check. No kit part is fitted or wired; Lesson 2 takes out two to look at, the ferrule bag and the AC inlet.

**Sessions:** 2 × ~30 min

**Prerequisites:**

- **Ch 00 — Before you start**, at least through [Step 00.8](00-before-you-start.md#step-008-settle-the-tool-list-owned-vs-buy) (the tool table, where the multimeter is a "Buy if not owned" row) and [Step 00.30](00-before-you-start.md#step-0030-start-the-measurement-log) (the measurement log and your daughter's assigned jobs). This chapter turns both of those into rules.
- **Print batches: none.** Nothing here is printed, mounted or wired.
- Read this **before Ch 09**, not before Ch 10. Ch 09 already puts the inlet, the PSU and the SSR into the machine, so by the time you open Ch 10 the decisions below are already spent.

**Tools**

- Digital multimeter: [Step 00a.3](#step-00a3-buy-a-meter-that-is-rated-for-the-job) gives the minimum spec. It is the one tool in the build with a safety rating, not just a tolerance.
- The multimeter's own test leads, rated at or above the meter's category
- A known-live wall outlet you can reach (for the meter self-test)

**Consumables:** none.

**Read first**

- **Mains is the only hazard in this build that cannot be undone.** Its decisions (who wires it, which meter, which outlet) are made here, weeks before the wiring.
- **No step in this manual has a 13-year-old touching mains wiring.** [Step 00a.2](#step-00a2-write-the-who-is-in-the-room-rule-and-post-it-on-the-wall) names the stretches she is not in the room for, and what she does instead.
- **The meter is required, and it is not a formality.** Ch 10's Checkpoint #1 is meter checks on the unplugged machine, then one plug-in. It is part of Checkpoint 10, the hard gate before the bay closes.
- **LDO says mains wiring is for certified personnel.** If that is not you, Ch 10 Sections 1, 2 and 2b go to someone who is. Decide it now, not with the printer on its side.
- **Where this chapter and a step disagree, the step wins.** The disagreement is a bug: log it in the corrections table in [00-index.md](00-index.md).

<!-- reference -->

**Printed parts:** none. No print batch gates this chapter.

**Hardware**


| Fastener / part | Qty | Note |
|---|---|---|
| — nothing is consumed in this chapter — | 0 | every mains part waits in its box until [Ch 09](09-electronics-bay.md); 00a.8 and 00a.10 only look at the ferrules and the inlet's fuse |

**Notes behind "Read first"**

- **Mains is the only irreversible hazard in this build.** Every other safety fact in this manual is stated at the step that needs it. This one cannot be, because the decisions — who wires it, what meter, which outlet — are made weeks earlier. [src](https://docs.vorondesign.com/build/electrical/)
- **There is no step in this manual where a 13-year-old touches mains wiring.** [Step 00a.2](#step-00a2-write-the-who-is-in-the-room-rule-and-post-it-on-the-wall) names the exact stretches she is not present for, and what she does instead.
- **The meter is not optional and it is not a formality.** Ch 10's Checkpoint #1 is meter checks on an unplugged machine, then one plug-in. With the SSR and bed re-check and the dead meter sweep after it, it makes up Checkpoint 10, the hard gate before the bay closes (survey §5.2 W8).
- **LDO: *"Mains wiring should only be performed by certified personnel trained in local regulations and safety standards."*** If that is not you, Ch 10 Sections 1, 2 and 2b go to someone who is. Decide it now, not with the printer on its side and the WAGOs half-populated.
- **Nothing in this chapter overrides a step.** Where this chapter and a step disagree, the step wins and the disagreement is a bug — log it in the corrections table in [00-index.md](00-index.md).
- Mirrored images in this chapter are LDO Motors' (LDOVoron2 wiring guide, docs.ldomotors.com), used with attribution; see `assets/remote/00a-mains-safety/SOURCES.txt`. Each step keeps the original URL on its `Source:` line.

---

## Before the kit arrives

### Step 00a.1 — Decide who is doing the mains work

(no image — see text)

**Lesson 1 — Settle the mains decisions first.** This is the adult's session: reading, one shopping decision and one outlet check, with no kit part touched. It settles who makes the mains connections, who is in the room while they are made, which meter you trust to call a wire dead, and which outlet and breaker the printer lives on. Mains is the only hazard in this build that cannot be undone, so none of this is left for the bench.

**What you're looking at:** This step decides who makes the mains connections. Only a few parts carry wall voltage: the C14 inlet, the WAGO blocks, the PSU's AC terminal block, the solid-state relay and the bed heater's L and N leads. Everything else runs on 24 V.

**Parts:** none.

**Do:**

1. Read LDO's rule below, which asks for a certified person, and your local rules for mains connections in a dwelling.
2. If that person is not you, write it down today. You build the machine and mount every part, then hand over at [10.5](10-wiring.md#step-105-verify-the-pre-wired-inlet-before-you-trust-it).
3. Write one dated line in the build log naming who lands the mains conductors.

LDO's wiring guide opens with the rule: *"Mains wiring should only be performed by certified personnel trained in local regulations and safety standards."*

The one region that can kill you is **Ch 10 Sections 1, 2 and 2b, [10.1](10-wiring.md#step-101-empty-the-bay-and-set-the-end-state)–[10.23](10-wiring.md#step-1023-first-power-on-then-off-again) and [10.82](10-wiring.md#step-1082-earth-the-ssrs-din-rail)**: the C14 inlet, the three-way WAGO bus, the Meanwell LRS-200-24's AC terminal block, the two earth leads, the Omron SSR's LOAD pair, and the bed heater's L, N and PE leads. In page order that work ends at [10.21](10-wiring.md#step-1021-the-ssr-is-open-when-unpowered), the last step of Section 2b. The Voron community's standard advice is *"install the parts and then find a qualified electrician to do the connecting up."* Ch 10's own **Read first** says the same and names the same stopping line. Writing the decision down changes nothing else in the build order.

**Check:** The build log has one line naming who lands the mains conductors, dated before the kit ships.

Source: [LDO wiring guide, Rev D (opening note)](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d) · [Ch 10 — Read first](10-wiring.md) · [Voron forum — Mains Wiring Safety](https://forum.vorondesign.com/threads/mains-wiring-safety.1998/) · [Voron docs — Electrical Wiring](https://docs.vorondesign.com/build/electrical/)

---

### Step 00a.2 — Write the "who is in the room" rule and post it on the wall

(no image — see text)

**What you're looking at:** This step writes one rule for the two people building this printer. It names the steps where only one person is at the machine, and what the other does instead, so the rule is decided in daylight rather than at the bench.

**Parts:** none.

**Do:**

1. Write the rule below as a mains carve-out (an exception) to your daughter's measurement-log job.
2. Post it where you both see it.
3. Say it out loud once before Ch 09.

[Step 00.30](00-before-you-start.md#step-0030-start-the-measurement-log) gives her the measurement log, and that assignment has no carve-out for mains. The rule, in these words:

- She does not strip, land, tighten or unplug any conductor that is or has been connected to the wall.
- She is not in the room while the mains conductors are being worked on, or while the machine is plugged in with the bay open — **Ch 10 Sections 1, 2 and 2b ([10.1](10-wiring.md#step-101-empty-the-bay-and-set-the-end-state)–[10.23](10-wiring.md#step-1023-first-power-on-then-off-again) and [10.82](10-wiring.md#step-1082-earth-the-ssrs-din-rail))**: every mains lead, the whole of **Checkpoint #1 ([10.17](10-wiring.md#step-1017-de-energise-and-set-up)–[10.23](10-wiring.md#step-1023-first-power-on-then-off-again))** and the SSR and bed leads wired after it, up to [10.40](10-wiring.md#step-1040-tag-every-stepper-cable-before-you-plug-anything-in); the firmware gate at [12.11](12-software.md#step-1211-gate-power-the-bay-and-confirm-both-mcus-enumerate) through Checkpoint 12 with the recovery-only button presses at [12.15](12-software.md#step-1215-flash-the-leviathan-through-katapult) and [12.19](12-software.md#step-1219-fallback-flash-the-nitehawk-through-katapult), the shut-downs at [11.67](11-skirts-panels-door.md#step-1167-shut-down-unplug-and-prove-it-dead) and, for the exhaust fan, [14.30](14-calibration.md#step-1430-shut-down-unplug-and-prove-it-dead), and Ch 13's look-only window from [13.3](13-initial-startup.md#step-133-power-on-again-hand-on-the-switch) until [13.8](13-initial-startup.md#step-138-short-heat-test-bed-to-50-c-and-watch-the-ssr) has read 0 V. Those are adult-only.
- She is not beside the machine at any power-on — [10.23](10-wiring.md#step-1023-first-power-on-then-off-again), [12.11](12-software.md#step-1211-gate-power-the-bay-and-confirm-both-mcus-enumerate), [13.3](13-initial-startup.md#step-133-power-on-again-hand-on-the-switch), [13.9](13-initial-startup.md#step-139-hotend-fan-stealthburner-bottom-fan) and every later one. One adult, standing to the side, hand on the switch — nobody else within reach of the machine.
- What she *does* own on those days: the record, and only with the printer **unplugged**. In the Section 8 sweeps at [10.74](10-wiring.md#step-1074-24-v-rails)–[10.78](10-wiring.md#step-1078-ssr-polarity-and-isolation-one-last-time), once [10.73](10-wiring.md#step-1073-confirm-dead) has read 0 V and the cord is out of the room, you hold the probes and read each value aloud, and she records it in the log. She never holds a probe. Recording every row is a real job: it is how you catch a row you skipped.

**Check:** The rule is written, posted and read aloud, so neither of you has to reconstruct it at 22:00 with the printer on its side.

⚠ This rule is not about competence. It is about there being only one pair of hands near a live conductor, and about that pair belonging to the person who can also reach the breaker.

Source: [Ch 00 Step 00.30](00-before-you-start.md#step-0030-start-the-measurement-log) · [Ch 10 Sections 1–2b](10-wiring.md#section-1-mains-inlet-switch-psu-then-the-earth-leads) · [Ch 10 Section 8](10-wiring.md#section-8-pre-power-on-meter-sweep) · [Ch 12 Step 12.11](12-software.md#step-1211-gate-power-the-bay-and-confirm-both-mcus-enumerate) · [Ch 13 Step 13.3](13-initial-startup.md#step-133-power-on-again-hand-on-the-switch)

---

### Step 00a.3 — Buy a meter that is rated for the job

(no image — see text)

**What you're looking at:** This step picks the meter you will buy. A digital multimeter measures continuity, resistance, DC volts and AC volts. The **[CAT rating](16-glossary.md#c)** on its face says how large a surge it can survive where you use it, not what voltage it can display.

**Parts:** none.

**Do:**

1. Buy a meter with **CAT III 600 V** printed on its face. CAT III leaves margin if you ever probe at a panel.
2. Use leads rated at least the same category as the meter.

A meter's **CAT rating** says what size transient it can survive where you are using it, not what voltage it can display; a meter with no category rating, or the wrong one, can fail violently. Fluke's definitions: **CAT II** is *"Single-phase receptacle-connected loads such as appliances and portable tools"*; **CAT III** is *"3-phase distribution including single-phase commercial lighting and equipment in fixed locations such as switchgear and polyphase motors."* This printer is a receptacle-connected appliance, so CAT II is the category; CAT III is simply the common rating on decent meters. The table shows where this build uses each of the meter's four functions.

| Function | Why this build needs it | Used at |
|---|---|---|
| Continuity / beeper | every Checkpoint #1 measurement, and the SSR check after it | [10.17](10-wiring.md#step-1017-de-energise-and-set-up)–[10.21](10-wiring.md#step-1021-the-ssr-is-open-when-unpowered) |
| Resistance (Ω) | bed heater, thermistors, PE bonding, 24 V shorts | [10.13](10-wiring.md#step-1013-measure-the-bed-heater-before-you-connect-it), [10.74](10-wiring.md#step-1074-24-v-rails), [10.76](10-wiring.md#step-1076-thermistors-at-room-temperature), [10.77](10-wiring.md#step-1077-protective-earth-bonding) |
| DC volts | confirm dead — 0 V across the PSU's +V/−V, and across 1 L and 2 N at 10.10, held ten seconds, before the DC side is touched; never a live reading | [10.10](10-wiring.md#step-1010-read-the-ssr-terminal-numbers-before-you-wire-it), [10.24](10-wiring.md#step-1024-psu-leviathan-board-supply), [10.73](10-wiring.md#step-1073-confirm-dead) |
| AC volts, 600 V range | the meter self-test in [00a.4](#step-00a4-test-the-meter-before-you-trust-it-and-again-after), and one confirm-dead reading, 0 V across the unplugged PSU's **1 L** and **2 N**; never a live reading inside the machine | [10.10](10-wiring.md#step-1010-read-the-ssr-terminal-numbers-before-you-wire-it) |

Two details worth getting right. **Resistance range:** Ch 10's tool list asks for *"a 2 MΩ or 20 MΩ resistance range you can select by hand"*. [10.19](10-wiring.md#step-1019-l-n-and-pe-are-isolated-from-each-other), [10.21](10-wiring.md#step-1021-the-ssr-is-open-when-unpowered) and [10.78](10-wiring.md#step-1078-ssr-polarity-and-isolation-one-last-time) read L↔N on the 2 MΩ range as 100 kΩ or more, or `OL`, because the PSU input sits across L and N; [10.13](10-wiring.md#step-1013-measure-the-bed-heater-before-you-connect-it) wants the bed heater to read `OL` to earth *"on your meter's highest Ω range"*; and [10.76](10-wiring.md#step-1076-thermistors-at-room-temperature) reads thermistors up to 162 kΩ. A meter that only autoranges may not let you hold the 2 MΩ range. **Leads:** they carry their own CAT rating, and Fluke's rule is leads that match or exceed the meter's category: the pair is only as safe as its lower-rated half. Do not put unrated leads on a rated meter. [src](https://www.fluke.com/en-us/learn/blog/digital-multimeters/testing-your-test-leads)

**Check:** The meter is on the bench with a printed category rating, its leads are rated to at least that category, the battery is fresh and all four functions have been tried once.

Source: [Fluke — IEC category ratings](https://www.fluke.com/en-us/learn/blog/safety/iec-category-ratings-use-the-right-tools-for-the-job) · [Fluke — testing your test leads](https://www.fluke.com/en-us/learn/blog/digital-multimeters/testing-your-test-leads) · [Ch 00 Step 00.8](00-before-you-start.md#step-008-settle-the-tool-list-owned-vs-buy) · [Ch 10 — Tools](10-wiring.md)

---

### Step 00a.4 — Test the meter before you trust it, and again after

(no image — see text)

**What you're looking at:** This step proves the meter works, using its two test leads and a wall outlet you know is live. **[Live–dead–live](16-glossary.md#l)** means proving the meter works immediately before and immediately after the measurement that matters, because a dead meter reads no voltage on a live conductor.

**Parts:**

- tool: multimeter with its rated leads
- tool: a known-live wall outlet

**Do:**

1. Prove the meter **live–dead–live**, in the order below, before you trust any dead reading.
2. Short the probes together to check continuity, the leads and the battery.

A meter that has quietly died reads "no voltage" on a live conductor, which is the most dangerous reading in electrical work. A flat battery or a broken lead does it. Prove the meter on a known-live source, take your measurement, then prove it again on the same source: if it failed in between, you find out before you act on the reading. Do it in this order the first time you use the meter, and every time you are about to touch something you have declared dead:

1. **Live** — AC volts on a wall outlet you know is on. It should read your nominal mains voltage.
2. **Dead** — the measurement you actually care about.
3. **Live** — back to the same outlet. Same reading as step 1.

Then the bench self-tests you will use constantly: on continuity, short the two probes tip to tip — it must beep and read near 0 Ω; wiggle each lead at both ends while it beeps — a dropout is a broken lead. Confirm the battery symbol is not showing. If the meter has a fused current jack, check the fuse now rather than discovering it during a measurement.

**Check:** Live–dead–live is done once end to end, and the shorted probes beep and read near 0 Ω with no dropout when the leads are wiggled. No low-battery symbol shows.

⚠ [Step 10.17](10-wiring.md#step-1017-de-energise-and-set-up) opens Checkpoint #1 by shorting the probes for exactly this reason. That is the short version of this step; this is the long one, and it is the one to use before you conclude anything is dead.

Source: [NFPA 70E live–dead–live practice](https://www.70econsultants.com/live-dead-live-test-comprehensive-guide-rozel/) · [Ch 10 Step 10.17](10-wiring.md#step-1017-de-energise-and-set-up)

---

### Step 00a.5 — Put the printer on an RCD/GFCI outlet you can reach

(no image — see text)

**What you're looking at:** This step chooses the printer's outlet and the breaker that feeds it. An **[RCD](16-glossary.md#g)** (in a US house, a GFCI receptacle or GFCI breaker) compares the current on live with that on neutral and cuts the supply when they differ.

A residual-current device compares live and neutral current and cuts the supply when they differ, which is what happens when current is leaving through a person or through the frame. RepRap's safety page is blunt about it: *"If not compulsory in your country, a 20mA resident current device (RCD) shall be installed on your electrical installation."* In a US house that is a **GFCI receptacle or a GFCI breaker**, and the US Consumer Product Safety Commission says to test every GFCI at least once a month and after a power failure, for the life of the printer: a GFCI that does not trip on its own test button is a dead GFCI. A GFCI's TEST button works even on an outlet with no earth, so a plug-in outlet tester checks the earth first (our addition). The PSU alone draws about **4 A at 115 VAC** at full load (Mean Well's datasheet), and the AC bed heater is a further load on top — the Omron SSR that switches it is rated **10 A** on a heat sink ([00a.7](#step-00a7-the-ssr-is-marked-earth-the-mounting-rail-so-this-build-adds-a-lead)).

**Parts:**

- tool: plug-in outlet (receptacle) tester

**Do:**

1. Plug in the outlet tester: its lamps must show correct wiring and earth.
2. With the tester's lamps lit, press the outlet's **TEST**: the lamps go out. **RESET** brings them back. Test monthly.
3. Label its breaker, so you can kill the circuit from outside the room.
4. Keep space heaters and microwaves off this circuit.

**Check:** The tester shows earth, the outlet trips on TEST and resets, and its breaker is identified, labelled and reachable without passing the machine.

⚠ **No working GFCI, no plug-in.** The printer runs only on a GFCI receptacle or GFCI breaker. One that does not trip on its own TEST button is dead: replace it before the machine is plugged in.

⚠ **Tester shows a fault or an open earth: no plug-in either.** Have an electrician fix the outlet first. The PSU draws up to about 4 A and the AC bed heater more on top, so nothing else heavy shares the circuit.

Source: [RepRap — Safety](https://reprap.org/wiki/Safety) · [CPSC GFCI fact sheet (testing)](https://www.cpsc.gov/s3fs-public/099_0.pdf) · [Mean Well LRS-200 spec sheet](https://www.meanwell.com/Upload/PDF/LRS-200/LRS-200-SPEC.PDF) · [Ch 09 Step 09.17](09-electronics-bay.md#step-0917-fit-the-ssr-to-its-metal-din-bracket)

---

**You can now:** say who makes the mains connections and who is in the room while they are made, prove a meter live–dead–live, and show that the printer's outlet trips on TEST and its breaker is labelled.

Pause: ~30 min since the last pause — this is the chapter's first segment. Decisions made and written down, meter ordered or found and self-tested, outlet chosen and labelled. Nothing is open, nothing is wired, and no kit box has been touched. Do not start Ch 09 before finishing the rest of this chapter; the earth chain below is what Ch 09's placement decisions assume.

---

## The earth chain, the fuse and the terminals

### Step 00a.6 — Learn the protective-earth chain in this build

![LDO Rev D — the finished electronics bay, every earth branch in one frame](assets/remote/00a-mains-safety/VS9_Final.jpg)
![Mains path and the protective-earth chain](assets/diagrams/05-mains-and-pe-chain.svg)

**Lesson 2 — What keeps the machine safe to touch.** This is the adult's session. It walks through the protective-earth chain, the SSR's rail lead, the two kinds of mains terminal, strain relief and the inlet fuse, then the two power-on rituals and the five agreed responses for when something goes wrong. Ch 09 and Ch 10 rely on all of it, so learning it now means they never stop to ask a question that should already have an answer.

**What you're looking at:** The photo is LDO's finished bay. Five branches of the **[protective earth](16-glossary.md#p)** chain are in it: the inlet, the PE WAGO, the PSU's earth screw, the frame ring terminal and the build-plate lead. This build adds a sixth, a lead to the SSR's DIN rail.

**Parts:** none.

**Do:**

1. Learn the six protective-earth branches in the table below before you meet them in Ch 09 and Ch 10.
2. For each branch, learn where it is verified.

Protective earth (PE) is the conductor that makes the machine safe to *touch*: if a live conductor ever reaches the frame, the bed or a motor can, PE gives that current a path with far less resistance than you, and the fault current trips the breaker or the RCD. The diagram lays out the whole mains path end to end alongside the PE branches, and which pole the fuse and rocker switch each sit in. Voron's electrical page is explicit that this is not optional on an AC-bed machine — *"If using an AC powered bed, be sure to ground the bed regardless of if the assembly manual specifies it or not"*, and *"Grounding the frame is recommended."* RepRap adds the constraint people get wrong: *"Earth shall be connected to a valid earth, never on plumbing."*

| Branch | Runs from → to | Made at |
|---|---|---|
| Supply | wall socket earth → C14 **E** pin, through the C13 cord. Never switched, never fused | [10.5](10-wiring.md#step-105-verify-the-pre-wired-inlet-before-you-trust-it) |
| Bus | C14 **E** → the yellow **PE** WAGO (one of three 5-way blocks) | [10.7](10-wiring.md#step-107-populate-and-label-the-wago-bus), [10.8](10-wiring.md#step-108-inlet-wago-bus) |
| PSU | PE WAGO → the Meanwell's **⏚** terminal — the **innermost** of its three AC screws, next to −V. Order from the outer end is **L, N, ⏚** (LRS-200 datasheet: 1 AC/L, 2 AC/N, 3 FG) | [10.9](10-wiring.md#step-109-wago-bus-psu) |
| Frame | PE WAGO → the rear frame extrusion between the mains WAGO mount and the deck notch (layout v3; on LDO's layout, right of the notch), ring terminal sandwiched between two M5 locking washers on **bare** metal | [10.16](10-wiring.md#step-1016-frame-pe) |
| Rail | PE WAGO → the rear DIN rail that carries the SSR, ring terminal and serrated washer under one of the rail's screws, on bare steel. Our addition: LDO runs no lead to the rail, and the kit has none | [10.82](10-wiring.md#step-1082-earth-the-ssrs-din-rail) |
| Bed | build plate → PE WAGO, ring terminal on the plate's own **M4×6 BHCS + serrated washer** | [03.6](03-build-plate.md#step-036-verify-the-pe-screw-and-identify-the-three-cables), [10.12](10-wiring.md#step-1012-bed-harness-into-the-bed-wago-breakout), [10.15](10-wiring.md#step-1015-bed-neutral-and-bed-pe-the-wago-bus) |

A seventh path is not protective earth but ends on the earthed frame: the **ESD path**. The Extruder Motor Ground Wire runs from the extruder motor body to the toolboard (08.43, 08.53), the umbilical carries it to the USB adapter, and the DC Ground Wire runs from the adapter (ring at 09.25) to the frame, landed at [10.58](10-wiring.md#step-1058-fit-the-esd-grounding-path). It is why the extruder can appears in the earth-bonding table.

The whole chain is proved in one sweep at [10.77](10-wiring.md#step-1077-protective-earth-bonding): from the C14 earth pin, the PE WAGO and PSU ⏚ read **< 1 Ω**, the frame PE lug, the DIN rail and the plate's M4×6 PE screw read **< 1 Ω**, a far frame corner **< 2–3 Ω**, and the extruder motor body **a few Ω or less** — while the bed heater's L and N read `OL`. Those Ω limits are our own working figures, not LDO's or Voron's; LDO asks only for continuity. The rail's **−V / GND** side reads a few Ω on purpose — that is the ESD bond from [10.58](10-wiring.md#step-1058-fit-the-esd-grounding-path), and [10.74](10-wiring.md#step-1074-24-v-rails) and 10.77 both expect it; do not go hunting a reversed lead for it. Because −V sits on PE, the **+24 V** side reads about your 10.74 **+V → −V** figure to earth, through the loads and that bond, and never 0 Ω.

**Check:** You can draw the six branches from memory and say where each is verified.

⚠ **Rev D+ / LDO:** the bed's PE screw is **already fitted to the plate** and is an **M4×6 BHCS**, not the M3×6 the official manual asks you to supply. Verify it is tight at [Step 03.6](03-build-plate.md#step-036-verify-the-pe-screw-and-identify-the-three-cables); do not remove it and refit it. Its serrated washer is what bites through the surface to make the bond. [src](https://docs.ldomotors.com/voron/voron2/build-faq)

Source: [Voron docs — Electrical Wiring](https://docs.vorondesign.com/build/electrical/) · [RepRap — Safety](https://reprap.org/wiki/Safety) · [Mean Well LRS-200 spec sheet — terminal pin assignment](https://www.meanwell.com/Upload/PDF/LRS-200/LRS-200-SPEC.PDF) · [LDO wiring guide § Frame PE](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#connecting-the-ffc-cable-ethernet-cable-usb-cable-and-frame-pe) · [image: LDO `VS9_Final.jpg`](https://raw.githubusercontent.com/MotorDynamicsLab/LDOVoron2/main/Images/WiringGuide/RevD/VS9_Final.jpg) · [Ch 10 Step 10.77](10-wiring.md#step-1077-protective-earth-bonding)

---

<a id="step-00a7-the-ssr-is-marked-earth-the-mounting-rail-and-this-build-does-not"></a>

### Step 00a.7 — The SSR is marked "earth the mounting rail", so this build adds a lead

![LDO — the SSR on its bracket; the body reads EARTH THE MOUNTING RAIL (Rev C photo: 20 A G3NB-220B-1, DIN terminal bus)](assets/remote/00a-mains-safety/SSR_Close_Up.jpg)

**What you're looking at:** The photo shows the **solid-state relay** on its bracket, with the wording on its body legible: *1 LOAD 2*, *3 + INPUT 4 −* and *EARTH THE MOUNTING RAIL*. An **[SSR](16-glossary.md#s)** is a semiconductor switch with no moving contacts; here it switches mains to the bed heater.

**Parts:** none.

**Do:**

1. Treat the SSR's *EARTH THE MOUNTING RAIL* marking as an instruction. LDO runs no PE conductor to the rail, so this build adds one at [10.82](10-wiring.md#step-1082-earth-the-ssrs-din-rail), before the first power-on.
2. Buy that lead's parts before Ch 10.

The photo is from LDO's Rev C guide, so the relay in it is the 20 A G3NB-220B-1 and the bus behind it is DIN terminal blocks; your Rev D kit ships the 10 A G3NB-210B-1 and WAGO 221 blocks, and carries the same marking. [10.10](10-wiring.md#step-1010-read-the-ssr-terminal-numbers-before-you-wire-it) records the marking as you read it off the body. Understand the gap before you are standing in front of it:

- The SSR is an **Omron G3NB-210B-1** — 24–220 VAC on the **1 / 2 LOAD** pair, 5–24 VDC on the **3 + / 4 − INPUT** pair ([09.17](09-electronics-bay.md#step-0917-fit-the-ssr-to-its-metal-din-bracket)). Its 10 A is Omron's rating at 40 °C on Omron's own heat sink, the Y92B-N50; without a heat sink Omron rates it 4 A at 40 °C. The pad's current is its label wattage ÷ your mains voltage, both read at [10.13](10-wiring.md#step-1013-measure-the-bed-heater-before-you-connect-it): for example, 750 W at 120 V is 6.25 A. LDO bolts the relay to a stamped metal bracket, whose heat-sinking is not published, which clips to a DIN rail, and that rail bolts to a frame extrusion at [09.5](09-electronics-bay.md#step-095-fit-the-two-din-rails-running-left-to-right).
- So the rail *is* bonded to the frame, and the frame *is* earthed at [10.16](10-wiring.md#step-1016-frame-pe) — but through anodised aluminium and steel screws, incidentally. Ch 10.16 tells you to scrape the anodising under the frame PE washer precisely because anodising is an insulator. An incidental bond through two more anodised interfaces may or may not conduct, and it is not a dedicated PE conductor, so this build does not rely on it.
- Ch 10 makes the marking unconditional. [10.82](10-wiring.md#step-1082-earth-the-ssrs-din-rail) runs a green/yellow lead, at least 0.75 mm² (18 AWG) and no thinner than the kit's FRAME PE lead, from the PE WAGO's fourth port to an M5 ring terminal and serrated washer under the rail screw between the SSR and the PSU, on bare steel; that screw becomes an M5×12 to make room (verify on bench). [10.18](10-wiring.md#step-1018-colour-groups-are-shorted) and [10.77](10-wiring.md#step-1077-protective-earth-bonding) then meter bare rail steel to the C14 earth pin. Omron's datasheet asks the same of class I equipment: *"the rail must be provided with an individual connection to the PE conductor."* A silent rail means **no power-on** until the lead is re-seated. Fitting it is mains work, for the person named at [00a.1](#step-00a1-decide-who-is-doing-the-mains-work).

Two more facts from Omron's own datasheet that change how you handle this part. Omron fits a **terminal cover** to every G3NB-1 model except the G3NB-240B, and its caution says to *"always attach the terminal cover after completing wiring"*; LDO's Rev D photos show it, clear, on the kit's relay. Whether yours is in the box is a bench item (verify on bench): without it, two mains-carrying screw terminals and the two 24 V input screws sit exposed in your bay until Ch 11 closes it. [10.11](10-wiring.md#step-1011-live-from-the-wago-bus-ssr-load-2) takes it off to wire and [10.27](10-wiring.md#step-1027-leviathan-heatbed-ssr-input) refits it after the last lead. And the relay's internal snubber leaks: *"A leakage current flows through a snubber circuit in the G3NB even when there is no power input. Therefore, always turn OFF the power to the input or load and check that it is safe before replacing or wiring the G3NB."*

**Check:** You know what the marking asks for, which step fits the rail lead and where Ch 10 meters it, and the parts are bought.

⚠ Omron's caution: *"Be sure to conduct wiring with the power supply turned OFF"* and *"Do not touch the G3NB's main circuit terminals immediately after the power is turned OFF."* Ch 10 makes every mains connection with the cord in another room, and after the first power-on only once the PSU has held 0 V for ten seconds at [10.10](10-wiring.md#step-1010-read-the-ssr-terminal-numbers-before-you-wire-it).

Source: [Omron — Solid State Relays G3NB datasheet (J164-E1)](https://www.omron-ap.com/data_pdf/cat/g3nb-1_j164-e1_4_3_csm1013815.pdf) · [image: LDO `SSR_Close_Up.jpg`](https://raw.githubusercontent.com/MotorDynamicsLab/LDOVoron2/main/Images/WiringGuide/RevC/SSR_Close_Up.jpg) · [Ch 10 Step 10.82](10-wiring.md#step-1082-earth-the-ssrs-din-rail) · [Ch 10 Step 10.18](10-wiring.md#step-1018-colour-groups-are-shorted) · [Ch 09 Step 09.17](09-electronics-bay.md#step-0917-fit-the-ssr-to-its-metal-din-bracket)

---

### Step 00a.8 — Ferrules and the no-whisker rule

![LDO Rev D — insulated red fork lugs under the PSU's L / N / earth screws, WAGO 221 levers below](assets/remote/00a-mains-safety/S3_wago_PSU.jpg)

**What you're looking at:** The photo shows the two kinds of mains terminal. The PSU's three **screw terminals** each take a lead crimped into a red insulated **fork lug**, a U-shaped tag clamped flat under the screw so no loose strand reaches it. The orange **WAGO 221** lever blocks take bare stripped core.

Two kinds of terminal carry mains in this machine and they want opposite things. **Screw terminals** — the Meanwell's L/N/⏚ block, L, N, ⏚ from the outer end, and the SSR's LOAD 1 / LOAD 2 — clamp a stranded core against a metal plate; strands splay, one escapes the clamp, and you are left with a reduced contact area that heats. The kit's pre-made mains leads arrive with an insulated fork lug already crimped on every PSU and SSR screw-terminal end, as LDO's Rev D photos show. The five loose **VE0508** [ferrules](16-glossary.md#f) in the bag are not for those: LDO's guide names the E0508 ferrule for a hotend heater lead re-terminated for the toolhead board's heater screw terminal ([08.33](08-toolhead.md#step-0833-terminate-the-hotend-leads-for-the-nitehawk-v2)), and they are laid out at Ch 09 Step 09.35. The 24 V leads into the plug-type terminals on the Leviathan and the USB adapter are not mains; how their ends are finished is not visible in LDO's photos (verify on bench). **WAGO 221 lever terminals** — the three 5-way N / L / PE blocks — clamp the core themselves; the failure there is not splaying but *escaping*, and [10.8](10-wiring.md#step-108-inlet-wago-bus) gives the test: tug each core hard, and confirm **no copper is visible outside any port**. A whisker of exposed strand next to a live terminal is the failure mode.

On conductor size, Voron's electrical page sets the floor: *"Use at least 18 AWG (0.75 mm²) for mains AC wiring, even better would be 16 AWG (1.25 mm²)."* Every mains conductor in this kit arrives pre-made; the number matters if you ever lengthen or replace one.

**Parts:** none.

**Do:**

1. Learn which terminal takes which, from the two rows below.
2. Screw terminals take the crimped fork lug each lead arrives with.
3. WAGO 221 lever terminals take bare stranded core to the stop, with **no copper visible outside any port**.

**Check:** The five loose ferrules are found, and you know which terminals take a fork lug, which take bare core, and the pull-and-look test.

- **Screw terminals** (the PSU's L / N / ⏚ block, the SSR's LOAD 1 / LOAD 2): the lead's crimped, insulated fork lug, fully under its screw, so no strand escapes the clamp.
- **WAGO 221 levers** (the three 5-way N / L / PE blocks): core to the stop, lever shut, then tug each core hard and look: no copper outside any port ([10.8](10-wiring.md#step-108-inlet-wago-bus)).

⚠ **No whiskers.** A strand of exposed copper beside a live terminal is the failure mode: if one shows, re-terminate that core. Mains conductors are at least 18 AWG (0.75 mm²); every one in this kit arrives pre-made, so this matters only if you lengthen or replace one.

Source: [Voron docs — Electrical Wiring](https://docs.vorondesign.com/build/electrical/) · [LDO wiring guide § Wiring the toolhead PCB (E0508 ferrules)](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#wiring-the-toolhead-pcb) · [image: LDO `S3_wago_PSU.jpg`](https://raw.githubusercontent.com/MotorDynamicsLab/LDOVoron2/main/Images/WiringGuide/RevD/S3_wago_PSU.jpg) · [Ch 09 — Hardware](09-electronics-bay.md) · [Ch 10 Step 10.8](10-wiring.md#step-108-inlet-wago-bus), [Step 10.9](10-wiring.md#step-109-wago-bus-psu)

---

### Step 00a.9 — Strain relief: nothing may pull on a terminal

(no image — see text)

**What you're looking at:** This step is a routing rule: nothing may pull on the end of a wire where it meets its terminal. Three things here keep that load off: the wire ducts that carry the mains run below deck, the anchor at the deck opening, and the zip ties at both ends of every drag chain.

A terminal is a connection, not an anchor. RepRap's rule is the one to hold: *"all wires ends of moving wires and static power wires shall be secured just aside the connection, in order to release any load on connexion."* In this build that means the mains run goes inside a wire duct, not across open deck ([10.8](10-wiring.md#step-108-inlet-wago-bus)), the deck opening is strain-relieved ([10.69](10-wiring.md#step-1069-strain-relieve-the-deck-opening)), and every drag chain is zip-tied at both ends so the chain — not the connector — takes the motion ([10.66](10-wiring.md#step-1066-zip-tie-both-ends-of-every-chain)). LDO's note for the cable chains (manual p.194–195) says why: *"Pulling the wires tight inside the cable chain will result to excessive wire fatigue and possible pre-mature wire breaks."*

The same page sets the end state for the whole electronics bay: *"All connections of mains (110/230V) shall be physically protected and you shall not be capable to access them even if you try."* That is what the bottom panel and the skirts in **Ch 11 Part A** are for, the AC conduit's lids just before the dead meter sweep ([10.80](10-wiring.md#step-1080-fit-the-strip-fin-and-close-the-ac-lids)), and the DC duct covers once Ch 13 has driven every motor, heater and fan ([Step 10.71](10-wiring.md#step-1071-leave-the-duct-covers-off)). Closing the machine is a safety step, not a cosmetic one — which is exactly why Ch 11 is not allowed to start until Checkpoint 10 has passed.

**Parts:** none.

**Do:**

1. Route the mains run **inside a wire duct**.
2. Strain-relieve the deck opening.
3. Zip-tie every drag chain at both ends. The duct or the chain then takes the pull, never a terminal.

**Check:** You can name the three places this manual anchors a cable near its termination, and say why Ch 11 makes the mains inaccessible.

- **Mains run** inside a wire duct, never across open deck: [10.8](10-wiring.md#step-108-inlet-wago-bus).
- **Deck opening** strain-relieved: [10.69](10-wiring.md#step-1069-strain-relieve-the-deck-opening).
- **Every drag chain** zip-tied at both ends, so the chain takes the motion: [10.66](10-wiring.md#step-1066-zip-tie-both-ends-of-every-chain).

⚠ **A terminal is a connection, not an anchor.** A cable pulled tight survives assembly, then fatigues and breaks early. The end state is mains you cannot touch even if you try: AC lids at [10.80](10-wiring.md#step-1080-fit-the-strip-fin-and-close-the-ac-lids), bottom panel and skirts in Ch 11 Part A. Ch 11 does not start before Checkpoint 10 passes.

Source: [RepRap — Safety](https://reprap.org/wiki/Safety) · [LDO Build Notes p.194–195](https://docs.ldomotors.com/voron/voron2/build-faq) · [Ch 10 Step 10.69](10-wiring.md#step-1069-strain-relieve-the-deck-opening) · [Ch 11 — Read first](11-skirts-panels-door.md)

---

### Step 00a.10 — The fuse in the inlet, and what it does not protect

![LDO — the combined AC inlet from the back: earth spade straight through, L and N each through one rocker pole](assets/remote/00a-mains-safety/inlet_layout.png)

**What you're looking at:** The picture is LDO's wiring diagram of the inlet's back: the earth spade runs straight through, while L and N each pass through one rocker pole. The C14 socket and the fuse drawer face the front. **[C14](16-glossary.md#i)** is the machine's male inlet, and C13 is the cord's socket.

**Parts:** none.

**Do:**

1. Learn the inlet's three properties below, because [10.5](10-wiring.md#step-105-verify-the-pre-wired-inlet-before-you-trust-it) asks you to prove all three with the meter.
2. Keep the fuse at the rating supplied. Never fit a larger one.
3. Unbox the inlet module, open its fuse drawer and write the fuse's rating in the build log. Then box it again.

The kit's AC inlet is a **single module** — C14 socket, illuminated rocker switch and fuse drawer in one body — not the official manual's separate filtered inlet plus rocker ([09.11](09-electronics-bay.md#step-0911-fit-the-combined-iec-inlet-module), [10.4](10-wiring.md#step-104-fit-the-ac-inlet-into-the-printed-plug-panel)). The three properties:

- **The fuse is in series with Live only.** Pull it and the L path opens even with the rocker on.
- **The rocker switches both L and N.** RepRap's requirement — *"You always shall be capable to unpower totally the printer, so the printer power switch shall be on the mains"* — is met by this module, and only because both poles are switched. Off at the rocker is still not isolated: the inlet pins before it stay live until the cord is out.
- **The Earth spade is neither switched nor fused.** It goes straight through. That is correct and it is what makes PE a protective conductor rather than a circuit.

What the fuse is for: Omron's datasheet for your SSR says *"The G3NB may rupture if a short-circuit is applied to it. To protect against short-circuit accidents, install a protective device, such as a quick-burning fuse, on the power supply line."* The inlet fuse is the protective device on that line: Omron lists a 32 A quick-break fuse for this relay, and the inlet's fuse is far smaller. What it is **not** for: it does not protect a person. A fault current small enough to kill will not blow a mains fuse — that is the RCD's job ([00a.5](#step-00a5-put-the-printer-on-an-rcdgfci-outlet-you-can-reach)) and the PE chain's ([00a.6](#step-00a6-learn-the-protective-earth-chain-in-this-build)). Never fit a larger fuse to stop nuisance blowing; a fuse that keeps blowing is reporting a fault. LDO does not publish the fitted value, so read it off the drawer.

**Check:** You can find the module's fuse drawer, and the fuse's rating is in the build log (verify on bench).

Source: [Omron — G3NB datasheet (J164-E1)](https://www.omron-ap.com/data_pdf/cat/g3nb-1_j164-e1_4_3_csm1013815.pdf) · [RepRap — Safety](https://reprap.org/wiki/Safety) · [LDO wiring guide § Preparing the inlet](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#preparing-the-inlet) · [image: LDO `inlet_layout.png`](https://docs.ldomotors.com/_files/v01-wire-guide/inlet-layout.png)

---

## The two rituals, and the bad day

### Step 00a.11 — Know the two power-on rituals before either one arrives

(no image — see text)

**What you're looking at:** This step reads two scripted power-on sequences now, so neither is improvised later. Checkpoint #1 is meter measurements on a completely unplugged machine, followed by one deliberate plug-in. The hand-on-the-switch ritual is a ten-second listen with the chamber cleared.

Why the rituals are written this way. Nothing is measured live: the PSU's +V/−V screws share an uncovered block with live L and N, so its 24 V is proved by the boards' LEDs at 12.11, and every DC-volts reading in the build is a confirm-dead 0 V held ten seconds: 10.10, 10.24, 10.73, 11.67, 13.2, 13.8 and, for the exhaust fan, 14.30. 12.11 is the first time the Leviathan, the Pi and the toolboard are energised, so the hand-on-the-switch ritual belongs there, not only in Ch 13; [Step 13.1](13-initial-startup.md#step-131-clear-the-machine-and-stage-the-bench) formalises the cleared chamber, 13.3 repeats the ritual with the bottom panel swung down for a look at the bay's LEDs, 13.8 ends that look with a 0 V reading, and 13.9 repeats the ritual on the closed machine before the first motion. The bay is open **by design** between Checkpoint #1 and Ch 11: [10.71](10-wiring.md#step-1071-leave-the-duct-covers-off) leaves the DC duct covers off, and the AC lids that go on at [10.80](10-wiring.md#step-1080-fit-the-strip-fin-and-close-the-ac-lids) cover the mains leads only; the WAGO blocks and the PSU's terminal block stay exposed until Ch 11, and the SSR's screws have only its terminal cover, refitted at [10.27](10-wiring.md#step-1027-leviathan-heatbed-ssr-input), over them. Voron's page states the general form: *"Never plug or unplug any device while the printer is powered"*, and *"Always double check to make sure your printer is unplugged and the capacitors in the power supplies have discharged before touching any wire or terminal."* LDO's framing of the whole section: *"Incorrect wiring of AC/mains can be dangerous — therefore, always double check your work, and then triple check it once more."*

**Parts:** none.

**Do:**

1. Read both rituals and the eyes-only rule below, now.
2. Learn when the machine is live with the bay open. That happens in three windows only: [10.23](10-wiring.md#step-1023-first-power-on-then-off-again), [12.11](12-software.md#step-1211-gate-power-the-bay-and-confirm-both-mcus-enumerate) to Checkpoint 12, and [13.3](13-initial-startup.md#step-133-power-on-again-hand-on-the-switch) to [13.8](13-initial-startup.md#step-138-short-heat-test-bed-to-50-c-and-watch-the-ssr).

**Check:** You can recite both rituals, the three live open-bay windows, and the two live touches allowed, both recovery only: Leviathan SW1/SW2 and Nitehawk RESET/BOOT0.

- **Ritual 1 · Checkpoint #1** ([10.17](10-wiring.md#step-1017-de-energise-and-set-up)–[10.23](10-wiring.md#step-1023-first-power-on-then-off-again)), with only the inlet, the WAGO bus and the PSU on the mains, as LDO orders it; the SSR and bed are wired after it, dead. Cord out of the room, meter the dead machine: colour groups shorted, L / N / PE isolated, switch switching, selector re-read. Then one plug-in: rocker off, inlet, then wall, step back, rocker on. One hand on the switch, the other behind your back, **no meter**. Rocker lit, PSU LED green, ten seconds of look, listen, smell. Off, unplug, cord out of the room.
- **Ritual 2 · Hand on the switch** ([12.11](12-software.md#step-1211-gate-power-the-bay-and-confirm-both-mcus-enumerate), again at [13.3](13-initial-startup.md#step-133-power-on-again-hand-on-the-switch) and, bay closed, at [13.9](13-initial-startup.md#step-139-hotend-fan-stealthburner-bottom-fan)): Chamber clear, extinguisher within arm's reach. Stand to the **side**, hand on the rocker, switch on, hand stays ten seconds: PSU LED green, Pi and toolboard LEDs lit (bay closed at 13.9: toolboard LEDs and the touchscreen), no click-cycling, buzz or smell. Anything wrong: rocker off at once, then unplug at the wall.
- **Eyes only, whenever the bay is open and the machine is live** (10.23; 12.11 to Checkpoint 12; 13.3 to 13.8): set the machine's position and open the bay **before** the cord goes in, with the machine unplugged and proven dead. While it is live, look, listen and smell: no hand, tool or probe in the bay, and the machine is not moved, tilted or closed up. Each window ends the same way: rocker off, unplug, 0 V held ten seconds as at [10.73](10-wiring.md#step-1073-confirm-dead), and only then does the panel close or a hand go in. The helper is out of the room for all three.
- **Exception 1 of 2 · LDO's Leviathan buttons, recovery only** ([12.15](12-software.md#step-1215-flash-the-leviathan-through-katapult) and [12.16](12-software.md#step-1216-recovery-only-reinstall-katapult-on-the-leviathan-over-dfu)): the Leviathan arrives pre-programmed, and Ch 12 flashes it only if the host's Klipper reports a protocol error. That flash needs no button: Katapult's `flashtool.py` asks the running firmware for its bootloader over USB. The buttons are left for recovery, when no Klipper is running on the board to ask: a bad build, or a board that does not enumerate. There LDO's own procedure puts the board into its bootloader by pressing buttons on the **powered** board, double-clicking **SW1 (RESET)**, or **SW2 (BOOT)** and SW1 together for DFU. Both are small tact switches beside the Leviathan's processor, on the **front** DIN rail; the PSU's terminal block, the SSR and the mains WAGO blocks sit on the rear rail and the rear frame. 12.11 sets the machine on its side, bay toward you, before the plug-in, so SW1 is in reach without your arm passing the rear rail. One fingertip on the button, the other hand behind your back, nothing else touched, hand out the moment the press is done: the hand is in the bay for the press and no longer. Nothing else is done live. Unplugging a USB lead from the Pi for DFU, for example, waits for a dead machine.
- **Exception 2 of 2 · the Nitehawk's buttons, recovery only** ([12.19](12-software.md#step-1219-fallback-flash-the-nitehawk-through-katapult)): if the toolboard's `make flash` fails, its Katapult fallback double-clicks **RESET**, or holds **RESET** and **BOOT0** for DFU, on the **powered** Nitehawk-SB V2, per LDO's Nitehawk-SB V2 guide. That board runs on 24 V and sits on the toolhead, in the chamber, outside the electronics bay: no mains part is within reach of it. Move the toolhead to the front and open its cover first, so the buttons and the five LEDs are in view. One fingertip on the button, the other hand behind your back, nothing else touched, hand out the moment the press is done. Nothing else is done live.

⚠ **Live with the bay open = eyes only.** Position the machine and open the bay before plug-in. While live: no hand, tool or probe in the bay, and never move or tilt the machine. To touch: rocker off, unplug, 0 V held ten seconds, as at [10.73](10-wiring.md#step-1073-confirm-dead). Two bounded exceptions, recovery only: Leviathan SW1/SW2 and Nitehawk RESET/BOOT0.

Source: [LDO wiring guide § Checkpoint 1](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#checkpoint-1) · [LDO wiring guide § Mainboard Firmware Setup](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#mainboard-firmware-setup) · [LDO Leviathan V1.3 guide: SW1/SW2 photo, Katapult and Klipper flashing](https://ldomotion.com/guides/voron-leviathan-v1-3) · [Katapult README § Uploading Klipper](https://github.com/Arksine/katapult/blob/3b973a4/README.md#uploading-klipper) · [Nitehawk-SB V2 doc § Installing the Katapult bootloader: RESET/BOOT0](https://docs.ldomotors.com/en/Toolboard/nitehawk-sb-v2#installing-the-katapult-bootloader) · [Voron docs — Electrical Wiring](https://docs.vorondesign.com/build/electrical/) · [Ch 12 Step 12.11](12-software.md#step-1211-gate-power-the-bay-and-confirm-both-mcus-enumerate) · [Ch 13 Step 13.3](13-initial-startup.md#step-133-power-on-again-hand-on-the-switch) · [00-index — build order](00-index.md)

---

### Step 00a.12 — Decide now what you do when it smokes, trips or bites

(no image — see text)

**What you're looking at:** This step agrees five responses to trouble before you need one. In the table, each row's *Do this first* removes energy from the machine, and the *Then* column points at the existing step that owns the diagnosis. Every fix is a branch an existing step already owns, so nothing here is improvised.

**Parts:** none.

**Do:**

1. Read the table and agree all five responses out loud.
2. Check that the breaker from 00a.5 is labelled.
3. Keep the extinguisher in reach of the machine, not in a cupboard.

| What happens | Do this first | Then |
|---|---|---|
| Breaker or RCD trips the moment you switch on | **Unplug at the wall** and leave it unplugged | An RCD trip is current leaking to earth (L or N to PE); a breaker trip alone is an overload or a hard short, L to N or L to earth. Redo [10.18](10-wiring.md#step-1018-colour-groups-are-shorted)–[10.19](10-wiring.md#step-1019-l-n-and-pe-are-isolated-from-each-other) |
| Smoke, a hot smell, buzzing or click-cycling | **Rocker off** at once, your hand is already on it, then unplug at the wall. Smoke at the inlet or cord itself: the rocker does not isolate them, so kill the breaker you labelled in [00a.5](#step-00a5-put-the-printer-on-an-rcdgfci-outlet-you-can-reach) | Do not open the bay until [10.73](10-wiring.md#step-1073-confirm-dead) reads 0 V held ten seconds. Suspect a strand outside a terminal, or the PSU selector ([10.2](10-wiring.md#step-102-set-the-psu-input-voltage-selector), [10.22](10-wiring.md#step-1022-re-check-the-voltage-selector)) |
| A temperature climbs with nothing commanded | Cut power at the switch | Ch 13's what-if table calls this a heater energised through a wiring fault — back to Ch 10, do not *"just watch it"*. An SSR that has failed shorted does the same. The bed's 125 °C thermal fuse ([03.5](03-build-plate.md#step-035-verify-the-thermal-fuse-do-not-fit-one)) is the last backstop, not a control |
| SSR reads short **LOAD 1 → LOAD 2** unpowered | Do not energise the machine | A solid-state relay that reads short is dead and the bed would be permanently live. Replace it ([10.21](10-wiring.md#step-1021-the-ssr-is-open-when-unpowered), [10.78](10-wiring.md#step-1078-ssr-polarity-and-isolation-one-last-time)) |
| Someone is shocked or stuck to the machine | **Do not touch them.** Kill the circuit at the breaker you labelled in [00a.5](#step-00a5-put-the-printer-on-an-rcdgfci-outlet-you-can-reach) | Then emergency services. Any shock, however small, ends the session — the machine stays unplugged until the PE sweep at [10.77](10-wiring.md#step-1077-protective-earth-bonding) has been redone |

Two standing rules on top of the table. **Never re-energise a circuit that tripped without finding out why** — a second trip is not new information and it is not a test. And keep the extinguisher from [Step 13.1](13-initial-startup.md#step-131-clear-the-machine-and-stage-the-bench) permanently by the machine, not just on startup day: RepRap's position on unattended printing is that *"No printer shall remain unattended"*, and this one runs multi-hour ASA prints in a hot chamber. No Voron or LDO source specifies an extinguisher class. Buy an **ABC** extinguisher: A covers burning plastic, C covers live electrical equipment (NFPA 10 classes). Check the label shows the C before it goes by the machine.

⚠ **Flames, not just smoke:** everyone out, kill the breaker from outside the room, call 911. Use the extinguisher only if the fire is small and in one place, someone has called 911, you are clear of the smoke and your way out is open. Adults only. If you are unsure, leave the building and call from outside.

**Check:** All five responses are agreed out loud, the breaker is labelled, and the extinguisher is in reach of the machine rather than in a cupboard.

Source: [RepRap — Safety](https://reprap.org/wiki/Safety) · [Ch 13 — What if](13-initial-startup.md#what-if-first-start-failures-and-what-they-actually-mean) · [Ch 10 Steps 10.19](10-wiring.md#step-1019-l-n-and-pe-are-isolated-from-each-other), [10.21](10-wiring.md#step-1021-the-ssr-is-open-when-unpowered), [10.73](10-wiring.md#step-1073-confirm-dead) · [USFA: choosing and using fire extinguishers](https://www.usfa.fema.gov/prevention/home-fires/prepare-for-fire/fire-extinguishers/)

---

**You can now:** trace the six protective-earth branches, say what the inlet fuse does and does not protect, tell a fork-lug terminal from a bare-core one, and recite both power-on rituals and the five agreed responses.

Pause: ~25 min since the last pause — the chapter is read and nothing is half-done, because nothing was started. The only durable outputs are the posted room rule, the labelled breaker, a tested meter and five agreed responses. Do not carry on into Ch 09 in the same session if you are tired; Ch 09 ends with the machine upside down and the bay open.

---

## Checkpoint 00a

**Built:** a posted room rule, a tested meter and a labelled breaker

Do not open Ch 09 until every line is ticked.

- [ ] Decided and written down who lands the mains conductors in Ch 10 Sections 1, 2 and 2b, and whether that is a certified person.
- [ ] The "who is in the room" rule is written and posted: adult-only for Ch 10 Steps 10.1–10.23 and 10.82 (Sections 1, 2 and 2b), Ch 12 Step 12.11 through Checkpoint 12, Ch 11 Step 11.67, the exhaust fan's 14.30, and Ch 13 Steps 13.3–13.8 and the 13.9 power-on; on the unplugged sweeps 10.74–10.78 she only records the readings while the adult holds the probes.
- [ ] Multimeter on the bench with a printed CAT rating (CAT III 600 V or better), matching leads, continuity, Ω, DC V and AC V all found.
- [ ] Meter proved live–dead–live once, probes shorted to a beep, both leads continuous, battery good.
- [ ] Printer's outlet is RCD/GFCI protected, trips on its TEST button, and its breaker is identified and labelled.
- [ ] Both of you have walked to the labelled breaker once and know which switch is the printer's.
- [ ] The six PE branches can be named from memory, and the M4×6 bed PE screw was confirmed present at Ch 03 Step 03.6.
- [ ] The SSR "earth the mounting rail" marking is understood: Ch 10 Step 10.82 fits a PE lead to the rail, 10.18 meters it, and the lead, an M5×12 BHCS and an M5 serrated washer are bought before Ch 10.
- [ ] The five VE0508 ferrules located in the kit, for the toolhead heater lead, not the mains; fork lugs on every PSU and SSR lead end; the pull-and-look test at Ch 10 Step 10.8 is understood.
- [ ] Both power-on rituals read end to end; the three eyes-only windows where the machine may be live with the bay open (10.23, 12.11 to Checkpoint 12, 13.3 to 13.8) and the two recovery-only button exceptions, Leviathan SW1/SW2 at 12.15–12.16 and Nitehawk RESET/BOOT0 at 12.19, are known, and the hand-on-the-switch ritual is understood to apply at 12.11, 13.3 and 13.9.
- [ ] The five failure responses are agreed out loud; extinguisher in reach; nobody re-energises a tripped circuit without a cause.

## Common mistakes

- **Reading this chapter after Ch 09.** By then the inlet, PSU and SSR are already mounted and the only decisions left are the ones you should have made first. Ch 09 is where the mains parts enter the machine; Ch 10 is only where they get connected.
- **Buying a meter on price and range instead of on category.** Display range tells you what it can show; the CAT rating tells you what it can survive. An unrated meter on a receptacle circuit is the wrong tool, not a cheap one.
- **Trusting a "no voltage" reading from a meter you have not just proved.** A flat battery, a broken lead or a blown internal fuse all read as *dead*. Live–dead–live costs fifteen seconds.
- **Treating the frame PE bond as automatic.** Anodising is an insulator. Ch 10 Step 10.16 says to scrape it under the washer for a reason, and the same logic is why the DIN rail gets its own PE lead at Ch 10 Step 10.82 and is metered at 10.18, never assumed earthed.
- **Enlarging the inlet fuse because it blew.** The fuse is reporting a short. Fitting a bigger one removes the report and leaves the short.
- **Letting the "who is in the room" rule become implicit.** An unwritten rule gets bent at 22:00 by whoever is holding the probes. Write it, post it, say it once.

## Next

[**Ch 09 — Electronics bay**](09-electronics-bay.md): mount the DIN rails, ducts, PSU, SSR, Leviathan, Pi and mains inlet — everything placed, nothing wired. Then [Ch 10](10-wiring.md), where the decisions above get spent.
