# BudgetBoy ESP32 — handheld 3D console

**Status: engineering prototype / NOT RELEASED FOR FABRICATION.**

This repository is being initialized as the hardware source for the BudgetBoy handheld. The repository was empty when work began, so there was no existing schematic or PCB to extend.

## Architecture decision

The initial design uses a **module-based ESP32-P4 platform**, not a bare ESP32-P4 chip. The P4 is the game/application processor. A small ESP32-C6 module is optional for Wi-Fi/Bluetooth if wireless is required. The design reserves external memory and mass-storage interfaces, but the exact memory population must be selected and verified against the chosen P4 module's supported boot/memory topology before PCB release.

### Target features

- ESP32-P4 application processor for 2D and software/hardware-assisted 3D rendering.
- External PSRAM for framebuffers, textures, geometry and game working memory.
- 64 MB dedicated QSPI NOR for system assets/firmware where supported by the selected module/boot design.
- 4 GB or larger eMMC game library.
- USB-C device connection; firmware exposes a FAT game partition as USB Mass Storage only after unmounting it locally.
- Start-held-at-power-on game manager.
- 320x240 or 480x320 RGB/parallel IPS panel, final panel and FPC pinout TBD.
- D-pad, dual analog sticks, ABXY, L/R bumpers and analog triggers.
- Battery charging/power-path, audio amplifier, speaker/headphone output.
- Expansion connector with documented power, ground, UART, I2C, SPI and GPIO.

## Critical storage/USB rule

The same FAT filesystem must never be mounted by the console and the host PC simultaneously. USB MSC mode must unmount/lock the game volume before handing it to the host. After safe eject/disconnect, the firmware remounts and rescans it. This is a firmware requirement, not merely a connector wiring detail.

## Fabrication status

No Gerbers, drill files, pick-and-place files, or manufacturing BOM should be generated from this repository until all of the following are complete:

1. Select exact orderable processor/module, PSRAM, NOR, eMMC, display, charger, regulators and connectors.
2. Build a complete pin-accurate schematic from the manufacturers' current datasheets and reference designs.
3. Verify P4 boot flash/PSRAM topology and eMMC host interface against the selected module.
4. Complete four-layer placement and routing with controlled return paths, impedance where required, power integrity and antenna keepout.
5. Run ERC and DRC with **zero unreviewed errors**.
6. Review USB-C CC, ESD, battery protection/charging, thermal and programming/debug circuits.
7. Build and test a first prototype, including boot, display, controls, eMMC, USB MSC and sustained graphics workloads.

A board that merely opens in KiCad is not a fabrication-ready board. Do not order hardware until this checklist is signed off.

## Manufacturing estimate

The target is CAD pricing and is highly dependent on quantity, display choice, memory sourcing, assembly region and enclosure. See [docs/cost-estimate.md](docs/cost-estimate.md). Any estimate is a planning range, not a supplier quote.

## Repository layout

- `hardware/`: KiCad source and manufacturing outputs (added only after validation).
- `docs/`: architecture, pin planning, safety and cost assumptions.
- `firmware/`: boot manager, USB MSC, game runtime and graphics coprocessor interfaces.
- `mechanical/`: enclosure and button/display fit.
