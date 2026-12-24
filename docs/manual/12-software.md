# Chapter 12 — Software: Pi OS image, Klipper/Moonraker/Mainsail, firmware, printer.cfg

<!-- style: plain -->

You write the Raspberry Pi's operating system, flash Klipper onto the toolboard, test the Leviathan's factory Klipper (and flash it only if the Pi cannot talk to it), and install a `printer.cfg` that is correct for a **350 mm Rev D+**. Then Ch 13 can power up a machine that already knows its own size and shape.

**What you're building in this chapter:** The printer's software comes in layers, and keeping them apart makes everything below easier. **Klipper** is the firmware, and it is split in two. A *host* program on the Raspberry Pi does all the planning and arithmetic. A thin *MCU* firmware on each microcontroller, the Leviathan mainboard in the bay and the Nitehawk-SB V2 toolboard on the printhead, does nothing but switch pins at precisely timed moments. **Moonraker** is the API service in front of Klipper, the way other programs talk to it. **Mainsail**, in a browser, and **KlipperScreen**, on the front panel, are two such programs: two windows onto the same machine. You write MainsailOS to the Pi's card, and it ships all of that pre-installed. You test LDO's pre-programmed Leviathan against it and flash it only if Klipper reports a protocol error, and you compile and flash the toolboard from the exact host version. Then you write **`printer.cfg`**, the one text file that tells Klipper what this machine is: its pins, its 350 mm dimensions, its heaters, probe, fans and macros. Nothing moves and nothing heats until Ch 13.

```mascot
pose: screen
caption: Nothing moves this chapter. The machine is reading its own manual, slowly, and will not be rushed.
```

**Time:** 2.0–3.0 h hands-on, first build (survey §7.2): about 1.5 h on the bench in Part 1 and about 1 h live in Part 2. Add about 30 min if you have to reinstall Katapult on either board.

**Sessions:** 9 × ~30 min: one before the kit, five on the bench and three live. Each stopping point below gives its own minutes, and every minute figure in this chapter is a first-build estimate worked out from the Time range and the step count.

**Prerequisites:**

- **Ch 10 (Electronics bay wiring)** is done, with **Checkpoint 10 passed**: LDO's Checkpoint #1, the SSR and bed re-check and the dead meter sweep (multimeter, unplugged), and the PSU powered on once at Step 10.23. The cord has been out since then. It goes back in at **Step 12.11**, the first time the Leviathan, the Pi and the toolboard get power, with the same hand-on-the-switch drill as 10.23. Both MCUs must be powered and connected to the Pi over USB before Steps 12.11 onward.
- **Part 1** (Steps 12.1–12.10, then the `printer.cfg` edits 12.21–12.22 and 12.24–12.36) has **no hardware prerequisite** and can be done on the bench on day one: power the Pi from its own USB-C supply instead of the Leviathan's Pi power rail (survey §5.1, P12: "the whole flash+install can be bench-done on day one"). None of those edits needs a board, because they change a text file. Steps 12.2–12.3 need only the laptop and the bought card, so they run before the kit.
- **Ch 11 Part A comes after this chapter's Part 2**, not before: the bay stays open through Part 2, Steps 12.11–12.20, 12.23 and 12.37 (index rows 24–26). The touchscreen module is already built and its DSI ribbon latched at both ends (Ch 10 Step 10.50), so 12.11 is the first time you see the panel light.
- **Printed parts: none.** No print batch gates this chapter.
- Do **not** start Ch 13 until Checkpoint 12 below passes.

**Tools**

