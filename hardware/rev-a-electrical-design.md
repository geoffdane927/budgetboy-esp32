# BudgetBoy Rev A — low-cost electrical design

**Status: preliminary electrical design; not a fabrication release.** This replaces the P4 architecture. The repository did not contain an existing PCB layout, so this is the electrical design baseline for the first KiCad schematic/layout rather than a claim that a routed PCB already exists.

## Design target

- Target: **CAD $50 maximum per unit at small-batch/DIY economics**, with a stretch target below $50 for the electronics BOM at modest quantity. One-off shipping, taxes, battery shipping and enclosure printing can push a single prototype above $50.
- Processor: ESP32-S3-WROOM-1-N8R8 module (8 MB flash + 8 MB PSRAM variant); no P4, C6, eMMC or separate 64 MB NOR.
- Display: 2.0-inch 240x320 ST7789 SPI TFT, operated in landscape at 240x160 logical resolution for GBA-like aspect ratio. Choose a bare panel/FPC only after the exact pinout is frozen; a small module is easier for prototype but may cost more.
- Game storage: microSD socket, SPI mode, FAT32/exFAT decision deferred to firmware requirements. No eMMC.
- Controls: D-pad, ABXY, Start, Select, L/R and two inexpensive 2-axis analog sticks. Analog triggers are not included in Rev A.
- Audio: mono class-D amplifier and small 8-ohm speaker; PWM/I2S audio output.
- Power: protected 1-cell LiPo, USB-C 5V input, single-cell charger, regulated 3.3V rail sized for ESP32-S3 peak current, physical power switch. Charger/power-path and regulator selection must be checked against battery and peak-load data before schematic release.
- PCB: 2-layer, low-cost, target outline approximately 125 x 65 mm, subject to mechanical CAD and display/controls placement.

## Proposed signal assignment

GPIO assignment is a design proposal and must be checked against the exact ESP32-S3-WROOM-1-N8R8 module datasheet and module pinout before capture. Avoid strapping pins and pins consumed by octal flash/PSRAM. Native USB is kept on GPIO19/20.

| Function | ESP32-S3 GPIO | Notes |
|---|---:|---|
| Display + microSD SCLK | 12 | Shared SPI clock |
| Display + microSD MOSI | 11 | Shared SPI MOSI |
| Display + microSD MISO | 13 | Shared SPI MISO |
| TFT chip select | 14 | Separate CS |
| TFT D/C | 15 | |
| TFT reset | 16 | |
| TFT backlight enable | 17 | Via transistor if panel current requires |
| microSD chip select | 18 | |
| D-pad up/down/left/right | 6, 7, 8, 9 | Active-low, pull-ups |
| A/B/X/Y | 10, 21, 38, 39 | Active-low, pull-ups |
| Start / Select | 40, 41 | Active-low, pull-ups |
| L / R | 42, 47 | Active-low, pull-ups |
| Left stick X/Y | 1, 2 | ADC1 inputs |
| Right stick X/Y | 4, 5 | ADC1 inputs |
| Audio data / PWM | 48 | Confirm peripheral route and board noise |
| UART0 TX/RX test pads | 43, 44 | Programming/debug fallback |
| Native USB D-/D+ | 19, 20 | USB-C data; ESD protection |
| Battery status | — | Read charger STAT output if supported; omit ADC divider/fuel gauge in Rev A to save cost and avoid a strapping-pin conflict |

GPIO3 is intentionally left unused because it is a strapping pin; do not attach the battery divider to it. Unused pins remain available for expansion/test pads. Do not connect external loads to module GPIOs without checking drive limits. Add series resistors where signal integrity or edge control warrants them.

## Schematic blocks to capture

1. ESP32-S3 module, EN pull-up/reset button, BOOT button and required strapping resistors.
2. USB-C receptacle: 5.1 kΩ CC1/CC2 Rd resistors for a USB device, D+/D- to GPIO20/19, low-capacitance ESD array, VBUS input protection.
3. Battery connector, protected cell, charger with thermal design and power-path appropriate for simultaneous play/charge, 3.3V regulator with adequate transient current and input/output capacitors.
4. SPI TFT connector/module with backlight switch transistor and local decoupling.
5. microSD socket with card detect if available, ESD protection and pull-ups as required by selected socket/controller.
6. Button matrix as independent active-low GPIO inputs; analog stick potentiometers powered from a quiet 3.3V analog rail with ADC filtering.
7. Mono audio amplifier, speaker connector, mute/shutdown control and supply decoupling.
8. Test pads for 3V3, GND, EN, GPIO0, UART TX/RX, USB D+/D-, battery and charger status.

## Layout rules

- Keep the ESP32 module antenna at the board edge with its full recommended copper/component keepout; do not put battery, display FPC, ground pour, traces or enclosure metal in that region.
- Put USB-C, ESD and VBUS protection together at the connector.
- Keep the switching regulator and class-D amplifier away from the antenna, ADC stick traces and display flex.
- Use continuous ground plane on the bottom layer; route high-current battery, backlight and speaker returns away from analog stick ground references.
- Route SPI as a short shared bus with separate chip selects; keep display and SD stubs short.
- Keep analog stick wipers away from switch nodes and speaker outputs; add small RC input filters at ADC pins.
- Place decoupling capacitors at the module and each peripheral supply pin.
- Add labelled test pads and clear polarity marks on battery/speaker connectors.

## Performance scope

The ESP32-S3 is not a GBA-compatible CPU and will not run arbitrary GBA ROMs at full speed by default. The target is a purpose-built homebrew runtime capable of GBA-style 2D graphics and selected low-poly 3D effects. A Driv3r-inspired demo is the performance benchmark: low-resolution road perspective, textured scenery, vehicle sprites/meshes and stable frame pacing. Performance must be measured on hardware before promising a frame rate.

## Required before ordering

- Freeze exact module, TFT, microSD socket, charger, regulator, sticks, battery and USB-C connector manufacturer part numbers.
- Verify every GPIO against the exact module datasheet, including flash/PSRAM reservations and strapping behavior.
- Complete KiCad schematic and PCB, ERC/DRC, antenna/power/thermal review, and 3D enclosure fit.
- Generate and inspect Gerbers, drill, BOM and pick-and-place from the same tagged revision.
- Assemble and test a prototype before calling the design fabrication-ready.
