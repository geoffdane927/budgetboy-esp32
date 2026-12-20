# BudgetBoy Rev A architecture — cost-first GBA-style handheld

## Architecture decision

Replace the former ESP32-P4/C6 architecture with a single **ESP32-S3-WROOM-1-N8R8** module (8 MB flash, 8 MB PSRAM). The ESP32-S3 is the lower-cost practical target for a custom GBA-style homebrew handheld. No separate wireless coprocessor, eMMC or 64 MB asset flash is used in Rev A.

The ESP32-S3 is not a GBA CPU and this is not a GBA emulator specification. The product target is a native game runtime for GBA-like 2D games and selected low-poly 3D effects.

## Memory and storage

- Module flash: firmware and runtime assets.
- Module PSRAM: framebuffers, texture cache, geometry and game working memory.
- microSD: removable game library and saves; package format `.bboy`.
- No eMMC, no external 64 MB NOR in Rev A.
- USB-C connection supports firmware flashing and PC file transfer. USB mass-storage exposure is a firmware feature and must not mount the same filesystem on the console and host simultaneously.

## Display and controls

- 2.0-inch 240x320 SPI TFT target, rotated to landscape; game viewport target 240x160 logical pixels.
- D-pad, ABXY, Start, Select, L/R.
- Two low-cost 2-axis analog sticks retained.
- No analog triggers in Rev A; shoulder buttons are digital.
- Mono speaker output.

## Compute/performance target

Use DMA-driven SPI display updates, double buffering in PSRAM where practical, sprite/tile renderer, palette support, scrolling tilemaps, affine transforms and fixed-point software polygon routines. The first 3D benchmark should be a Driv3r-inspired low-resolution driving demo, not a claim of running the original GBA game or arbitrary GBA ROMs. Target frame rate is to be measured after the first assembled prototype.

## Power

Protected single-cell LiPo with USB-C charging. The final charger must support safe operation while plugged in (power-path/load-sharing) or firmware/hardware must explicitly prevent simultaneous charging and high-load play. The 3.3V regulator must tolerate ESP32-S3 current transients even if Wi-Fi is disabled during gameplay. Battery protection, thermal behavior, USB-C CC resistors, ESD and brownout behavior are mandatory design checks.

## USB storage safety

The same microSD FAT filesystem must never be mounted by the console and PC simultaneously. Before USB MSC ownership, unmount and flush it locally. On safe eject/disconnect, remount, validate and rescan.

## PCB direction

- Two-layer PCB to reduce cost.
- Target envelope 125 x 65 mm, pending mechanical placement.
- ESP32 module antenna at an unobstructed board edge with datasheet keepout.
- SPI display and microSD share SCLK/MOSI/MISO, with separate chip selects.
- Separate quiet ADC routing for the two analog sticks.
- USB-C, ESD and power input grouped at bottom edge.
- Mono class-D amplifier kept away from ADC and RF regions.
- Proposed GPIO table and schematic block list: [hardware/rev-a-electrical-design.md](../hardware/rev-a-electrical-design.md).

## Release gates

No fabrication release until exact orderable part numbers are frozen, GPIO mapping is checked against the exact module datasheet, schematic and PCB pass ERC/DRC, USB/battery/thermal/antenna design is reviewed, enclosure fit is verified, and a prototype has been tested.