- Laptop with an SD card reader
- Raspberry Pi Imager (download from [raspberrypi.com/software](https://www.raspberrypi.com/software/))
- Ethernet cable: use wired for the flashing session; Wi-Fi is the fallback
- USB cable, Pi to Leviathan (supplied with the kit; connector type `(verify on bench)`)
- A USB-C 5 V/3 A supply for the Pi on the bench (Part 1)

**Consumables:** a 32 GB microSD card, bought before kit day (Rev D+ ships none; Step 00.8). Nothing else.

**Read first**

- **Use `leviathan-printer-rev-d-sbv2.cfg`, never `leviathan-printer-rev-d.cfg`.** The Rev D wiring guide links the wrong one, and Klipper then refuses to start. `grep -c gpio printer.cfg` tells them apart: **0** on the right file, **20** on the wrong one.
- **The toolboard is an STM32G0B1, not an RP2040.** Its USB ID reads `usb-Klipper_stm32g0b1xx_…`, so match on that string, not on `rp2040`.
- **Read your Leviathan's version off the board before you run `make menuconfig`.** LDO has shipped two versions with different processors, clocks and bootloader offsets, and the wrong combination builds firmware that will not run.
- **The Leviathan arrives with Klipper already on it.** Step 12.14 tests it first and builds and flashes only on `MCU Protocol error`.
- **Nothing moves and nothing heats in this chapter.** LDO ships every 350 mm line commented out and no `[bed_mesh]` at all. You make those edits on the bench in a file called **`printer-350.cfg`**, a separate name so that 12.14's test file cannot overwrite them.

<!-- reference -->

**Printed parts**

| STL | Qty | Colour |
|---|---|---|
| — none — | 0 | — |

**Hardware** (chapter totals)

| Fastener / part | Qty | Note |
|---|---|---|
| — none — | 0 | Software only. The Pi was fitted in Ch 09; the touchscreen module was built and its DSI ribbon latched at both ends at Ch 10 Step 10.50 (Ch 11 Steps 11.5–11.6 run from there); the module is bolted into the skirt ring at Ch 11 Step 11.7, after this chapter |

**Notes behind "Read first"**

- **Use `leviathan-printer-rev-d-sbv2.cfg`, never `leviathan-printer-rev-d.cfg`.** The Rev D wiring guide links the wrong one. Every `nhk:` pin differs because the toolboard MCU changed family. Klipper checks every pin name against the board it is sent to, so the V1 file does not mis-drive anything — it refuses to start at Step 12.37 with `Pin 'gpio21' is not a valid pin name on mcu 'nhk'`, or, before the 350 edits, with `Option 'probe_points' in section 'resonance_tester' must be specified`. The one-line identity check is `grep -c gpio printer.cfg`: **0** on the V2 file, **20** on the V1 file (survey §4.1 ①).
- **The toolboard is an STM32G0B1, not an RP2040.** The wiring guide's sentence *"The Nitehawk uses an RP2040 MCU"* is stale. Its USB ID will read `usb-Klipper_stm32g0b1xx_…`. Match on that string, not on `rp2040` (survey §4.1 ②).
- **The stock config ships with every build-size option commented out and no `[bed_mesh]` at all.** Six separate places need the 350 mm lines uncommented, and the mesh section has to be written from scratch (survey §4.4 #15). You do all of it on the bench as **`printer-350.cfg`**: 12.14 writes its own test `printer.cfg`, and 12.23 renames yours over it, so the test can never overwrite your edits.
- **Confirm which Leviathan you have before you run `make menuconfig`.** LDO shipped an **STM32F446** Leviathan (V1.1/V1.2) and later an **STM32H743** one (V1.3). Processor model, clock reference and bootloader offset all differ; the wrong combination produces firmware that will not run. Step 12.13 settles it from the board itself.
- **The Leviathan arrives pre-programmed.** LDO ships it running Klipper over USB. Step 12.14 connects the host to it first and builds and flashes only on `MCU Protocol error`; when a flash is needed it goes over USB with no button, and LDO's SW1/SW2 presses are kept for recovery.
- **Nothing moves and nothing heats in this chapter.** The chapter ends at "Klipper reports Ready with both MCUs connected". Homing, heaters, fans and motion are Ch 13.

**Sources for this chapter:**

- [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg) at commit `667521d` — the config this chapter edits; every config step links the exact line range
- [Klipper Config Reference](https://www.klipper3d.org/Config_Reference.html), [G-Codes](https://www.klipper3d.org/G-Codes.html), [Installation](https://www.klipper3d.org/Installation.html) and [Config checks](https://www.klipper3d.org/Config_checks.html)
- [MainsailOS docs](https://docs.mainsail.xyz/mainsailos/getting-started/raspberry-pi/) (imaging, first boot) and [Mainsail docs](https://docs.mainsail.xyz/configuration/mainsail-cfg/) (`mainsail.cfg`, error FAQ)
- [Nitehawk-SB V2 board doc](https://docs.ldomotors.com/en/Toolboard/nitehawk-sb-v2) — menuconfig, `make flash`, Katapult; repo images at commit `42ae497`
- [LDO Leviathan V1.2 guide](https://ldomotion.com/p/guide/VORON-Leviathan-V12), [Leviathan V1.3 guide](https://ldomotion.com/guides/voron-leviathan-v1-3) and the [Leviathan repo](https://github.com/MotorDynamicsLab/Leviathan) — the contested MCU question in step 12.13
- [LDO wiring guide § Software setup](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#software-setup) and the [LDO Klipper-ID guide](https://docs.ldomotors.com/guides/klipper-id)
- [Katapult](https://github.com/Arksine/katapult/tree/3b973a4) at commit `3b973a4` (`flashtool.py`, bootloader request over USB) and Klipper's [`error_mcu.py`](https://github.com/Klipper3d/klipper/blob/f0892d8/klippy/extras/error_mcu.py) (the `MCU Protocol error` text) — the factory-firmware test at 12.14 and the no-button flash at 12.15
- [KIAUH](https://github.com/dw-0/kiauh), [KlipperScreen](https://klipperscreen.github.io/KlipperScreen/Installation/), [Moonraker configuration](https://moonraker.readthedocs.io/en/latest/configuration/)
- Screenshots mirrored into `assets/remote/12-software/` from LDOVoron2 (`8270e8c`) and Nitehawk-SB-V2 (`42ae497`) — LDO Motors' work, mirrored with attribution for this non-commercial manual; see that folder's `SOURCES.txt`

**Video coverage (Steve Builds, pre-release LDO kit — differs from Rev D+):** [Part 8 @2:25:00](https://www.youtube.com/watch?v=Q3Q1szaFfSE&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=8700s) (+9m), [Part 8 @2:33:20](https://www.youtube.com/watch?v=Q3Q1szaFfSE&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=9200s) (+9m), [Part 9 @1:00:43](https://www.youtube.com/watch?v=dmNwxUm4oik&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=3643s) (+5m), [Part 9 @1:05:13](https://www.youtube.com/watch?v=dmNwxUm4oik&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=3913s) (+18m), [Part 9 @1:22:28](https://www.youtube.com/watch?v=dmNwxUm4oik&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=4948s) (+3m), [Part 9 @1:25:00](https://www.youtube.com/watch?v=dmNwxUm4oik&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=5100s) (+5m), [Part 9 @2:35:40](https://www.youtube.com/watch?v=dmNwxUm4oik&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=9340s) (+14m), [Extras! @0:14:05](https://www.youtube.com/watch?v=0aPi1rBwDC0&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=845s) (+26m), [Extras! @0:45:30](https://www.youtube.com/watch?v=0aPi1rBwDC0&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=2730s) (+3m), [Extras! @0:48:23](https://www.youtube.com/watch?v=0aPi1rBwDC0&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=2903s) (+18m), [More Extras! @3:10:29](https://www.youtube.com/watch?v=D_44fDp9xt8&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=11429s) (+11m)

---

## Part 1 — on the bench, the Pi alone

### Step 12.2 — Write MainsailOS with Raspberry Pi Imager

![Raspberry Pi Imager: Other specific-purpose OS, 3D printing](assets/screens/imager-os-3d-printing.png)
![Raspberry Pi Imager: the 3D printing list, Mainsail OS](assets/screens/imager-os-mainsailos.png)
![Raspberry Pi Imager: MainsailOS 3.0.0, Raspberry Pi 64-bit, the one entry offered for a Pi 4](assets/screens/imager-os-mainsailos-64bit.png)

**Lesson 1 — Writing a disk image.** A disk image is the whole of a computer's software, written to a card in one pass that erases whatever the card held. The skill is choosing the target with care, and putting your own settings into the image before its first boot, so the computer starts up already knowing its name, its network and who may log in.

**What you're looking at:** You write the Pi's operating system onto the microSD card from your laptop. **MainsailOS** is a ready-made Pi disk image that already carries **Klipper**, which runs the machine, **Moonraker**, the API other programs talk to, and [**Mainsail**](16-glossary.md#m), the web page you drive it from. These screens are from Imager 2.0.12 ([src](https://github.com/raspberrypi/rpi-imager/releases/tag/v2.0.12)); later versions may differ.

**Parts:**

- consumable: 32 GB microSD card, bought (Rev D+ ships none)
- tool: SD card reader

**Do:**

1. Insert the card and launch Raspberry Pi Imager. **Device**: **Raspberry Pi 4**. Press **Next** after each page.
2. **OS**: **Other specific-purpose OS** → **3D printing** → **Mainsail OS** → **Raspberry Pi (64-bit)**.
3. **Storage**: the SD card. Read its description twice, and leave **Exclude system drives** ticked.

**Check:** The **Storage** page lists the SD card at its own size, not your laptop's disk.

On a Mac, Imager 2.1 also asks for Full Disk Access at the Storage page, for its helper to be approved in Login Items, and for Touch ID or your password before the write. That prompt names the drive: read it, it is one more check. [src](https://github.com/raspberrypi/rpi-imager/releases/tag/v2.1.0)

LDO's wiring guide tells you to install **Raspberry Pi OS Lite (32-bit)** and add Klipper, Moonraker and Mainsail with KIAUH. MainsailOS ships those plus Crowsnest, Sonar, Timelapse and the input-shaper dependencies, already set up to work together: the same end state in four fewer passes. Take the MainsailOS path. It does **not** include KlipperScreen, so you still need KIAUH in Step 12.8 for that. [src](https://docs.mainsail.xyz/mainsailos/getting-started/raspberry-pi/) · [src](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#software-setup)

Source: [MainsailOS install docs](https://docs.mainsail.xyz/mainsailos/getting-started/raspberry-pi/) · [LDO wiring guide § Software setup](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#software-setup) · [Video: Part 8 @2:31:43](https://www.youtube.com/watch?v=Q3Q1szaFfSE&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=9103s)

---

### Step 12.3 — Fill in the Imager customisation

![Raspberry Pi Imager customisation: hostname voron](assets/screens/imager-hostname.png)
![Raspberry Pi Imager customisation: localisation](assets/screens/imager-localisation.png)
![Raspberry Pi Imager customisation: username and password, placeholder values](assets/screens/imager-user.png)
![Raspberry Pi Imager customisation: Wi-Fi, placeholder SSID](assets/screens/imager-wifi.png)
![Raspberry Pi Imager customisation: SSH enabled, password authentication](assets/screens/imager-ssh.png)
![Raspberry Pi Imager: the Write image summary for a Pi 4 and MainsailOS 64-bit](assets/screens/imager-write-summary.png)

**What you're looking at:** Imager's customisation pages write your settings into the image before its first boot, so the Pi comes up with its own name, on your network, and reachable over SSH.

**Parts:** none.

**Do:**

1. **Hostname**: `voron` gives you `http://voron.local`. **Localisation**: your capital city, which sets the timezone. Press **Next** after each page.
2. **User**: your own username and a real password. The screenshots' values are placeholders: never use the `pi`/`raspberry` default. **Wi-Fi**: your network's name (SSID) and password.
3. **Remote access**: SSH on, with password authentication. Then **Write**, **I understand, erase and write**, and eject the card at **Done**.

**Check:** The **Write image** summary named Raspberry Pi 4, MainsailOS 64-bit and the SD card, and Imager reported a successful write and verify.

Set up Wi-Fi *and* plug in Ethernet. Wi-Fi is the everyday link; Ethernet is what you fall back on when Wi-Fi is the thing that broke. [src](https://docs.mainsail.xyz/mainsailos/getting-started/raspberry-pi/)

Source: [MainsailOS install docs](https://docs.mainsail.xyz/mainsailos/getting-started/raspberry-pi/) · [Video: Part 8 @2:25:16](https://www.youtube.com/watch?v=Q3Q1szaFfSE&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=8716s)

**You can now:** write an operating system image to a card without touching the wrong drive, and say why its settings go in before the first boot.

Pause: ~15 min since the last pause (pre-kit) — the bought microSD carries MainsailOS with your hostname, user, Wi-Fi and SSH, verified and ejected. Only the laptop was used; the Pi waits for the kit.

---

### Step 12.1 — Decide where you are doing the Pi half

![Raspberry Pi 4 Model B: Ethernet and USB at one end, the microSD slot underneath at the other](assets/remote/12-software/rpi-4-model-b.jpg)

**Lesson 2 — Settle the foundation first.** Build on a fixed base. The Pi gets an address the router always gives it, so nothing you write down later breaks, and everything is updated before any firmware is built, because the firmware has to match the version the Pi ends up on. You also open the printer's web page and log in to the Pi from your laptop for the first time.

**What you're looking at:** The photo is a Raspberry Pi 4B, the printer's **host**: the small computer that runs the [Klipper](16-glossary.md#k) motion planner, the web interface and the touchscreen. Ethernet and USB sit at one end; the microSD slot is underneath, at the other. Part 1 is done with the Pi on its own.

**Parts:** none.

**Do:**

1. Work on the Pi alone, on the bench, not on the Leviathan.
2. Power it from a USB-C 5 V/3 A supply.
3. Plug in Ethernet.

**Check:** You can find the Pi's SD slot and its Ethernet port, and you have a way to power it that is not the printer's mains.

The build index runs Part 1 shortly before Ch 09, which mounts the Pi. If yours is already on the Leviathan, unscrew it from its standoffs and lift off the HAT power adapter for Part 1, then refit both as at 09.22–09.23 before 12.11.

⚠ **Rev D+ / LDO:** the Leviathan feeds the Pi from its own dedicated Pi power rail, so on the assembled machine "power the Pi" means "switch on the printer". That first happens at Step 12.11, after Checkpoint 10. Part 1 never powers the printer: it is bench work on the Pi alone (survey §4.4 #8). [src](https://github.com/MotorDynamicsLab/Leviathan)

Source: [MainsailOS install docs](https://docs.mainsail.xyz/mainsailos/getting-started/raspberry-pi/) · [LDO Leviathan repo](https://github.com/MotorDynamicsLab/Leviathan) · [Raspberry Pi docs image `4-model-b.jpg`](https://github.com/raspberrypi/documentation/blob/34dfb87/documentation/asciidoc/computers/raspberry-pi/images/4-model-b.jpg) (CC-BY-SA-4.0)

---

### Step 12.4 — First boot

(no image — see text)

**What you're looking at:** On its first boot the image grows to fill the card, which is why this takes minutes, not seconds. A DHCP reservation is a router setting that always gives the Pi the same address, so it cannot move later and break every link you wrote down.

**Parts:** none.

**Do:**

1. Put the card in the Pi, connect Ethernet, power on and leave it alone: first boot expands the filesystem, up to five minutes.
2. Watch the green activity LED: occasional flickers mean it is done.
3. Give the Pi a DHCP reservation in your router now, before you paste its address into anything.

**Check:** `ping voron.local` answers, with your own hostname. If the `.local` name does not resolve, find the Pi's IP in your router's DHCP table.

Source: [MainsailOS first boot](https://docs.mainsail.xyz/mainsailos/getting-started/first-boot/)

---

### Step 12.5 — Reach Mainsail and open an SSH session

![LDO: Mainsail Machine page from another LDO kit; yours lists mainsail.cfg, moonraker.conf and a few add-on files, and no printer.cfg, at first](assets/remote/12-software/ldo-revd-mainsail-machine-page.png)
![Simulated printer: the Mainsail dashboard once a printer.cfg exists](assets/screens/mainsail-dashboard.png)
(no image of your own printer yet — simulated printer: your numbers differ)

**What you're looking at:** You open the printer's web page for the first time and log in to the Pi from a terminal. The first screenshot is Mainsail's **Machine** page from another LDO kit. Yours lists `mainsail.cfg`, `moonraker.conf` and a few add-on files such as `timelapse.cfg` ([src](https://github.com/mainsail-crew/MainsailOS/blob/3.0.0/modules/generic/54-timelapse)), and no `printer.cfg`. The second is the dashboard once a `printer.cfg` exists. Yours shows an error first.

**Parts:** none.

**Do:**

1. Open `http://voron.local` in a browser. Mainsail loads and reports a Klipper error, *"Unable to open config file printer.cfg"*. That is expected: MainsailOS ships no `printer.cfg`.
2. In a terminal on your laptop, run `ssh <youruser>@voron.local`.

**Check:** Mainsail's page loads, its error names the missing `printer.cfg`, and your SSH session lands at a shell prompt, the line where you type commands.

Replace all of `<youruser>`, angle brackets included, with the username you set in Imager.

Source: [LDO Rev D photo, Mainsail Machine page](https://raw.githubusercontent.com/MotorDynamicsLab/LDOVoron2/8270e8c/Images/WiringGuide/RevD/mainsail_machine.png) · [MainsailOS first boot](https://docs.mainsail.xyz/mainsailos/getting-started/first-boot/) · [Video: Part 9 @1:06:04](https://www.youtube.com/watch?v=dmNwxUm4oik&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=3964s)

---

### Step 12.6 — Update everything before you touch anything else

![Mainsail docs: the Update Manager on first boot, with Update all components at the bottom](assets/remote/12-software/mainsail-first-boot-update-manager.png)

**What you're looking at:** The screenshot, from the Mainsail docs, is the Update Manager: Moonraker's updater inside Mainsail. It runs now because each MCU's firmware (the program on each microcontroller board) has to be compiled from exactly the Klipper version the host ends up on.

**Parts:** none.

**Do:**

1. In Mainsail open **Machine**. The **Update Manager** panel sits at the bottom right of that page; click **Update all components** at the foot of the panel.
2. Let it finish, including the system packages. Reboot if it asks.

**Check:** Every row in the Update Manager reads up to date.

The Klipper version you end up with here is the version you must build the boards' firmware from in Steps 12.14 and 12.17. Update first, then flash: done the other way round, you will flash both boards again after the first update. [src](https://docs.mainsail.xyz/mainsailos/getting-started/first-boot/)

Source: [MainsailOS first boot](https://docs.mainsail.xyz/mainsailos/getting-started/first-boot/) · [Mainsail docs image `first-boot-update-manager.png`](https://github.com/mainsail-crew/docs/blob/e0b03f8/docs/images/mainsailos/first-boot-update-manager.png) (GPL-3.0) · [Video: Extras! @0:18:01](https://www.youtube.com/watch?v=0aPi1rBwDC0&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=1081s) (differs: BTT Octopus + separate Raspberry Pi; this kit is a Leviathan with the Pi mounted on it)

**You can now:** give a small computer an address that never moves, reach it from a laptop, and say why you update before you build.

Pause: ~15 min since the last pause — MainsailOS written, first boot done, the Pi is on the network and Mainsail answers on `voron.local`, and everything is updated. The printer is still unpowered. A good place to stop: nothing is half-flashed.

---

### Step 12.7 — Record the Klipper version you are building against

(no image — see text)

**Lesson 3 — Two halves that must match.** This session is about matching versions. Klipper runs as two halves, one on the Pi and one on each board, and they only work together if both come from the same version, so you write that version down before you build anything. You also add the touchscreen software, using the installer for that one job only, because a second install of software that is already there fights the first.

**What you're looking at:** Klipper comes in two halves that must match: a host program on the Pi and a small firmware on each microcontroller. `git describe` prints the exact version the host half is at, and both firmware builds must come from this working copy.

**Parts:** none.

**Do:** In SSH, run:

```bash
cd ~/klipper && git describe --tags --always --dirty
```

Write the string down, or paste it into your build notes. Every MCU firmware you build comes from this exact working copy.

**Check:** You have one version string, and `ls ~/printer_data/config/` shows `mainsail.cfg` and `moonraker.conf` but no `printer.cfg`.

**Helper:** Copies the version string into the build notes and reads it back, character by character.

If the host Klipper and a board's firmware were built from different commits (saved versions of the code), Klipper stops at connect with a *Command format mismatch* error naming the board at fault. [src](https://docs.mainsail.xyz/faq/klipper_errors/command-format-mismatch/)

Source: [Mainsail FAQ — command format mismatch](https://docs.mainsail.xyz/faq/klipper_errors/command-format-mismatch/) · [Klipper docs § Installation](https://www.klipper3d.org/Installation.html)

---

### Step 12.8 — Install KIAUH

(no image — see text)

**What you're looking at:** [KIAUH](16-glossary.md#k), the Klipper Installation And Update Helper, is a menu-driven installer for Klipper and the programs around it. MainsailOS has already installed everything it offers except KlipperScreen, so it is here for exactly one job.

**Parts:** none.

**Do:** In SSH, run:

```bash
sudo apt-get update && sudo apt-get install git -y
cd ~ && git clone https://github.com/dw-0/kiauh.git
./kiauh/kiauh.sh
```

The first `sudo` asks for the password you set in Imager. Nothing appears on the screen as you type it: type it and press Enter.

You land in KIAUH's main menu. Do **not** use it to install Klipper, Moonraker or Mainsail: MainsailOS already has them, and a second install will fight the first.

**Check:** KIAUH's status panel shows Klipper, Moonraker and Mainsail as already installed, and KlipperScreen as not installed.

Source: [KIAUH README](https://github.com/dw-0/kiauh) · [Video: Extras! @1:30:08](https://www.youtube.com/watch?v=0aPi1rBwDC0&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=5408s)

---

### Step 12.9 — Install KlipperScreen

![An older KIAUH's Installation menu, where KlipperScreen was option 5; current KIAUH lists it as 7](assets/remote/12-software/KIAUH_install_opt.png)

**What you're looking at:** KlipperScreen is the touchscreen front end: the same printer, driven from the 4.3" panel instead of a browser, running as a service beside Mainsail. The screenshot is an older KIAUH, where it was option 5; current KIAUH lists it as 7, so choose it by name.

**Parts:** none.

**Do:**

1. From KIAUH's main menu choose **Install** → **KlipperScreen**. Press Enter at each question: standalone service, then X11.
2. Confirm that Moonraker gained an `[update_manager KlipperScreen]` block in `~/printer_data/config/moonraker.conf`.
3. If it did not, add the block by hand from the KlipperScreen install docs and restart Moonraker.

**Check:** `systemctl status KlipperScreen` shows the service loaded. It will not display anything useful yet, because there is no `printer.cfg`.

The questions come from KlipperScreen's own install script ([src](https://github.com/KlipperScreen/KlipperScreen/blob/f35277519545ea9a7ec29fcebf0fbfd3882cdfb7/scripts/KlipperScreen-install.sh)). Older versions also asked about NetworkManager, the Pi's network service, and then rebooted the Pi; the current one skips that when NetworkManager is already installed, as on MainsailOS 3. If yours still asks, press Enter and log in again after the reboot. If that reboot lands before KIAUH has added the update block, step 3 puts it in by hand.

Source: [KlipperScreen installation](https://klipperscreen.github.io/KlipperScreen/Installation/) · [LDO BTT 4.3" screen guide](https://docs.ldomotors.com/en/guides/btt-43-rotate-guide) · [LDO wiring photo KIAUH_install_opt.png](https://raw.githubusercontent.com/MotorDynamicsLab/LDOVoron2/8270e8c/Images/WiringGuide/RevC/KIAUH_install_opt.png)

---

### Step 12.10 — Bring up the DSI panel and rotate it

![KlipperScreen docs: the home panel, as it should look the right way up](assets/remote/12-software/klipperscreen-main-panel.png)

**What you're looking at:** DSI is the Pi's display connection, where the touchscreen's ribbon plugs in. LDO's mount hangs the panel upside down. The kernel command line, read at boot, turns only the boot text; one X11 file turns KlipperScreen's picture and its touch.

**Parts:** none.

**Do:** Nothing plugs in yet: Ch 10 latches the panel. With the Pi still on the bench:

1. Confirm `display_auto_detect=1` is in `/boot/firmware/config.txt`, and add it if missing.
2. Run `sudo nano /boot/firmware/cmdline.txt` and add the first block below to the end of its single line, with no line break.
3. With `sudo nano`, save the second block as `/usr/share/X11/xorg.conf.d/90-monitor.conf`. Then reboot.

```
video=DSI-1:800x480@60,rotate=180
```

```
Section "Monitor"
    Identifier "DSI-1"
    Option "Rotate" "inverted"
EndSection

Section "InputClass"
    Identifier "libinput touchscreen catchall"
    MatchIsTouchscreen "on"
    MatchDevicePath "/dev/input/event*"
    Driver "libinput"
    Option "TransformationMatrix" "-1 0 1 0 -1 1 0 0 1"
EndSection
```

**Check:** `config.txt` carries `display_auto_detect=1`, `cmdline.txt` the `video=` line, `90-monitor.conf` exists, and the Pi still boots; the panel waits for Step 12.11.

The Raspberry Pi docs say the `rotate=` setting only turns the text console ([src](https://github.com/raspberrypi/documentation/blob/master/documentation/asciidoc/accessories/display/display_intro.adoc#with-the-kernel-command-line)). KlipperScreen draws through X11, which the 12.9 installer set up, so its picture is turned by the `"Monitor"` section from KlipperScreen's rotation page. Turning the picture does not turn touch: the `"InputClass"` section is the touch page's name-free form with its 180° matrix. Its device-name form needs the panel connected, which the bench Pi is not. [src](https://klipperscreen.github.io/KlipperScreen/Troubleshooting/Rotation/) · [src](https://klipperscreen.github.io/KlipperScreen/Troubleshooting/Touch_issues/)

Whether a tap lands where you touch is first tested at the touchscreen E-stop in Ch 13 (verify on bench). If it lands somewhere else, change only the nine numbers of the matrix to another one from that touch page, and reboot.

LDO's touchscreen guide tells you to edit `/boot/config.txt`, comment out `dtoverlay=vc4-fkms-v3d` and set `display_lcd_rotate=2`. That is the **legacy fake-KMS path**, an older display system. MainsailOS 3.x is built on a current Raspberry Pi OS: the boot partition is mounted at **`/boot/firmware/`**, and the display system is full KMS (`vc4-kms-v3d`), where `display_lcd_rotate` does nothing. LDO's guide inverts touch in both directions as well, the same 180° turn the matrix makes. Use the two blocks above. [src](https://klipperscreen.github.io/KlipperScreen/Troubleshooting/Rotation/) · [src](https://docs.ldomotors.com/en/guides/btt-43-rotate-guide)

Source: [KlipperScreen rotation](https://klipperscreen.github.io/KlipperScreen/Troubleshooting/Rotation/) · [KlipperScreen docs image `main_panel.png`](https://github.com/KlipperScreen/KlipperScreen/blob/3f08a9f/docs/img/panels/main_panel.png) (AGPL-3.0) · [KlipperScreen touch issues](https://klipperscreen.github.io/KlipperScreen/Troubleshooting/Touch_issues/) · [LDO BTT 4.3" screen guide](https://docs.ldomotors.com/en/guides/btt-43-rotate-guide)

**You can now:** explain why the host and the board firmware must come from one version, and record that version so you can prove it later.

Pause: ~20 min since the last pause — KIAUH and KlipperScreen installed, the DSI auto-detect line and the three rotation settings in place for the panel 12.11 will show, and the Klipper version you are building against is written down. The Pi boots and answers on the network; there is no screen on the bench yet.

---

### Step 12.21 — Download the correct config file

![Simulated printer: Mainsail's Config Files list; yours shows printer-350.cfg here, and printer.cfg only from 12.14](assets/screens/mainsail-machine-config-files.png)
(no image of your own printer yet — simulated printer: your numbers differ)

**Lesson 4 — How a config file switches things on.** You read and edit a config file here. Klipper reads it as plain text: a name in square brackets starts a section, and a line that begins with a hash is a comment it skips, so setting this machine's size means removing hashes in exactly the right places. Because Klipper quietly accepts a repeated setting and keeps the last one, you check each edit by counting the live lines rather than trusting your eye.

**What you're looking at:** `printer.cfg` is the one text file that describes this machine to Klipper: which pin drives which motor, what shape the bed is, and what every heater, sensor and fan is. LDO publishes one per kit version: the `-sbv2` one is for Rev D+, and the wiring guide links the wrong one.

**Parts:** none.

**Do:** Still on the bench Pi, download **`leviathan-printer-rev-d-sbv2.cfg`** and save it as `printer-350.cfg`, from the pinned raw URL below: a GitHub `blob/` page would save as a web page instead. The name keeps 12.14's test file off your edits until 12.23 renames it.

```bash
wget -O ~/printer_data/config/printer-350.cfg \
  https://raw.githubusercontent.com/MotorDynamicsLab/LDOVoron2/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg
grep -c 'nhk:PB8' ~/printer_data/config/printer-350.cfg
grep -c gpio ~/printer_data/config/printer-350.cfg
```

**Check:** The first `grep` prints **1** and the second **0**, and the file appears as `printer-350.cfg` on Mainsail's **Machine** page.

A `0` then `20` means you fetched the Rev D (RP2040) file: run the `wget` again with the `-sbv2` name.

Before the kit arrives, you can make the edits of 12.22 and 12.24–12.36 in a text editor on a laptop copy of the pinned file, then copy it here as `printer-350.cfg` and run the checks.

The Rev D wiring guide's "pre-made configuration file" link points at `leviathan-printer-rev-d.cfg`, the config for the **RP2040** toolboard. Every `nhk:` pin in it is wrong for your board, and it defines a `[temperature_sensor nh_temp]` on a pin the V2 does not have. Do not add that section back (survey §4.1 ①, §4.3). [src](https://github.com/MotorDynamicsLab/LDOVoron2/blob/main/Firmware/README.md)

Source: [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg) · [LDOVoron2 `Firmware/README.md`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/README.md) · [Video: Part 9 @2:35:54](https://www.youtube.com/watch?v=dmNwxUm4oik&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=9354s) (differs: BTT Octopus + separate Raspberry Pi; this kit is a Leviathan with the Pi mounted on it)

---

### Step 12.22 — Add the Mainsail include at the top of `printer.cfg`

![Simulated printer: Mainsail's editor with line 1 reading include mainsail.cfg](assets/screens/mainsail-editor-include.png)
(no image of your own printer yet — simulated printer: your numbers differ)

**What you're looking at:** An `[include]` line pulls another config file in at that point. `mainsail.cfg` is already on the card and supplies the sections and macros (named command scripts) the web interface needs: virtual SD card, display status, pause, resume and cancel.

**Parts:** none.

**Do:**

1. In Mainsail, open **Machine** and open `printer-350.cfg` in the editor. It is already on the Pi, so there is nothing to upload.
2. Add this one line at the very top, above the header comments, and press **Save**:

```ini
[include mainsail.cfg]
```

**Check:** `printer-350.cfg` sits next to `mainsail.cfg` and `moonraker.conf` in the config list, and its line 1 is the include.

Mainsail needs `[virtual_sdcard]`, `[display_status]`, `[pause_resume]` and the `PAUSE`/`RESUME`/`CANCEL_PRINT` macros, and `mainsail.cfg` bundles all six. Do not edit `mainsail.cfg` itself: it is a read-only include. If you need to change it, override it later with a `_CLIENT_VARIABLE` macro in `printer.cfg`. [src](https://docs.mainsail.xyz/configuration/mainsail-cfg/)

Source: [Mainsail `mainsail.cfg`](https://docs.mainsail.xyz/configuration/mainsail-cfg/) · [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L1-17)

---

### Step 12.24 — 350 mm: `[stepper_x]` and `[stepper_y]`

![Simulated printer: Mainsail's editor at stepper_x, the 350 pair live and the 250 and 300 pairs commented](assets/screens/mainsail-editor-stepper-x-350.png)
(no image of your own printer yet — simulated printer: your numbers differ)

**What you're looking at:** A `[stepper_x]` section describes one axis motor and its limit switch: how far one turn of the motor moves the axis, how finely the driver divides each step, which pin the endstop switch is on, and where the axis ends. LDO's kit config ships all three build sizes commented out, turned off by a leading hash so Klipper ignores them ([src](https://github.com/MotorDynamicsLab/LDOVoron2/blob/main/Firmware/leviathan-printer-rev-d-sbv2.cfg)).

**Parts:** none.

**Do:** In **both** `[stepper_x]` and `[stepper_y]`, uncomment the 350 pair by deleting its leading hashes, and leave the 250 and 300 pairs commented. Here is `[stepper_x]` after the edit. Make the same change in `[stepper_y]`, but leave its pins alone: they differ from X's.

```ini
##  B Stepper - Left
##  Connected to HV STEPPER 0
##  Endstop connected to X-ENDSTOP
[stepper_x]
step_pin: PB10
dir_pin: !PB11
enable_pin: !PG0
rotation_distance: 40
microsteps: 32
full_steps_per_rotation:400  #set to 200 for 1.8 degree stepper
endstop_pin: PC1
position_min: 0
##--------------------------------------------------------------------

##  Uncomment below for 250mm build
#position_endstop: 250
#position_max: 250

##  Uncomment for 300mm build
#position_endstop: 300
#position_max: 300

##  Uncomment for 350mm build
position_endstop: 350        # CHANGED — uncommented for 350
position_max: 350            # CHANGED — uncommented for 350

##--------------------------------------------------------------------
homing_speed: 25   #Max 100
homing_retract_dist: 5
homing_positive_dir: true
```

**Check:** Exactly two live `position_endstop`/`position_max` pairs sit in the file's X and Y sections, one per stepper.

Klipper's config reader is not strict: a second live `position_max` in the same section is silently accepted, and the *last* one wins.

Because the kit config ships with **every** build size commented out, this is the first of six places that need the 350 lines uncommented (survey §4.4 #15).

Source: [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L47-132) · [Klipper docs § stepper](https://www.klipper3d.org/Config_Reference.html#stepper)

---

### Step 12.25 — 350 mm: `[stepper_z]`

(no image — see text)

**What you're looking at:** In the Z section, `position_max` is how high the gantry may be driven. It is 330 rather than 350 because the gantry runs out of frame before it runs out of nominal build height. `position_endstop` here is a placeholder: Ch 13 measures the real value and `SAVE_CONFIG` writes it into the file.

**Parts:** none.

**Do:** Uncomment the 350 line only. Z max is **330**, not 350: the gantry cannot reach the last 20 mm.

```ini
position_endstop: -0.5
##--------------------------------------------------------------------

##  Uncomment below for 250mm build
#position_max: 230

##  Uncomment below for 300mm build
#position_max: 280

##  Uncomment below for 350mm build
position_max: 330            # CHANGED — uncommented for 350

##--------------------------------------------------------------------
position_min: -5
homing_speed: 8
second_homing_speed: 3
homing_retract_dist: 3
```

**Check:** `position_max: 330` is live and `position_endstop: -0.5` is untouched. That is the placeholder `Z_ENDSTOP_CALIBRATE` overwrites in Ch 13 through `SAVE_CONFIG`.

Source: [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L133-235) · [Klipper docs § stepper](https://www.klipper3d.org/Config_Reference.html#stepper)

---

### Step 12.26 — 350 mm: `[quad_gantry_level]`

(no image — see text)

**What you're looking at:** [QGL](16-glossary.md#q), quad gantry level, probes four points and drives each of the four Z motors on its own until the gantry is parallel to the bed. `gantry_corners` says where the gantry's pivot points are and `points` says where to probe; both are specific to a 350.

**Parts:** none.

**Do:** Uncomment the 350 `gantry_corners` and `points` blocks. Both keys need the coordinate lines under them uncommented too, and the indentation must survive.

```ini
[quad_gantry_level]

#--------------------------------------------------------------------
##  Gantry Corners for 250mm Build
##  Uncomment for 250mm build
#gantry_corners:
#   -60,-10
#   310, 320
##  Probe points
#points:
#   50,25
#   50,175
#   200,175
#   200,25

##  Gantry Corners for 300mm Build
##  Uncomment for 300mm build
#gantry_corners:
#   -60,-10
#   360,370
##  Probe points
#points:
#   50,25
#   50,225
#   250,225
#   250,25

##  Gantry Corners for 350mm Build
##  Uncomment for 350mm build
gantry_corners:              # CHANGED — uncommented for 350
   -60,-10                   # CHANGED
   410,420                   # CHANGED
##  Probe points
points:                      # CHANGED — uncommented for 350
   50,25                     # CHANGED
   50,275                    # CHANGED
   300,275                   # CHANGED
   300,25                    # CHANGED

#--------------------------------------------------------------------
speed: 100
horizontal_move_z: 10
retries: 5
retry_tolerance: 0.0075
max_adjust: 10
```

**Check:** `gantry_corners` has exactly two coordinate lines and `points` exactly four, all indented by three spaces.

Klipper stops with a clear error if a coordinate line loses its indent, so a bad edit here fails at Step 12.37 instead of slipping through silently.

Source: [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L471-524) · [Klipper docs § quad_gantry_level](https://www.klipper3d.org/Config_Reference.html#quad_gantry_level) · [Video: Part 9 @1:24:59](https://www.youtube.com/watch?v=dmNwxUm4oik&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=5099s)

---

### Step 12.27 — 350 mm: resonance probe point and the G32 homing end position

(no image — see text)

**What you're looking at:** `[resonance_tester]` names the spot on the bed where Ch 14's accelerometer (vibration sensor) measurements are taken. `G32` is the macro that homes (drives each axis to its switch to find zero), runs QGL and homes again; its last move parks the toolhead over the bed centre. Both carry fixed coordinates that only make sense for one build size.

**Parts:** none.

**Do:** Uncomment two more 350 blocks, which the survey's checklist does not mention. First in `[resonance_tester]`:

```ini
[resonance_tester]
accel_chip: adxl345
accel_per_hz: 100
sweeping_accel: 400
sweeping_period: 0
##--------------------------------------------------------------------
## Uncomment below for 350mm build
probe_points:                # CHANGED — uncommented for 350
    175, 175, 20             # CHANGED
##--------------------------------------------------------------------
```

and then in `[gcode_macro G32]`:

```ini
[gcode_macro G32]
gcode:
    SAVE_GCODE_STATE NAME=STATE_G32
    G90
    G28
    QUAD_GANTRY_LEVEL
    G28
    ##  Uncomment for for your size printer:
    #--------------------------------------------------------------------
    ##  Uncomment for 350mm build
    G0 X175 Y175 Z30 F3600   ; CHANGED — uncommented for 350
    #--------------------------------------------------------------------
    RESTORE_GCODE_STATE NAME=STATE_G32
```

**Check:** Each command below prints the number in its comment. Count only live lines: the still-commented 250/300 blocks do not count.

```bash
cd ~/printer_data/config
grep -c '^position_max: 350' printer-350.cfg        # 2  (stepper_x, stepper_y)
grep -c '^position_max: 330' printer-350.cfg        # 1  (stepper_z)
grep -c '^points:' printer-350.cfg                  # 1  (quad_gantry_level)
grep -c '^probe_points:' printer-350.cfg            # 1  (resonance_tester)
grep -c '^    G0 X175 Y175 Z30' printer-350.cfg     # 1  (G32)
```

Expect `2 / 1 / 1 / 1 / 1`. A `0` means a block is still commented; a `2` where `1` is expected means a second size was uncommented as well. Run after 12.36, the last line prints 2, because `PRINT_START` repeats the same move.

The config header calls this *"Homing end position — `[gcode_macro G32]` section"*. This kit does **not** use a `[homing_override]` block: homing behaviour lives in `[safe_z_home]` (Step 12.33) and this G32 macro. Do not add a `[homing_override]`: a wrong one drives the nozzle into the bed. [src](https://github.com/MotorDynamicsLab/LDOVoron2/blob/main/Firmware/leviathan-printer-rev-d-sbv2.cfg)

Source: [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L418-440) · [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L601-620) · [Klipper docs § resonance_tester](https://www.klipper3d.org/Config_Reference.html#resonance_tester)

---

### Step 12.28 — Verify the 0.9° A/B motor setting

(no image — see text)

**What you're looking at:** `full_steps_per_rotation` is how many full steps the motor takes per turn. The A/B motors are 0.9° motors at 400 steps; the Z and extruder motors are 1.8° motors at 200. Nothing warns you if this is wrong: every X and Y dimension comes out doubled or halved.

**Parts:** none.

**Do:** Confirm, but do not change, that `[stepper_x]` and `[stepper_y]` both read:

```ini
full_steps_per_rotation:400  #set to 200 for 1.8 degree stepper
```

and that `[extruder]` reads `full_steps_per_rotation: 200`.

**Check:** X and Y read 400, the extruder 200, and none of the four `[stepper_z*]` sections has a `full_steps_per_rotation` line: they inherit the 200 default.

The Rev D+ A/B motors are `LDO-42STH48-2004MAH(VRN)`, **0.9°**, which is 400 full steps per turn. The Z motors (`LDO-42STH48-2004AC(VRN)`) and the extruder motor (`LDO-36STH20-1004AHG(VRN)`) are 1.8°. LDO already sets this correctly in the `-sbv2` config. The value is on this checklist only because it is the one thing that silently halves or doubles every X/Y dimension if someone "fixes" it. [src](https://web.archive.org/web/20260630002705/https://docs.ldomotors.com/en/voron/voron2/350_BOM/Rev_D+)

Source: [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L47-132) · [LDO Rev D+ 350 BOM](https://web.archive.org/web/20260630002705/https://docs.ldomotors.com/en/voron/voron2/350_BOM/Rev_D+)

**You can now:** switch a setting on or off in a config file, and prove the edit by counting the live lines.

Pause: ~25 min since the last pause — still on the bench: `printer-350.cfg` is the `-sbv2` file with the Mainsail include, every 350 mm dimension is set (X/Y/Z limits, QGL corners, resonance point, G32 end position) and the 0.9° A/B motor setting verified. Save, do not restart: Klipper does not read this file until 12.23, so Mainsail's missing-`printer.cfg` error is expected.

---

### Step 12.29 — Probe: Omron active, Klicky written but commented

(no image — see text)

**Lesson 5 — Describe the part you actually have.** The software has to be told about the real parts: which probe is live, which temperature sensor sits in the hotend, which kind of fan each port drives. The skill is matching every description to the part on the machine, because a wrong one rarely fails loudly: a wrong sensor type gives a believable but false temperature.

**What you're looking at:** A `[probe]` section describes what the machine uses to measure bed height. This kit has two: the Omron [inductive probe](16-glossary.md#i), used for gantry levelling only, and the Klicky, a dockable microswitch probe. Klipper allows exactly one live `[probe]`, so the unused one is parked as commented text.

**Parts:** none.

**Do:** The kit ships both probes. Build it stock: the Omron inductive probe for QGL only, the LDO nozzle probe for Z0 (the bed's zero height), and the Klicky parts bagged. Replace the `[probe]` section with the block below, which keeps LDO's live values and parks a Klicky block beside them:

```ini
[probe]
##  Inductive Probe (Omron) — ACTIVE
##  Connected to PROBE on the Nitehawk-SB V2 (the Leviathan's Z-PROBE header stays empty)
##  This probe is not used for Z height, only Quad Gantry Leveling
pin: nhk:PC15
x_offset: 0
y_offset: 25.0
z_offset: 0
speed: 10.0
samples: 3
samples_result: median
sample_retract_dist: 3.0
samples_tolerance: 0.006
samples_tolerance_retries: 3

##  ---- Klicky alternative — NOT ACTIVE ----------------------------------
##  Comment out the [probe] block above before uncommenting this one.
##  Klicky also needs the klicky-probe macro set, a printed dock, and its own
##  attach/dock sequence inside QUAD_GANTRY_LEVEL. On the toolhead PCB the
##  Klicky cable goes to the same PROBE port, but the 24V pin is not connected.
##  Confirm the sense of the switch with QUERY_PROBE before ANY Z move: if it
##  reports TRIGGERED with the probe off the dock, add a leading "!" to the pin.
#[probe]
#pin: ^nhk:PC15             # (verify on bench) — microswitch needs a pull-up
#x_offset: 0                # (verify on bench) — depends on your dock/mount
#y_offset: 19.75            # (verify on bench) — klicky default, measure yours
#z_offset: 6.42             # (verify on bench) — set by PROBE_CALIBRATE
#speed: 10.0
#samples: 3
#samples_result: median
#sample_retract_dist: 3.0
#samples_tolerance: 0.006
#samples_tolerance_retries: 3
```

**Check:** Exactly one live `[probe]` section is left: `grep -c '^\[probe\]' printer-350.cfg` returns 1.

The PROBE port on the Nitehawk-SB **V2** is a 3-pin **JST-PH2.0**. LDO's V2 change list says the Probe, TH0 and XY endstop ports moved from JST-XH2.5 to JST-PH2.0, so a short lead (pigtail) crimped to XH2.5 will not fit (survey §4.1 ③). The fibreglass tape goes on the **front and sides** of the Omron only, never the back or bottom, or it will not sense. [src](https://docs.ldomotors.com/en/Toolboard/nitehawk-sb-v2) · [src](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d) · [src](https://github.com/MotorDynamicsLab/Nitehawk-SB-V2)

Source: [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L308-326) · [Klipper docs § probe](https://www.klipper3d.org/Config_Reference.html#probe) · [Nitehawk-SB V2 doc § Port and pin definitions](https://docs.ldomotors.com/en/Toolboard/nitehawk-sb-v2#port-and-pin-definitions) · [Video: More Extras! @3:24:00](https://www.youtube.com/watch?v=D_44fDp9xt8&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=12240s) (differs: Euclid probe (Klicky fitted later, Part 11); this kit uses the Omron inductive probe + LDO nozzle probe, Klicky bagged)

---

### Step 12.30 — Hotend: E3D Revo HF

(no image — see text)

**What you're looking at:** The `[extruder]` section carries both the hotend heater and its temperature sensor. `sensor_type` names the thermistor's resistance curve, and `pullup_resistor` the fixed resistor on the board it is measured against. Get either wrong and the printer reads a believable but false temperature.

**Parts:** none.

**Do:** Confirm that the `[extruder]` heater and sensor block matches your hotend. For the kit's Revo HF, LDO's shipped values are already correct, so check them rather than edit:

```ini
heater_pin: nhk:PA7
## Check what thermistor type you have.
sensor_type: ATC Semitec 104NT-4-R025H42G   # correct for the Revo 60 W 104NT HeaterCore
sensor_pin: nhk:PB12
pullup_resistor: 2200                        # Nitehawk TH0 port has 2k2 pull-ups
min_temp: 10
max_temp: 270                                # Revo HF core is rated 300 C; 270 is LDO's cap
max_power: 1.0
min_extrude_temp: 170
control = pid
pid_kp = 26.213
pid_ki = 1.304
pid_kd = 131.721
```

**Check:** `sensor_type` reads `ATC Semitec 104NT-4-R025H42G` and `pullup_resistor: 2200` is present. Leave the PID values alone: `PID_CALIBRATE HEATER=extruder TARGET=245` in Ch 13 replaces them.

E3D publishes the Revo 60 W 104NT HeaterCore as *Thermistor Type: Semitec 104NT-4-R025H42G*, *Klipper Setting: "ATC Semitec 104NT-4-R025H42G"*, *60W*, *Max Printing Temperature: 300°C*. Use the Revo's **integrated** thermistor lead into TH0; the loose Semitec 104NT in the kit bag is a spare. [src](https://e3d-online.com/pages/revo-support-60w-104nt-heatercore)

⚠ **Rev D+ / LDO:** the wiring guide says the TH0 connector is *"JST-XH2.5 two pin"*. On the V2 board it is **JST-PH2.0** (survey §4.1 ③). The heater screw terminal and the E0508 ferrule spec are unchanged. If you fitted a Rapido HF instead of the Revo, its thermistor is a different part: check `sensor_type` against its datasheet again before power-up. [src](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d)

Source: [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L236-287) · [Klipper docs § extruder](https://www.klipper3d.org/Config_Reference.html#extruder) · [E3D Revo 60 W heatercore / 104NT thermistor](https://e3d-online.com/pages/revo-support-60w-104nt-heatercore)

---

### Step 12.31 — Bed heater and chamber sensor

(no image — see text)

**What you're looking at:** `[heater_bed]` is the SSR output and the bed thermistor you wired in Ch 10. `[temperature_sensor chamber_temp]` is a sensor with no heater attached, so it only reports. `max_power: 0.6` deliberately limits how hard the 355 mm heat pad is driven.

**Parts:** none.

**Do:** Check the values in these two sections of your file, but do not edit them. The comments in the block below are ours, so the comments in your file read differently:

```ini
[heater_bed]
##  SSR Pin - HEATBED
##  Thermistor - TH1
heater_pin: PG11
sensor_type: ATC Semitec 104NT-4-R025H42G
sensor_pin: PA2
pullup_resistor: 2200                  # Leviathan thermistor ports are 2k2
max_power: 0.6
min_temp: 0
max_temp: 120
control: pid
pid_kp: 58.437
pid_ki: 2.347
pid_kd: 363.769

[temperature_sensor chamber_temp]
## Chamber Temperature — plugs into the CT port on the toolhead PCB
sensor_type: ATC Semitec 104NT-4-R025H42G
sensor_pin: nhk:PB2
min_temp: 0
max_temp: 100
gcode_id: chamber_th
```

**Check:** Mainsail's temperature panel, after Step 12.37, shows **bed** and **chamber** within about 2 °C of room temperature.

If the chamber reads wrong while the bed and hotend read correctly, suspect the CT port's pull-up resistor. LDO's board-level config for that port specifies `pullup_resistor: 4700`, Klipper's default, which is why the kit config leaves the line out. Add an explicit value only if the reading is wrong.

Keep `ATC Semitec 104NT-4-R025H42G` for the chamber: LDO's firmware notes say the kit changed to that external thermistor at Rev C ([src](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/README.md)). LDO's board-level `nitehawk-sbv2.cfg` says `Generic 3950`, but lists that line among the things to change or check for your own part. Both read alike at room temperature, so the check above cannot tell them apart: if your thermistor or its bag is marked 3950, change the name `(verify on bench)`. A 3950 read as a 104NT would read a few degrees low in the 45–60 °C chamber range, by our own estimate. [src](https://github.com/MotorDynamicsLab/Nitehawk-SB-V2/blob/42ae497/Configs/nitehawk-sbv2.cfg)

`max_power: 0.6` on the bed is deliberate: a 355×355 heat pad at full power warps the plate. Do not raise it. The Leviathan README specifies *"4x Thermistor ports with 2k2 ohm pullup resistors"*, which is where the bed's `2200` comes from. [src](https://github.com/MotorDynamicsLab/Leviathan) · [src](https://github.com/MotorDynamicsLab/Nitehawk-SB-V2/blob/master/Configs/nitehawk-sbv2.cfg)

Source: [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L288-307) · [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L441-454) · [Klipper docs § heater_bed](https://www.klipper3d.org/Config_Reference.html#heater_bed) · [Nitehawk-SB V2 `nitehawk-sbv2.cfg`](https://github.com/MotorDynamicsLab/Nitehawk-SB-V2/blob/42ae497/Configs/nitehawk-sbv2.cfg)

---

### Step 12.32 — Fans and lighting: Nevermore, COB strips, bay fans

![LDO Rev D: fan and LED strip connections](assets/remote/12-software/ldo-revd-s7-fans-wired.jpg)

**What you're looking at:** Klipper has four kinds of fan section, and the difference between them is the point of this step. `[fan]` is the part-cooling fan the slicer controls, `[heater_fan]` runs by itself whenever its heater is on, `[controller_fan]` follows the stepper motors and the bed, and `[fan_generic]` is one a macro can command directly.

**Parts:** none.

**Do:** The kit's mainboard fan and LED mapping, from the wiring guide's own table, is **PCB Fan → FAN2/PF7**, **LED Strip → LED-Strip/PE6** and **Filter Fan → FAN3/PF9**. Note what LDO's config calls FAN3 and what is actually plugged into it, then edit as follows:

```ini
[fan]
##  Print Cooling Fan - FAN0 (toolhead, 5015 blower on fan adapter P4)
pin: nhk:PA15
##tachometer_pin: nhk:PD2
kick_start_time: 0.5
off_below: 0.10

[heater_fan hotend_fan]
##  Hotend Fan - FAN1 (toolhead, 4010 axial on fan adapter P2)
pin: nhk:PD0
#tachometer_pin: nhk:PD1
max_power: 1.0
kick_start_time: 0.5
heater: extruder
heater_temp: 50.0

[controller_fan controller_fan]
##  Electronics bay fans — 2x 6020 joined by the 3x2 splicer PCB. FAN2 / "PCB FAN"
pin: PF7
##tachometer_pin: PF6
kick_start_time: 0.5
heater: heater_bed

##  ---- REPLACES LDO's [heater_fan exhaust_fan] ---------------------------
##  FAN3 is labelled "FILTER FAN" in the harness and feeds the Nevermore
##  Micro V5 Duo. LDO's stock config declares it as a [heater_fan] slaved to
##  the bed at 60 C, which cannot be commanded from the slicer or a macro.
##  fan_generic lets PRINT_START run it for the materials that need filtering
##  and PRINT_END run it on for a scrub afterwards (the macros come at 12.36).
[fan_generic nevermore]                # CHANGED — was [heater_fan exhaust_fan]
pin: PF9
max_power: 1.0
shutdown_speed: 0.0
kick_start_time: 5.0

##  ---- LDO stock, kept for reference — NOT ACTIVE -----------------------
#[heater_fan exhaust_fan]
#pin: PF9
#max_power: 1.0
#shutdown_speed: 0.0
#kick_start_time: 5.0
#heater: heater_bed
#heater_temp: 60
#fan_speed: 1.0

## Chamber Lighting — 2x COB strips joined by the 2x3 splitter PCB, LED-STRIP port
[output_pin caselight]
pin: PE6
pwm: true
hardware_pwm: False
value: 0.20                   # startup brightness
shutdown_value: 0
#value:1                      # CHANGED — commented out; see note below
cycle_time: 0.00025
```

**Check:** `grep -c '^\[heater_fan exhaust_fan\]' printer-350.cfg` returns 0, `grep -c '^\[fan_generic nevermore\]' printer-350.cfg` returns 1, and `[output_pin caselight]` contains exactly one live `value:` line.

LDO's caselight section sets `value` **twice**: `value: 0.20` and then `value:1`. Klipper reads its config with `RawConfigParser(strict=False)`, so duplicate keys are accepted silently and the **last one wins**. The COB strips then come up at full brightness on every boot, and the 0.20 you thought you set does nothing. The same duplicate is in LDO's Leviathan-repo configs, so it is not a copying mistake in your file. [src](https://github.com/Klipper3d/klipper/blob/master/klippy/configfile.py)

The stock exhaust-filter fan is **not included** in the Rev D kit, so nothing else wants FAN3. The Nevermore Micro V5 Duo is built in Ch 11 and is the only thing on that port. [src](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d)

Source: [LDO Rev D photo S7 fans wired](https://raw.githubusercontent.com/MotorDynamicsLab/LDOVoron2/8270e8c/Images/WiringGuide/RevD/S7_fan.jpg) · [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L327-410) · [Klipper docs § fan](https://www.klipper3d.org/Config_Reference.html#fan) · [LDO wiring guide § Connecting the fans and the LED strip](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#connecting-the-fans-and-the-led-strip) · [Video: Extras! @4:00:25](https://www.youtube.com/watch?v=0aPi1rBwDC0&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=14425s)

**You can now:** explain why the config must name the exact part fitted, and tell a fan the slicer controls from one that runs by itself whenever its heater is on.

Pause: ~15 min since the last pause — probe, hotend, bed, chamber sensor, fans and lighting are all declared in `printer-350.cfg`, saved. Nothing checks it until 12.37; the printer itself is still unpowered.

---

### Step 12.33 — Z endstop: leave `safe_z_home` deliberately unreachable

![Top view: -10,-10 lies outside the 0 to 350 travel, the nozzle-probe pin near the rear edge, and a bed-centre guess with no pin under it](assets/diagrams/1206-safe-z-home.svg)

**Lesson 6 — A refusal is a safety catch.** The safest value is sometimes one the machine will refuse. The spot the toolhead moves to before it homes Z is left outside the machine's travel on purpose, so Klipper stops with an error instead of driving the nozzle down where there is nothing to touch, and a plausible guess would be worse than no value. The start macro follows a related rule: let the machine warm through before you measure it, because a machine still expanding will not level the same way twice.

**What you're looking at:** `[safe_z_home]` is the XY position the toolhead moves to before homing Z, which here must be right over the nozzle-probe pin. The shipped `-10,-10` sits outside the machine's travel limits on purpose, so Klipper refuses the move instead of guessing.

**Parts:** none.

**Do:** Do **not** guess the nozzle-probe coordinates. Leave the section as LDO ships it and add a marker:

```ini
[safe_z_home]
##  XY Location of the Z Endstop Switch
##  Update -10,-10 to the XY coordinates of your endstop pin
##  after going through the "Z Endstop Pin Location Definition" step.
home_xy_position:-10,-10      # TODO Ch 13 — measured on the machine, NOT a 350 preset
speed:100
z_hop:10
```

**Check:** `home_xy_position` still reads `-10,-10`, and you understand that `G28 Z` will fail in Ch 13 with **"Move out of range"** until you replace it.

`-10,-10` is outside `position_min: 0` for both X and Y, so Klipper refuses the move instead of trying it. That refusal *is* the safety interlock. Putting in a plausible-looking value, bed centre for example, makes `G28 Z` drive the nozzle down where there is no pin, into the build plate. The LDO nozzle probe's real XY position is read off the machine on the startup wizard's *Z Endstop* page in Ch 13. [src](https://docs.vorondesign.com/build/startup/) · [src](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d)

Source: [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L458-470) · [Klipper docs § safe_z_home](https://www.klipper3d.org/Config_Reference.html#safe_z_home) · [Voron startup wizard](https://docs.vorondesign.com/build/startup/)

---

### Step 12.34 — Add a `[bed_mesh]` section

(no image — see text)

**What you're looking at:** A [bed mesh](16-glossary.md#b) is a grid of measured bed heights that Klipper applies as a small Z correction while printing, to make up for a bed that is not perfectly flat. `mesh_min`/`mesh_max` are **probe** coordinates, not nozzle coordinates, and `zero_reference_position` pins the mesh to one point.

**Parts:** none.

**Do:** There is **no `[bed_mesh]` anywhere in the LDO config**, so you write one. Add this block anywhere above the macros; next to `[quad_gantry_level]` reads well:

```ini
#####################################################################
#   Bed Mesh  — ADDED, not present in the LDO config
#####################################################################

[bed_mesh]
speed: 300
horizontal_move_z: 10
##  mesh_min / mesh_max are PROBE coordinates, not nozzle coordinates.
##  The Omron sits at y_offset +25, so the toolhead goes to (X, Y-25):
##  mesh_min Y 40 -> toolhead Y 15;  mesh_max Y 310 -> toolhead Y 285. Both legal.
##  40/310 and 175,175 are the Voron docs' sample values for a 350 (Secondary Printer Tuning).
mesh_min: 40, 40
mesh_max: 310, 310
probe_count: 7, 7
algorithm: bicubic
##  Z0 comes from the nozzle-probe endstop, and [probe] z_offset is 0 because
##  the Omron is a QGL-only probe. Without a zero reference the whole mesh
##  would be offset by the Omron's trigger height. Pin it to bed centre:
zero_reference_position: 175, 175
fade_start: 1.0
fade_end: 10.0
fade_target: 0
adaptive_margin: 5
```

**Check:** `[bed_mesh]` reads `mesh_min: 40, 40`, `mesh_max: 310, 310` and `zero_reference_position: 175, 175`.

`zero_reference_position` is not optional here, because `[probe] z_offset: 0`: LDO's own comment says *"This probe is not used for Z height, only Quad Gantry Leveling"*. A mesh built with an uncalibrated probe carries the probe's trigger height as a constant offset on every point. `zero_reference_position` subtracts the mesh value at the named point from the whole mesh, which makes it purely relative and safe to apply on top of a nozzle-probe Z0. [src](https://www.klipper3d.org/Config_Reference.html#bed_mesh)

7×7 with `[probe] samples: 3` is 147 probes and takes a while. Use `BED_MESH_CALIBRATE SAMPLES=2` for routine meshes, and `ADAPTIVE=1` (as PRINT_START does below) to mesh only the area the print actually covers, which is what makes a mesh before every print practical on a 350 (survey §4.4 #15). [src](https://www.klipper3d.org/G-Codes.html#bed_mesh_calibrate)

Where the other values come from: `mesh_min`, `mesh_max` and `zero_reference_position` are the Voron docs' sample for a 350. That sample probes `5,5` and starts the fade at `0.6`; the 7×7 grid here is our choice, denser on a big bed and odd, so one point lands on the centre. `fade_start: 1.0` is Klipper's default, `fade_target: 0` makes the fade converge on the homed Z, as Klipper's reference says, and `adaptive_margin: 5` probes 5 mm around the printed objects. [src](https://docs.vorondesign.com/tuning/secondary_printer_tuning.html) · [src](https://www.klipper3d.org/Config_Reference.html#bed_mesh)

Source: [Klipper docs § bed_mesh](https://www.klipper3d.org/Config_Reference.html#bed_mesh) · [Klipper docs § BED_MESH_CALIBRATE](https://www.klipper3d.org/G-Codes.html#bed_mesh_calibrate)

---

### Step 12.35 — Add `[input_shaper]` and `[exclude_object]`

(no image — see text)

**What you're looking at:** [Input shaping](16-glossary.md#i) is Klipper's anti-ringing filter, fitted to the machine's measured resonance in Ch 14; the empty section here gives those numbers somewhere to land. `[exclude_object]` is what lets you cancel one failed part mid-print without abandoning the rest of the plate.

**Parts:** none.

**Do:** Add both. `[input_shaper]` goes in as a switched-off placeholder so Ch 14 has somewhere to write:

```ini
#####################################################################
#   Input shaper  — ADDED, placeholder. Values come from Ch 14.
#####################################################################

[input_shaper]
##  Leave both frequencies commented until you have run SHAPER_CALIBRATE
##  on a machine that has already produced a good first print (survey §3.3).
##  The ADXL345 is on the toolboard; [resonance_tester] is already configured.
#shaper_freq_x: 0
#shaper_freq_y: 0
#shaper_type: mzv

#####################################################################
#   Object exclusion  — ADDED
#####################################################################

[exclude_object]
```

**Check:** Both sections are in the file. Klipper accepts a bare `[input_shaper]` with no frequencies as a valid "shaping disabled" state, not an error, and `[exclude_object]` takes no parameters.

For cancel-object to work, the G-code needs object labels. The Core One print presets the Voron profile uses at 13.41 already set **Output options → Label objects → Firmware-specific**, which PrusaSlicer writes as `EXCLUDE_OBJECT_DEFINE` under the Klipper flavour. There is nothing to do in Moonraker; 13.41's Check confirms it. [src](https://www.klipper3d.org/Config_Reference.html#input_shaper) · [src](https://moonraker.readthedocs.io/en/latest/configuration/)

Source: [Klipper docs § input_shaper](https://www.klipper3d.org/Config_Reference.html#input_shaper) · [Klipper docs § exclude_object](https://www.klipper3d.org/Config_Reference.html#exclude_object) · [Moonraker configuration](https://moonraker.readthedocs.io/en/latest/configuration/)

---

### Step 12.36 — Replace `PRINT_START` with a skeleton that waits on the chamber

(no image — see text)

**What you're looking at:** `PRINT_START` is the macro the slicer calls at the top of every print. It holds the warm-up sequence: home, heat the bed, let the chamber warm through (the soak), level the gantry, mesh the bed, then bring the hotend up. A machine that is still expanding as it warms will not level the same way twice.

**Parts:** none.

**Do:**

1. Replace LDO's stock `PRINT_START`, which is three lines and takes no parameters, with the first block.
2. Paste the second block under `PRINT_END`.
3. Add the third line under `M107` inside `PRINT_END`, and keep the rest of `PRINT_END`.

```ini
[gcode_macro PRINT_START]
#   Slicer start G-code:  PRINT_START BED=[first_layer_bed_temperature] EXTRUDER=[first_layer_temperature] CHAMBER=0 FILAMENT={filament_type[initial_tool]}
#   CHAMBER=0 (the default) skips the chamber wait entirely and does a timed soak instead.
#   FILAMENT= is the slicer's filament type. The Nevermore runs only for the types in
#   `filtered`; a hand-run PRINT_START with no FILAMENT filters too.
gcode:
    {% set bed      = params.BED|default(100)|float %}
    {% set extruder = params.EXTRUDER|default(240)|float %}
    {% set chamber  = params.CHAMBER|default(0)|float %}
    {% set soak     = params.SOAK|default(10)|int %}
    {% set filament = params.FILAMENT|default("")|string|upper %}
    {% set filtered = ["ABS", "ASA", "HIPS", "PC", "PA", "PP", "FLEX"] %}
    {% set filter   = filament == "" or filament in filtered %}

    CLEAR_PAUSE
    BED_MESH_CLEAR
    SET_GCODE_OFFSET Z=0

    SET_DISPLAY_TEXT MSG="Homing"
    G28                                    ; cold home; Z on the nozzle-probe pin
    G90
    G0 X175 Y175 Z30 F3600                 ; park over centre  <-- 350 only

    SET_DISPLAY_TEXT MSG="Bed {bed}C"
    {% if filter %}
      UPDATE_DELAYED_GCODE ID=_NEVERMORE_OFF DURATION=0
      SET_FAN_SPEED FAN=nevermore SPEED=1  ; filtered material: filter from the start of the soak
    {% endif %}
    M140 S{bed}
    M190 S{bed}                            ; wait for the bed

    {% if chamber > 0 %}
      SET_DISPLAY_TEXT MSG="Chamber {chamber}C"
      M106 S255                            ; part fan stirs the chamber while soaking
      TEMPERATURE_WAIT SENSOR="temperature_sensor chamber_temp" MINIMUM={chamber}
      M107
    {% else %}
      SET_DISPLAY_TEXT MSG="Soak {soak} min"
      G4 P{soak * 60000}
    {% endif %}

    SET_DISPLAY_TEXT MSG="QGL"
    M104 S150                              ; 150C for QGL: hot enough to be dimensionally
    TEMPERATURE_WAIT SENSOR=extruder MINIMUM=145   ; honest, cold enough not to ooze
    QUAD_GANTRY_LEVEL
    G28 Z                                  ; re-home Z hot; this is the Z0 that counts

    SET_DISPLAY_TEXT MSG="Meshing"
    BED_MESH_CALIBRATE ADAPTIVE=1

    SET_DISPLAY_TEXT MSG="Hotend {extruder}C"
    G0 X5 Y5 Z10 F3600                     ; park at the purge-line start, so ooze lands there, not under the part
    M109 S{extruder}

    ##  TODO Ch 14: purge / prime line goes here, once the nozzle is calibrated.

    G21
    G90
    M83                                    ; relative extrusion
    G92 E0
    SET_DISPLAY_TEXT MSG="Printing"
```

```ini
[gcode_macro _NEVERMORE_SCRUB]
description: PRINT_END calls it. After a filtered print the Nevermore runs on for scrub_min, then stops.
variable_scrub_min: 10         # minutes; 0 stops it at the end of the print
gcode:
    {% if printer["fan_generic nevermore"].speed > 0 and scrub_min > 0 %}
      UPDATE_DELAYED_GCODE ID=_NEVERMORE_OFF DURATION={scrub_min * 60}
    {% else %}
      SET_FAN_SPEED FAN=nevermore SPEED=0
    {% endif %}

[delayed_gcode _NEVERMORE_OFF]
gcode:
    SET_FAN_SPEED FAN=nevermore SPEED=0
```

```ini
    _NEVERMORE_SCRUB
```

**Check:** The macro is read without error at the config check. Do not run it: `G28` will fail until the TODO from Step 12.33 is closed in Ch 13.

⚠ **`TEMPERATURE_WAIT` has no timeout.** If the chamber never reaches `CHAMBER`, the macro waits forever, and **Cancel** only queues behind it. The way out is Mainsail's red **Emergency Stop**, then `FIRMWARE_RESTART`: the heaters go off, and the gantry sinks when the Z motors let go. Keep `CHAMBER=0` (timed soak) until you have measured your chamber, door shut, bed at print temperature. [src](https://github.com/Klipper3d/klipper/blob/f0892d8/klippy/extras/heaters.py#L367-L389)

`FILAMENT=` comes from the slicer profile Ch 13 makes. `filtered` is Prusa's own filtration list for the Core One (ASA, ABS, HIPS, PC, PP, FLEX) plus PA; PLA, PETG and PVB print with the Nevermore off, which spares its carbon. After a filtered print, `PRINT_END` keeps the Nevermore running for `scrub_min` minutes, then stops it; the next filtered print cancels that timer, and an unfiltered one lets it finish. `PRINT_END` already ends with `BED_MESH_CLEAR`, which pairs with the mesh you just added.

The order is bed heat and soak first, then QGL hot, then the mesh. That matches the Voron wizard's own order and the rule that a machine still settling in temperature will not QGL repeatably (survey §3.3, §4.4 #16). The timed soak defaults to 10 minutes, the low end of Voron's *"typically a cold printer takes 10-20 minutes to stabilize at temperature"*; pass `SOAK=` with the minutes your own machine needs once Ch 14's soak has shown it. `SET_DISPLAY_TEXT` needs `[display_status]`, which arrived with `[include mainsail.cfg]`. [src](https://docs.vorondesign.com/build/startup/)

Source: [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L621-628) · [Klipper docs § TEMPERATURE_WAIT](https://www.klipper3d.org/G-Codes.html#temperature_wait) · [Voron startup wizard](https://docs.vorondesign.com/build/startup/)

**You can now:** explain why a deliberately unreachable value is safer than a guess, and why the start sequence heats and soaks before it levels and meshes.

Pause: ~15 min since the last pause — Part 1 is done: `printer-350.cfg` is complete except the two serial paths, which need the live boards at 12.23. Leave it named `printer-350.cfg` until then; the Pi waits for Part 2.

---

## Part 2 — live, bay open: both boards and the serial paths

### Step 12.11 — Gate: power the bay and confirm both MCUs enumerate

![The machine on its side with the bay toward you: the adult stands to the side with a hand on the rocker; PSU LED, Pi LEDs, screen and printhead LEDs to watch; mains parts in red](assets/diagrams/1201-power-on-stance.svg)

**Lesson 7 — First power, eyes only.** This session teaches how to power something for the first time: decide beforehand what right looks like, keep a hand on the switch, and watch rather than touch. It is adult-only work, with one adult standing to the side and the helper out of the room until the machine has been proved dead again. Once it is on, you identify each board by what it reports about itself, and trust the board over any document.

**What you're looking at:** This is the **first power** for the [Leviathan](16-glossary.md#l) mainboard, [Nitehawk-SB V2](16-glossary.md#n) toolboard, drivers and heater outputs.

**Parts:**

- reused: the C13 cord
- tool: fire extinguisher, within arm's reach

**Do:**

1. **Go on only if [Checkpoint 10](10-wiring.md#checkpoint-10) passed.** Clear the bay and chamber of tools.
2. With the machine dead on its right side, bay toward you, rocker off and one adult present, plug the cord into the inlet, then the wall.
3. Stand to the side, hand on the rocker, switch on, and keep it there ten seconds, watching the table. Then, over SSH:

```bash
lsusb
grep -H . /sys/class/drm/card*-*/status | grep :connected
```

**Check:** Every table row holds within ten seconds, the last after a minute. Anything wrong: rocker off at once, then unplug at the wall; back to Ch 10. `lsusb` shows the Nitehawk hub, a toolboard `1d50:614e` and a Leviathan `1d50:614e` or `1d50:6177`.

| Watch | What is right |
|---|---|
| PSU | green LED lit |
| Pi | red PWR lit, green ACT flickering as it boots |
| Toolboard | **3V3** and **24V** LEDs lit, unless the toolhead cover hides them |
| 4.3" panel | lights, and KlipperScreen comes up the right way up |
| DSI, over SSH | the `grep` prints a line with `DSI-1` and `:connected` |
| Sound, smell | no click-cycling, no buzz, no hot smell |
| A minute on | no stepper humming, no hot smell; nothing is touched to find out |

??? note "Panel missing, or upside down"

    No `DSI-1` line or no picture: switch off and check the ribbon first, with both latches
    closed, contacts facing up at the screen and forward at the Pi. Then check
    `display_auto_detect=1` again. If both are right and the panel is still missing, add
    `dtoverlay=vc4-kms-dsi-7inch` to `config.txt`, delete its `display_auto_detect=1` line, as the
    Raspberry Pi docs say for that overlay, and reboot. Whether this panel takes the official
    display's overlay is `(verify on bench)`: if it still shows nothing, undo both. Each layer is turned in its own
    file. Boot text upside down for the way the module is mounted: change `rotate=180` to
    `rotate=0` in `cmdline.txt` and reboot; the valid rotations are 0, 90, 180 and 270.
    KlipperScreen upside down: in 12.10's `90-monitor.conf` change `"inverted"` to `"normal"`
    and the touch matrix to `1 0 0 0 1 0 0 0 1`, then reboot.
    KlipperScreen never turned at all: run `DISPLAY=:0 xrandr` over SSH; the output name it
    prints must match the `Identifier` in `90-monitor.conf`.

The text after the USB ID reads `Klipper 3d-Printer Firmware` or an MCU name such as `stm32f446xx`, depending on the Pi's USB ID list, so match on `1d50:614e`. The V2 toolboard adds a **USB hub and a second USB port** the V1 lacks, so expect one more device than any Rev D photo shows ([src](https://github.com/MotorDynamicsLab/Nitehawk-SB-V2)): the Nitehawk's onboard hub is a separate hub device, normal on the V2, and it is the "+" feature. Klipper has **no config yet**, so no heater or motor can be commanded by software: anything warming up now is a wiring fault, not a setting. A Leviathan listed as `1d50:6177`, Katapult, instead of `1d50:614e` is lit and wired but carries no Klipper. That is a firmware state, not a Ch 10 fault, so carry on: 12.14's test sends it to the flash.

⚠ **Live, bay open: eyes only, [00a.11](00a-mains-safety.md#step-00a11-know-the-two-power-on-rituals-before-either-one-arrives).** It stays on, on its side, through Checkpoint 12 or a Pause's shutdown. No hand, tool or probe in the bay, and no moving it. Two exceptions, recovery only: SW1 and SW2 at [12.15](#step-1215-flash-the-leviathan-through-katapult) and [12.16](#step-1216-recovery-only-reinstall-katapult-on-the-leviathan-over-dfu), RESET and BOOT0 at [12.19](#step-1219-fallback-flash-the-nitehawk-through-katapult). Anything else: rocker off, unplug, 0 V held ten seconds, as at [10.73](10-wiring.md#step-1073-confirm-dead).

⚠ **Who is in the room, [00a.2](00a-mains-safety.md#step-00a2-write-the-who-is-in-the-room-rule-and-post-it-on-the-wall):** one adult, standing to the side, hand on the switch; nobody else within reach. Your helper is out of the room from here through Checkpoint 12, and until [11.67](11-skirts-panels-door.md#step-1167-shut-down-unplug-and-prove-it-dead) has proved the machine dead.

Source: [LDO wiring guide § Software setup](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#software-setup) · [LDO wiring guide § Checkpoint 1](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#checkpoint-1) · [Nitehawk-SB-V2 repo](https://github.com/MotorDynamicsLab/Nitehawk-SB-V2/tree/42ae497) · [Ch 10 Step 10.23](10-wiring.md#step-1023-first-power-on-then-off-again) · [Ch 00a Step 00a.11](00a-mains-safety.md)

---

### Step 12.12 — Read the two serial IDs and work out which is which

![LDO Rev D: ls /dev/serial/by-id output, with a Nitehawk V1 rp2040 on top; yours reads stm32g0b1xx](assets/remote/12-software/ldo-revd-serial-by-id-output.png)
![LDO: the Mainsail editor's DEVICES button, on another kit's printer.cfg](assets/remote/12-software/ldo-revd-mainsail-config-devices.png)

**What you're looking at:** The screenshot is LDO's Rev D `ls /dev/serial/by-id/`. Its top line is a Nitehawk **V1**, `rp2040`; your toolboard line reads `stm32g0b1xx`, never `rp2040`, because Rev D+ ships the V2. Each entry carries the chip family and that chip's unique id, so a board keeps its path across reboots.

**Parts:** none.

**Do:** Run this and copy both lines into a scratch file:

```bash
ls -l /dev/serial/by-id/
```

Tell them apart by chip family, not by their order in the list:

| Board | Expected ID substring |
|---|---|
| Leviathan V1.1 / V1.2 mainboard | `usb-Klipper_stm32f446xx_…-if00` |
| Leviathan V1.3 mainboard | `usb-Klipper_stm32h743xx_…-if00` |
| **Nitehawk-SB V2 toolboard** | **`usb-Klipper_stm32g0b1xx_…-if00`** |

A Leviathan listed as `usb-katapult_…` instead is waiting in its bootloader with no Klipper: write that path down for 12.15. The chip families always differ, so the table settles which line is which. Never pull a USB lead to find out: the machine is live. In Mainsail, **Machine** → open a config file → **DEVICES** → **SERIAL** → **REFRESH** shows the same list under *Path by ID*.

**Check:** Exactly two Klipper devices are listed, one toolboard `stm32g0b1xx` and one mainboard `stm32f446xx` or `stm32h743xx`, and you know which physical board each belongs to.

The wiring guide says the toolboard ID will look like `usb-Klipper_rp2040_…`. **It will not**: Rev D+ ships the STM32G0B1 Nitehawk-SB V2. Matching on `rp2040` gives the *mainboard's* ID to `[mcu nhk]`, or finds nothing (survey §4.1 ②). The guide also writes `stmf446xx`; the real string is `stm32f446xx`. [src](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#software-setup) · [src](https://docs.ldomotors.com/guides/klipper-id) · [src](https://ldomotion.com/p/guide/VORON-Leviathan-V12)

Source: [LDO Rev D photo, `ls /dev/serial/by-id` output](https://raw.githubusercontent.com/MotorDynamicsLab/LDOVoron2/8270e8c/Images/WiringGuide/RevD/serial_by_id_output.png) · [LDO Rev D photo, Mainsail config devices](https://raw.githubusercontent.com/MotorDynamicsLab/LDOVoron2/8270e8c/Images/WiringGuide/RevD/mainsail_cfg_devices.png) · [LDO wiring guide § Determining the USB ID of your mainboard and toolboards](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#determining-the-usb-id-of-your-mainboard-and-toolboards) · [LDO Klipper-ID guide](https://docs.ldomotors.com/guides/klipper-id) · [Video: Extras! @0:24:38](https://www.youtube.com/watch?v=0aPi1rBwDC0&list=PL0fUJbigELQPqpeGOgHYisG4KaSXVtnNY&t=1478s) (differs: BTT Octopus + separate Raspberry Pi; this kit is a Leviathan with the Pi mounted on it)

---

### Step 12.13 — Identify your Leviathan revision before you build anything

![The Leviathan as LDO photographs it: the processor's printed name tells F446 from H743; the board's version line sits under the mounted Pi; in the bay the lettering reads sideways](assets/diagrams/1203-leviathan-chip-marking.svg)

**What you're looking at:** The marking printed on the big processor chip tells you which Leviathan you have. The processor decides three settings of the firmware build: processor model, crystal frequency (its clock) and where in flash memory the firmware starts. LDO's own documents disagree about which processor ships, so the board is the only authority ([src](https://github.com/MotorDynamicsLab/Leviathan)).

**Parts:** none.

**Do:** Read the name printed on the big square processor chip beside the Pi, by eye or with a torch, or zoom in with a phone camera, always from outside the bay. Cross-check it against the ID you just read. They must agree:

| Board version (under the Pi) | MCU | Klipper/Katapult clock | Bootloader offset | Serial ID |
|---|---|---|---|---|
| Leviathan **V1.1 / V1.2** | STM32F446 | 12 MHz crystal | **32 KiB** | `stm32f446xx` |
| Leviathan **V1.3** | STM32H743 | 25 MHz crystal | **128 KiB** | `stm32h743xx` |

Use the row that matches *your* board in Step 12.14. The chip reads `STM32F446…` or `STM32H743…`. The **Leviathan V1.x** line under the VORON logo is hidden by the Pi once it is mounted, as in LDO's photos; use it only if you noted it before Ch 09 covered it. If the chip, the version line and the serial ID disagree, trust the serial ID and stop to ask in `#ldo_motors`. The lettering is about 1 mm tall (verify on bench); if you cannot read it at all, the serial ID decides on its own, because firmware built for the other processor would not run.

**Check:** You have written down one MCU model, one clock reference and one offset, and you will not look at the other row again.

Do not settle this from paperwork. The Rev D wiring guide and the kit config header both say **STM32F446 / Leviathan V1.1**; the Leviathan repo README was changed on 2025-10-30 from *"STM32F446"* to *"STM32H743"*, and LDO publishes two setup guides with different menuconfig values. The board itself is the only authority. [src](https://github.com/MotorDynamicsLab/Leviathan) · [src](https://ldomotion.com/p/guide/VORON-Leviathan-V12) · [src](https://ldomotion.com/guides/voron-leviathan-v1-3)

Source: [LDO Leviathan repo](https://github.com/MotorDynamicsLab/Leviathan) · [LDO Leviathan V1.2 guide](https://ldomotion.com/p/guide/VORON-Leviathan-V12) · [LDO Leviathan V1.3 guide](https://ldomotion.com/guides/voron-leviathan-v1-3)

**You can now:** power a machine for the first time with a plan for what to watch and how to stop it, and tell two boards apart by what they report about themselves.

Pause: ~15 min since the last pause — the bay has been powered once, both MCUs enumerate on `/dev/serial/by-id/`, both IDs are written down, and you have read the Leviathan's processor marking. **Nothing has been flashed yet.** Do not start a firmware build you cannot finish and flash in the same sitting. To stop here, never leave the bay live: Mainsail **Shutdown**, rocker off, unplug wall then inlet, cord out of the room and 0 V held ten seconds, as at 11.67; resume with 12.11's hand-on-the-switch power-on.

---

### Step 12.14 — Build Klipper firmware for the Leviathan

![Leviathan make menuconfig in screen order: the tick and architecture both versions share, then processor, bootloader offset and clock for the F446 and the H743, then the shared communication interface](assets/diagrams/1205-leviathan-menuconfig.svg)

**Lesson 8 — Test before you flash.** Test before you change anything. The mainboard already runs firmware, so you first ask whether it works with this host, and build and flash only if it does not. When a build is needed, its settings must match the chip you read off the board, and the bootloader, the small program that loads new firmware, is what lets you replace the main program without losing the way back.

**What you're looking at:** LDO ships the Leviathan already running Klipper. A six-line test config lets the host connect to it, and a clean connect means no build and no flash. `make menuconfig` is the firmware build's settings screen; its bootloader offset leaves the start of flash memory to the bootloader, the small start-up program that loads new firmware.

**Parts:** none.

**Do:** Test LDO's factory firmware first. Write this test `printer.cfg`, putting your own Leviathan path from 12.12 in place of the example; on a V1.3 it reads `stm32h743xx`. Restart Klipper, and read Mainsail's dashboard:

```bash
cat > ~/printer_data/config/printer.cfg <<'EOF'
[mcu]
serial: /dev/serial/by-id/usb-Klipper_stm32f446xx_<id>-if00
[printer]
kinematics: none
max_velocity: 1
max_accel: 1
EOF
sudo systemctl restart klipper
grep -E "Loaded MCU|Protocol error|mismatch|Unknown command|Unable to" ~/printer_data/logs/klippy.log | tail -5
```

| Mainsail shows | Then |
|---|---|
| **Ready**, `mcu` connected; the orange missing-configuration panel is expected with this file | the factory firmware matches this host: no build, no flash. Skip to [12.17](#step-1217-build-klipper-firmware-for-the-nitehawk-sb-v2) |
| `MCU Protocol error`, with `mcu` under *MCU(s) which should be updated* and a last line `mcu 'mcu': Command format mismatch` or `Unknown command` | build below, flash at 12.15 |
| `Unable to connect`, or 12.12 found no `usb-Klipper_` Leviathan line | build below, flash at 12.15 |

Replace all of `<id>`, angle brackets included. `Unable to connect` with `<id>` still in the file is that slip, not the board: fix the line and restart before you build anything.

This test file never touches your bench `printer-350.cfg`; 12.23 renames that over it. To build: stop Klipper so it lets go of the serial ports, then configure. `KCONFIG_CONFIG=` keeps this board's settings in `~/klipper/config.leviathan` instead of the shared `.config`, so the toolboard build cannot overwrite them:

```bash
sudo systemctl stop klipper
cd ~/klipper
make KCONFIG_CONFIG=config.leviathan menuconfig
```

For an **F446 (V1.1/V1.2)** board, set these, the first line first, because `Clock Reference` only appears once it is ticked:

```
[*] Enable extra low-level configuration options
    Micro-controller Architecture: STMicroelectronics STM32
    Processor model:               STM32F446
    Bootloader offset:             32KiB bootloader
    Clock Reference:               12 MHz crystal
    Communication interface:       USB (on PA11/PA12)
```

or, for an **H743 (V1.3)** board:

```
[*] Enable extra low-level configuration options
    Micro-controller Architecture: STMicroelectronics STM32
    Processor model:               STM32H743
    Bootloader offset:             128KiB bootloader
    Clock Reference:               25 MHz crystal
    Communication interface:       USB (on PA11/PA12)
```

`Q` to quit, `Y` to save. Then:

```bash
make KCONFIG_CONFIG=config.leviathan clean
make KCONFIG_CONFIG=config.leviathan
cp config.leviathan ~/printer_data/config/
```

**Check:** Either Mainsail showed Ready and you skip to 12.17, or the screen showed `Clock Reference (12 MHz crystal)` or `25 MHz` before saving, the build ends `Creating bin file out/klipper.bin`, and `config.leviathan` is in Mainsail.

⚠ **Rev D+ / LDO:** a wrong bootloader offset or clock flashes cleanly, then the board never returns as `usb-Klipper_…`. Katapult survives, because it refuses to write over itself: recover at 12.15, fix menuconfig, rebuild, flash again. Go to 12.16 only if 12.15's recovery finds no `usb-katapult_…` line. [src](https://github.com/Arksine/katapult/blob/3b973a4/src/flashcmd.c#L84-L101) · [src](https://ldomotion.com/p/guide/VORON-Leviathan-V12) · [src](https://ldomotion.com/guides/voron-leviathan-v1-3) · [src](https://github.com/Klipper3d/klipper/blob/f0892d8/src/stm32/Kconfig#L351)

Source: [LDO wiring guide § Mainboard Firmware Setup: "pre-programmed when you receive it"](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#mainboard-firmware-setup) · [LDO Leviathan V1.3 guide: "ship out already flashed with USB firmware"](https://ldomotion.com/guides/voron-leviathan-v1-3) · [LDO Leviathan V1.2 guide](https://ldomotion.com/p/guide/VORON-Leviathan-V12) · [Klipper `error_mcu.py`, the `MCU Protocol error` text](https://github.com/Klipper3d/klipper/blob/f0892d8/klippy/extras/error_mcu.py#L96-L122) · [Klipper `msgproto.py`, `Command format mismatch`](https://github.com/Klipper3d/klipper/blob/f0892d8/klippy/msgproto.py#L310-L331) · [Klipper Config Reference § None Kinematics](https://www.klipper3d.org/Config_Reference.html#none-kinematics) · [Klipper docs § Building and flashing the micro-controller](https://www.klipper3d.org/Installation.html#building-and-flashing-the-micro-controller)

---

### Step 12.15 — Flash the Leviathan through Katapult

![SW1 RESET and SW2 BOOT beside the Leviathan's processor, reached from the upper edge with the arm in front of the middle duct, never over the PSU, SSR or mains WAGOs](assets/diagrams/1202-leviathan-sw1-sw2.svg)

**What you're looking at:** [Katapult](16-glossary.md#k) is a bootloader: a small program that runs first at power-up and can overwrite the main firmware over USB. Asked over USB, a running Klipper restarts into Katapult, and the board shows up again as `usb-katapult_…`. No button is needed.

**Parts:** none.

**Do:** Only if 12.14 built firmware. With Klipper stopped, install Katapult's flash tool, then point it at the running Leviathan, using your own path from 12.12, which reads `stm32h743xx` on a V1.3. It asks the board for its bootloader and flashes:

```bash
virtualenv -p python3 ~/katapult-env      # "command not found"? use: python3 -m venv ~/katapult-env
~/katapult-env/bin/pip3 install pyserial greenlet cffi python-can aenum
test -e ~/katapult && (cd ~/katapult && git pull) || (cd ~ && git clone https://github.com/Arksine/katapult)

~/katapult-env/bin/python3 ~/katapult/scripts/flashtool.py \
  -d /dev/serial/by-id/usb-Klipper_stm32f446xx_<id>-if00 \
  -f ~/klipper/out/klipper.bin
```

**Check:** The tool prints `Detected USB device running Klipper`, `Katapult detected on …`, then `Programming Complete`; the status LED goes out and `usb-Klipper_…` is back. Then start Klipper with `sudo systemctl start klipper`.

| Instead the tool prints | Then |
|---|---|
| `Device is not Katapult, exiting...` | the factory firmware has no Katapult. Nothing was written, and the board is now in the chip's own DFU mode: `lsusb` shows `0483:df11`. Go to 12.16, no button |
| `Detected USB device running Katapult` | you pointed it at a `usb-katapult_…` path from 12.12; it flashes the same way |
| `timed out`, or there was no Leviathan line to point it at | recovery, below |

The `<id>` belongs to the chip, not the firmware, so it is the same as before. `Programming Complete` but no `usb-Klipper_…` line after 30 s means the menuconfig offset or clock was wrong, as Step 12.14's Rev D+ box warns. Katapult is intact, but no Klipper is running to ask it: use the recovery below, then go back to 12.14; do **not** go to 12.16. [src](https://github.com/Arksine/katapult/blob/3b973a4/scripts/flashtool.py#L1117-L1126)

**Recovery, LDO's method, live:** with one fingertip, double-click **SW1, RESET**, quickly, with the other hand behind your back and nothing else touched, then take your hand straight out. `ls /dev/serial/by-id/*` then shows `usb-katapult_stm32f446xx_<id>-if00`, or `stm32h743xx`: run the `flashtool.py` line with that path after `-d`. No `usb-katapult_…` line: go to 12.16.

⚠ **LDO's buttons: recovery only, one of two live touches, [00a.11](00a-mains-safety.md#step-00a11-know-the-two-power-on-rituals-before-either-one-arrives).** SW1 is beside the processor; the PSU, SSR and mains WAGOs are behind the middle duct. With the machine on its right side, reach in from the bay's upper edge, arm in front of that duct: the picture's red line. Touch only the button, for the press only. [src](https://ldomotion.com/guides/voron-leviathan-v1-3)

Source: [Katapult README § Uploading Klipper: flashtool requests the bootloader from a running Klipper](https://github.com/Arksine/katapult/blob/3b973a4/README.md#uploading-klipper) · [Katapult `flashtool.py` USB request and the "Device is not Katapult" exit](https://github.com/Arksine/katapult/blob/3b973a4/scripts/flashtool.py#L962-L1007) · [Klipper `usb_cdc.c`, the 1200-baud bootloader request](https://github.com/Klipper3d/klipper/blob/f0892d8/src/generic/usb_cdc.c#L450-L459) · [Klipper `armcm_reset.c`, Katapult if present](https://github.com/Klipper3d/klipper/blob/f0892d8/src/generic/armcm_reset.c) · [Klipper `dfu_reboot.c`, else ROM DFU](https://github.com/Klipper3d/klipper/blob/f0892d8/src/stm32/dfu_reboot.c) · [LDO Leviathan V1.3 guide § Klipper Firmware Installation, SW1 photo](https://ldomotion.com/guides/voron-leviathan-v1-3) · [LDO Leviathan V1.2 guide](https://ldomotion.com/p/guide/VORON-Leviathan-V12) · [LDO wiring guide § Mainboard Firmware Setup](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#mainboard-firmware-setup) · [Ch 00a Step 00a.11](00a-mains-safety.md#step-00a11-know-the-two-power-on-rituals-before-either-one-arrives)

---

### Step 12.16 — Recovery only: reinstall Katapult on the Leviathan over DFU

![The DFU press on the Leviathan: SW2 and SW1 down together, SW1 released first, then SW2; reached as at 12.15, in front of the middle duct](assets/diagrams/1207-leviathan-dfu-press.svg)

**What you're looking at:** [DFU](16-glossary.md#d) is the USB bootloader built into the STM32 chip at the factory. It cannot be erased, so it can install Katapult on a board that lacks it. Klipper's USB request at 12.15, or LDO's two buttons, put the chip into DFU, and `dfu-util` writes Katapult.

**Parts:** none.

**Do:** If 12.15 left the board in DFU, `lsusb | grep -c 0483:df11` prints 1: build below, no button. In recovery, with no Katapult found:

1. Make the machine dead as at 10.73, take the Pi's other USB leads out, then power on as at 12.11.
2. Reaching as at 12.15, in front of the middle duct, press **SW2 and SW1 together** with one fingertip, **release SW1, then SW2**.

Either way `lsusb` shows `ID 0483:df11 STMicroelectronics STM Device in DFU Mode`, and it is the only DFU device: LDO's advice to keep only the Leviathan on the Pi guards against a second one. Then build Katapult:

```bash
sudo apt install dfu-util
cd ~/katapult
make menuconfig
```

with the same processor, clock and offset row you wrote down: `Micro-controller Architecture: STMicroelectronics STM32`, `Processor model`, `Clock Reference` (tick *Enable extra low-level configuration options* first if the line is missing), `Application start offset` = the offset you wrote down, `Communication interface: USB (on PA11/PA12)`, *Support bootloader entry on rapid double click of reset button*, *Enable Status LED*, `Status LED GPIO Pin: PE1`. `Q`, `Y`, then flash it:

```bash
make clean && make
sudo dfu-util -d 0483:df11 -a 0 -s 0x08000000:mass-erase:force -D out/katapult.bin
```

The chip stays in DFU after the write. LDO starts Katapult with one press of SW1; without the button, restart the board instead: Mainsail **Shutdown**, wait until the Pi's LED is dark, rocker off for ten seconds, then rocker on as at 12.11. Katapult finds no Klipper on the erased board and waits as `usb-katapult_…`: flash it with 12.15's `flashtool.py` line on that path. The `klipper.bin` from 12.14 is untouched. After a recovery, before [12.17](#step-1217-build-klipper-firmware-for-the-nitehawk-sb-v2), make the machine dead again as at [10.73](10-wiring.md#step-1073-confirm-dead), plug the Pi's other USB leads back in, and power on as at 12.11.

**Check:** `lsusb` shows `ID 1d50:6177 OpenMoko, Inc. stm32f446xx`, or `stm32h743xx`, after the restart, and `/dev/serial/by-id/` gains a `usb-katapult_…` entry.

⚠ **`mass-erase:force` wipes the board.** It removes Klipper too, so you must build and flash again afterwards, or the mainboard will not show up as a Klipper device at all. [src](https://ldomotion.com/p/guide/VORON-Leviathan-V12)

Source: [LDO Leviathan V1.3 guide § Katapult Bootloader, DFU](https://ldomotion.com/guides/voron-leviathan-v1-3) · [LDO Leviathan V1.2 guide](https://ldomotion.com/p/guide/VORON-Leviathan-V12) · [Katapult README § Uploading Klipper: Katapult enters the bootloader when the application area is empty](https://github.com/Arksine/katapult/blob/3b973a4/README.md#uploading-klipper)

**You can now:** decide from a test whether a board needs new firmware at all, and explain what a bootloader is for.

Pause: ~20 min since the last pause — the Leviathan passed the factory-firmware test or is running your own Klipper build, and still shows up by its serial ID. Never stop between `make` and the flash: `out/` is shared between the two boards, so a built binary that never reaches its board is rebuilt from `config.leviathan` before you go on. That is one `make`, but do it before touching the toolboard. To stop here, never leave the bay live: Mainsail **Shutdown**, rocker off, unplug wall then inlet, cord out of the room and 0 V held ten seconds, as at 11.67; resume with 12.11's hand-on-the-switch power-on.

---

### Step 12.17 — Build Klipper firmware for the Nitehawk-SB V2

![Nitehawk-SB V2 `make menuconfig` settings](assets/remote/12-software/nitehawk-sb-v2-make-menuconfig.png)

**Lesson 9 — Read the whole result.** This session finishes the second board and then proves the whole setup in one check. The skill is reading the full result, every line of the startup output and every temperature, rather than stopping at the first line that looks fine. Then you put the finished config under version control, so every later change becomes a version you can read back and compare.

**What you're looking at:** The screenshot is LDO's own `make menuconfig` screen for the toolboard: the same tool as 12.14, but a different chip, offset and clock. The `!PC6` entry drives the ACT LED's pin low as the chip starts. The LED is active-low, meaning it lights when its pin is low, so it comes on.

**Parts:** none.

**Do:** Follow the same pattern as 12.14, with the toolboard's own settings file:

```bash
sudo systemctl stop klipper
cd ~/klipper
make KCONFIG_CONFIG=config.nitehawk menuconfig
```

Set exactly:

```
[*] Enable extra low-level configuration options
    Micro-controller Architecture: STMicroelectronics STM32
    Processor model:               STM32G0B1
    Bootloader offset:             8KiB bootloader
    Clock Reference:               12 MHz crystal
    Communication interface:       USB (on PA11/PA12)
[*] Optimize stepper code for 'step on both edges'
    (!PC6) GPIO pins to set at micro-controller startup
```

`Q`, `Y`, then:

```bash
make KCONFIG_CONFIG=config.nitehawk clean
make KCONFIG_CONFIG=config.nitehawk
cp config.nitehawk ~/printer_data/config/
```

**Check:** `~/klipper/out/klipper.bin` exists and is newer than any Leviathan build, and the screen showed `Clock Reference (12 MHz crystal)` before you saved.

⚠ **Rev D+ / LDO:** this is the change that defines Rev D+. The Nitehawk-SB **V1** is an RP2040 and takes a different menuconfig; the **V2** is an STM32G0B1, and choosing RP2040 produces a binary the board cannot run. The **8 KiB bootloader offset is mandatory**: without it, Klipper never starts. Recover at 12.19. [src](https://docs.ldomotors.com/en/Toolboard/nitehawk-sb-v2) · [menuconfig screenshot](assets/remote/12-software/nitehawk-sb-v2-make-menuconfig.png)

LDO's page says a missing offset erases the Katapult bootloader. Flashed through Katapult, as in the next step, it cannot: Katapult refuses any write to its own area. [src](https://github.com/Arksine/katapult/blob/3b973a4/src/flashcmd.c#L84-L101)

The ACT LED lights at start-up because of `!PC6`, but the kit config's `[output_pin pcb_led] pin: !nhk:PC6`, default `value: 0`, drives PC6 high once Klipper connects, so the LED goes **dark** at `Ready`. That is expected. LDO's own `nitehawk-sbv2.cfg` uses `pin: nhk:PC6`; drop the `!` to keep it lit. [src](https://github.com/MotorDynamicsLab/Nitehawk-SB-V2/blob/42ae497/Configs/nitehawk-sbv2.cfg)

Source: [Nitehawk-SB V2 doc § Compiling Klipper firmware](https://docs.ldomotors.com/en/Toolboard/nitehawk-sb-v2#compiling-klipper-firmware) · [Nitehawk-SB V2 doc § Port and pin definitions, ACT active low](https://docs.ldomotors.com/en/Toolboard/nitehawk-sb-v2#port-and-pin-definitions) · [Nitehawk-SB-V2 `make_menuconfig.png`](https://github.com/MotorDynamicsLab/Nitehawk-SB-V2/blob/42ae497/Images/make_menuconfig.png)

---

### Step 12.18 — Flash the Nitehawk with `make flash`

(no image — see text)

**What you're looking at:** `make flash` builds nothing new: it hands the binary you just compiled to the board's Katapult bootloader over the serial path you name. It is the same job as 12.15, wrapped in `make`, and no buttons are involved.

**Parts:** none.

**Do:** This recommended path needs no buttons. `make flash` hands the binary to Katapult through the system Python, which needs pyserial; the first line installs it:

```bash
sudo apt install -y python3-serial
cd ~/klipper
sudo service klipper stop
make KCONFIG_CONFIG=config.nitehawk flash FLASH_DEVICE=/dev/serial/by-id/usb-Klipper_stm32g0b1xx_<id>-if00
sudo service klipper start
```

Use the `stm32g0b1xx` ID you recorded in Step 12.12. Every future toolboard update is this same line after `make KCONFIG_CONFIG=config.nitehawk`. The Leviathan's is 12.15's `flashtool.py` line on its `usb-Klipper_` path after `make KCONFIG_CONFIG=config.leviathan`, no button. If 12.14 skipped the build, run its menuconfig first.

**Check:** The flash completes without error, and `ls /dev/serial/by-id/` still shows `usb-Klipper_stm32g0b1xx_<id>-if00`. If the board does not come back, reboot the printer before assuming anything is broken.

Source: [Nitehawk-SB V2 doc § Uploading Klipper via make flash](https://docs.ldomotors.com/en/Toolboard/nitehawk-sb-v2#uploading-klipper-via-make-flash) · [Klipper `scripts/flash_usb.py`, pyserial for the Katapult upload](https://github.com/Klipper3d/klipper/blob/f0892d8/scripts/flash_usb.py)

---

### Step 12.19 — Fallback: flash the Nitehawk through Katapult

![Nitehawk-SB V2 RESET and BOOT0 buttons and the five LEDs](assets/remote/12-software/nitehawk-sb-v2-reset-boot-buttons.jpg)
![Nitehawk-SB V2 Katapult `make menuconfig` settings](assets/remote/12-software/nitehawk-sb-v2-katapult-menuconfig.png)

**What you're looking at:** The photo shows the toolboard's two buttons and five status LEDs. RESET restarts the chip; BOOT0 held through a reset forces the factory DFU bootloader instead. ACT, the fourth LED from the left, blinks slowly when Katapult is waiting for a flash.

**Parts:** none.

**Do:** Only if `make flash` failed. If you skipped 12.15, run its first three lines first: they install `~/katapult` and `~/katapult-env`, which this step uses.

1. Move the toolhead to the front and open its cover, so you can reach **RESET** and **BOOT0** and see the five LEDs: 3V3, 24V, HE0, ACT, HUB.
2. **Double-click RESET quickly**; the ACT LED blinks slowly.
3. Then list the serial devices and flash:

```bash
ls /dev/serial/by-id/
# expect: usb-katapult_stm32g0b1xx_<id>-if00

~/katapult-env/bin/python3 ~/katapult/scripts/flashtool.py \
  -d /dev/serial/by-id/usb-katapult_stm32g0b1xx_<id>-if00
```

If there is no `usb-katapult_…` line, Katapult itself is missing: hold **RESET and BOOT0** together, release **RESET** first, then **BOOT0**, confirm `lsusb` shows `ID 0483:df11 … STM Device in DFU mode`, then build Katapult:

```bash
sudo apt install dfu-util
cd ~/katapult
make menuconfig
```

with `Micro-controller Architecture STMicroelectronics STM32 / Processor model STM32G0B1 / Clock Reference 12 MHz crystal (tick "Enable extra low-level configuration options" first if the line is absent) / Communication interface USB (on PA11/PA12) / Application start offset 8KiB offset / Support bootloader entry on rapid double click of reset button / Enable Status LED / Status LED GPIO Pin (PC6)`, as in the second screenshot above, then `Q`, `Y` and:

```bash
make clean && make
sudo dfu-util -a 0 -s 0x08000000:leave -D ~/katapult/out/katapult.bin
```

The board restarts in Katapult with Klipper erased: ACT blinks slowly. Run the `ls` and `flashtool.py` lines at the top of this step again. They flash `~/klipper/out/klipper.bin`, the build from Step 12.17. `make flash` cannot work here: no `usb-Klipper_…` device exists until Klipper is back.

**Check:** ACT blinks slowly in Katapult, and `usb-Klipper_stm32g0b1xx_<id>-if00` is back after flashing.

⚠ **Live toolboard, recovery only.** This is the second exception in [00a.11](00a-mains-safety.md#step-00a11-know-the-two-power-on-rituals-before-either-one-arrives): the Nitehawk runs on 24 V on the toolhead, outside the bay. Toolhead forward and cover open first; then one fingertip on the button, the other hand behind your back, nothing else touched, hand straight out.

⚠ Installing Katapult this way **erases the Klipper firmware**. You must flash Klipper again afterwards. [src](https://docs.ldomotors.com/en/Toolboard/nitehawk-sb-v2) · [button/LED photo](assets/remote/12-software/nitehawk-sb-v2-reset-boot-buttons.jpg) · [Katapult menuconfig screenshot](assets/remote/12-software/nitehawk-sb-v2-katapult-menuconfig.png)

Source: [Nitehawk-SB V2 doc § Installing the Katapult bootloader](https://docs.ldomotors.com/en/Toolboard/nitehawk-sb-v2#installing-the-katapult-bootloader) · [Nitehawk-SB V2 doc § Uploading Klipper via Katapult](https://docs.ldomotors.com/en/Toolboard/nitehawk-sb-v2#uploading-klipper-via-katapult) · [Nitehawk-SB-V2 `reset_boot_buttons.jpg`](https://github.com/MotorDynamicsLab/Nitehawk-SB-V2/blob/42ae497/Images/reset_boot_buttons.jpg)

---

### Step 12.20 — Re-read and record both serial paths

(no image — see text)

**What you're looking at:** Both boards should now be back under their `usb-Klipper_…` names, with no `usb-katapult_…` left; a board still showing katapult never actually received its firmware. Mainsail's **Machine** → **DEVICES** → **SERIAL** panel shows the same list in the browser.

**Parts:** none.

**Do:** List the serial devices again:

```bash
ls /dev/serial/by-id/
```

Copy both full paths, including the `-if00` ending, somewhere you can paste from. You need them twice in the next few steps.

**Check:** Exactly two lines are listed, both containing `usb-Klipper_`, one `stm32g0b1xx` and one `stm32f446xx`/`stm32h743xx`, and no `katapult` entries are left.

If `ls /dev/serial/by-id/*` comes back empty on a machine that was working a moment ago, investigate that first: check `dmesg | tail` for USB enumeration errors, where the Pi failed to recognise a device, before touching the config (survey §4.3).

Source: [LDO Klipper-ID guide](https://docs.ldomotors.com/guides/klipper-id) · [LDO wiring guide § Determining the USB ID of your mainboard and toolboards](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#determining-the-usb-id-of-your-mainboard-and-toolboards)

---

### Step 12.23 — Paste the two serial paths

![The stm32f446xx line goes into the mcu section, the stm32g0b1xx line into mcu nhk](assets/diagrams/1204-serial-paths.svg)

**What you're looking at:** `[mcu]` is the mainboard and `[mcu nhk]` is the toolboard; every pin name starting `nhk:` is looked up on the second one. Klipper checks each pin name against the board it is sent to, so swapping the two paths stops Klipper with a config error instead of driving the wrong pins.

**Parts:** none.

**Do:** Move your bench `printer-350.cfg` over 12.14's test file, then open `printer.cfg` and replace both `{REPLACE WITH YOUR SERIAL}` placeholders. `[mcu]` gets the **mainboard** path; `[mcu nhk]` gets the **toolboard** path.

```bash
cd ~/printer_data/config && mv printer-350.cfg printer.cfg
```

```ini
[mcu]
##  Obtain definition by "ls -l /dev/serial/by-id/"; identify by MCU family (12.12), never by unplugging   # CHANGED
##--------------------------------------------------------------------
serial: /dev/serial/by-id/usb-Klipper_stm32f446xx_XXXXXXXXXXXX-if00   # CHANGED — Leviathan; stm32h743xx if V1.3
restart_method: command
##--------------------------------------------------------------------

[mcu nhk]
##  Obtain definition by "ls -l /dev/serial/by-id/"; identify by MCU family (12.12), never by unplugging   # CHANGED
##--------------------------------------------------------------------
serial: /dev/serial/by-id/usb-Klipper_stm32g0b1xx_XXXXXXXXXXXX-if00   # CHANGED — Nitehawk-SB V2, NOT rp2040
restart_method: command
##--------------------------------------------------------------------
```

**Check:** The two paths differ from each other, both start `/dev/serial/by-id/usb-Klipper_`, and both end `-if00`.

Swapping these two is the most common Rev D+ mistake: the guide primes you to look for `rp2040`, and there isn't one. `[mcu nhk]` gets the **`stm32g0b1xx`** path. At Step 12.37, `Unknown spi_bus 'spi4'` means the two serial paths are swapped: the X and Y drivers sit on the Leviathan's SPI bus 4, which the toolboard's chip does not have. `Pin 'gpio21' is not a valid pin name on mcu 'nhk'` means you loaded `leviathan-printer-rev-d.cfg`, not the `-sbv2` file. [src](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#software-setup) · [src](https://github.com/Klipper3d/klipper/blob/f0892d8/klippy/pins.py)

Source: [`leviathan-printer-rev-d-sbv2.cfg`](https://github.com/MotorDynamicsLab/LDOVoron2/blob/667521d/Firmware/leviathan-printer-rev-d-sbv2.cfg#L18-31) · [LDO wiring guide § Klipper configuration](https://docs.ldomotors.com/en/voron/voron2/wiring-guide-rev-d#klipper-configuration)

---

### Step 12.37 — The config-compiles check

![Simulated printer: Mainsail's editor with SAVE & RESTART at the top right](assets/screens/mainsail-editor-include.png)
(no image of your own printer yet — simulated printer: your numbers differ)

**What you're looking at:** `SAVE & RESTART` reloads the config into the host program; `FIRMWARE_RESTART` restarts the MCUs as well. The four things you read here are the whole state of the machine at this point: Klipper Ready, both MCUs connected, and three temperature sensors telling the truth about a cold room.

**Parts:** none.

**Do:** In Mainsail's editor press **SAVE & RESTART**. If anything at all looks wrong, run `FIRMWARE_RESTART` from the console, which restarts the MCUs as well as the host. Read the whole console output, not just the last line.

**Check:** All four rows of the table hold, and nothing less will do.

| where | expect |
|---|---|
| Mainsail status | **Ready**; no red banner, no orange "missing configuration" panel |
| `STATUS` in the console | returns without an error |
| console startup block | **two** MCUs, `mcu` and `mcu nhk`; no `Unable to connect`, `MCU Protocol error` or `Command format mismatch` |
| temperature panel | **extruder**, **heater_bed**, **chamber** all within a couple of degrees of room temperature |

**Do not** home, jog, heat or run a fan. Every one of those is a Ch 13 step with its own safety check in front of it.

Then put the config under version control with git, which keeps every saved version, so every `SAVE_CONFIG` in Ch 13–14 becomes a version you can read back and compare instead of a copy you hope you kept:

```bash
cd ~/printer_data/config
git config --global user.name "voron" && git config --global user.email "voron@localhost"
git init -q && git add -A && git commit -q -m "Ch 12 baseline: -sbv2 config, 350 mm, bed_mesh, PRINT_START"
```

The `git config` line gives git a name and address to stamp on each version; a fresh MainsailOS has none, and without them the first `git commit` stops with *unable to auto-detect email address*. The values are placeholders and can stay as they are: this history never leaves the Pi. [src](https://github.com/git/git/blob/f7de814569/ident.c#L466-L484)

Commit again after each `SAVE_CONFIG` (`git add -A && git commit -m "13.29 bed PID"` and so on); `git log` then answers "which of the saved blocks do I have".

If you get *MCU Protocol error* ending *"mcu 'nhk': Command format mismatch"*, the toolboard firmware and the host Klipper were built from different commits: rebuild the toolboard firmware from the current `~/klipper`. The two mistakes described at Step 12.23 show as `Pin 'gpio…' is not a valid pin name on mcu 'nhk'`, the wrong config file, or `Unknown spi_bus 'spi4'`, swapped serial paths. [src](https://docs.mainsail.xyz/faq/klipper_errors/command-format-mismatch/)

⚠ **Ending `mcu 'mcu': …` instead, after 12.14 kept the factory firmware:** the full config uses commands the six-line test never asked for, and the factory build lacks one. Build and flash the Leviathan at [12.14](#step-1214-build-klipper-firmware-for-the-leviathan)–12.15, starting at its `systemctl stop`: its test file would overwrite this `printer.cfg`. Then come back here. [src](https://github.com/Klipper3d/klipper/blob/f0892d8/klippy/extras/error_mcu.py#L96-L122)

Source: [Klipper docs § Config checks](https://www.klipper3d.org/Config_checks.html) · [Klipper `error_mcu.py`, the `MCU Protocol error` text](https://github.com/Klipper3d/klipper/blob/f0892d8/klippy/extras/error_mcu.py#L96-L122) · [Mainsail FAQ — command format mismatch](https://docs.mainsail.xyz/faq/klipper_errors/command-format-mismatch/)

**You can now:** say from the startup output whether both boards are connected and the setup is sound, and keep a history of every version of a config file.

Pause: ~30 min since the last pause — both boards flashed and re-read, your bench `printer-350.cfg` is now `printer.cfg` with both serial paths pasted in, and the config compiles with no error and no warning. Ready for Checkpoint 12, then 11.67 shuts the machine down. To stop before Checkpoint 12, never leave the bay live: shut down as at 11.67 now, Pi first, and resume with 12.11's hand-on-the-switch power-on.

---

## Checkpoint 12

**Built:** two connected boards and a printer.cfg that knows it is a 350

- [ ] MainsailOS boots, answers at your hostname, and every component in the Update Manager is up to date.
- [ ] The Klipper version string from Step 12.7 is written down. The Nitehawk was flashed from that working copy; so was the Leviathan, or its factory firmware passed 12.14's test and 12.37.
- [ ] `ls /dev/serial/by-id/` shows exactly two Klipper devices, one `stm32g0b1xx` (Nitehawk-SB V2) and one `stm32f446xx` **or** `stm32h743xx` (Leviathan), and no `katapult` entries.
- [ ] `printer.cfg` is the **`-sbv2`** file: `grep -c 'nhk:PB8' printer.cfg` returns 1 and `grep -c gpio printer.cfg` returns 0 (the V1 file returns 20), and no `printer-350.cfg` is left beside it.
- [ ] `config.nitehawk`, and `config.leviathan` if 12.14 built one, are in `~/printer_data/config/`, and `~/printer_data/config` is a git repo with the Ch 12 baseline committed.
- [ ] Line 1 is `[include mainsail.cfg]`, and Mainsail shows no missing-configuration panel.
- [ ] All six 350 mm places are uncommented: `[stepper_x]`, `[stepper_y]`, `[stepper_z]`, `[quad_gantry_level]`, `[resonance_tester]`, `[gcode_macro G32]`.
- [ ] `[bed_mesh]` exists and carries `zero_reference_position: 175, 175`.
- [ ] `[input_shaper]` and `[exclude_object]` exist, and there is exactly one live `[probe]` section.
- [ ] `[fan_generic nevermore]` is on PF9, and `[output_pin caselight]` has one live `value:`.
- [ ] `safe_z_home` still reads `-10,-10`, with the Ch 13 TODO next to it.
- [ ] `STATUS` is clean after `RESTART`, both MCUs are connected, and three sensors read room temperature.
- [ ] KlipperScreen is running and the DSI panel shows the right way up.
- [ ] Nothing has been homed, heated or jogged.
- [ ] The machine is still live with the bay open: nobody reaches into the bay until [Step 11.67](11-skirts-panels-door.md#step-1167-shut-down-unplug-and-prove-it-dead) has shut it down, unplugged it and read 0 V.

## Common mistakes

- **Downloading `leviathan-printer-rev-d.cfg`.** The wiring guide links it and it looks right, but every `nhk:` pin in it belongs to an RP2040. Grep for `nhk:PB8` before you upload anything.
- **Looking for `rp2040` in `/dev/serial/by-id/`.** There is no RP2040 in a Rev D+ kit: the toolboard is `stm32g0b1xx`. The guide is wrong; the board is not.
- **Building MCU firmware before running the Update Manager.** You will flash both boards twice. Update the host first, then flash.
- **Leaving out the bootloader offset in `make menuconfig`.** It is 8 KiB for the Nitehawk, and 32 KiB (F446) or 128 KiB (H743) for the Leviathan. With no offset the flash finishes but Klipper never starts. Double-click SW1 (Leviathan, 12.15) or RESET (Nitehawk, 12.19) for Katapult, fix the setting and flash again.
- **Never seeing `Clock Reference` in menuconfig.** It appears only once *Enable extra low-level configuration options* is ticked. Without it the build quietly uses 8 MHz, flashes cleanly and never shows up over USB. Double-click SW1 for Katapult, fix the setting and flash again: no DFU needed.
- **Following the V1.3 Leviathan guide on a V1.2 board.** That is STM32H743/25 MHz/128 KiB against STM32F446/12 MHz/32 KiB. Read the processor chip and the serial ID before menuconfig, not after.
- **Filling in `home_xy_position` with a guess.** `-10,-10` failing is the safety interlock working. A plausible wrong value drives the nozzle into the plate.
- **Adding `[bed_mesh]` without `zero_reference_position`.** The Omron's `z_offset` is 0 by design, so the raw mesh carries its whole trigger height as a constant offset.

## Next

**Ch 11 Part A**, starting at [Step 11.67](11-skirts-panels-door.md#step-1167-shut-down-unplug-and-prove-it-dead): shut down, unplug and prove the machine dead first. Then skirts, bay fans, bottom panel, Z belt covers, Nevermore, spool holder and the door sub-assembly close the bay this chapter powered. Then **Ch 13 — Initial startup**: work the Voron startup wizard in its own order (temperatures → heaters → fans → `STEPPER_BUZZ` → XY endstop → homing → bed locating → 0,0 → Z endstop → probe → PID → QGL → Z-offset), which closes the `safe_z_home` TODO from Step 12.33.
