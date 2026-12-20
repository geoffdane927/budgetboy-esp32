# BudgetBoy Rev A architecture — cost-first GBA-style handheld

## Architecture decision

Use one **ESP32-S3-WROOM-1-N8R8** module (8 MB flash, 8 MB PSRAM). No P4, C6, eMMC or separate 64 MB asset flash. The ESP32-S3 is not a GBA CPU; Rev A targets native GBA-style homebrew and selected low-poly 3D effects, not guaranteed arbitrary GBA ROM emulation.

## Memory and storage

- Module flash: firmware and runtime assets.
- Module PSRAM: framebuffers, texture cache, geometry and game working memory.
- microSD: removable game library and saves; package format `.bboy`.
- USB-C supports firmware flashing and PC file transfer. USB mass-storage mode must unmount and flush the local microSD filesystem before host ownership.

## Display and controls

- 2.0-inch 240x320 ST7789 SPI TFT, landscape orientation; 240x160 logical game viewport.
- D-pad, ABXY, Start, Select, L/R through a 4x3 diode-isolated button matrix.
- Two low-cost 2-axis analog sticks on ADC1.
- No analog triggers in Rev A; mono I2S audio.

## Verified proposed signal topology

- Shared SPI: GPIO12 SCLK, GPIO11 MOSI, GPIO13 MISO; TFT CS GPIO14 and D/C GPIO15; microSD CS GPIO18.
- Button matrix: rows GPIO6–9, columns GPIO10/21/38. Each key has a diode, anode at column and cathode at row.
- Analog sticks: GPIO1/2/4/5 (ADC1). Their 3.0V rail is held off during reset and enabled by GPIO42 after a 10 ms firmware delay; add 100k pulldowns to keep ADC pins low while unpowered.
- Mono I2S: GPIO39 BCLK, GPIO40 WS, GPIO41 DOUT.
- Native USB: GPIO19 D-, GPIO20 D+.
- UART0 debug pads use dedicated U0TXD/U0RXD module pads.
- GPIO0/3/45/46 are unused strapping pins. GPIO47/48 are not exposed on the selected WROOM-1 module and are not used.

The complete table and caveats are in [hardware/rev-a-electrical-design.md](../hardware/rev-a-electrical-design.md). Behavioural routing tests are in [hardware/simulate_rev_a.py](../hardware/simulate_rev_a.py).

## Compute/performance target

Use DMA-driven SPI display updates, PSRAM framebuffers, sprite/tile renderer, palette support, scrolling tilemaps, affine transforms and fixed-point software polygon routines. The first 3D benchmark is a Driv3r-inspired low-resolution driving demo. Frame rate and display throughput must be measured on the assembled prototype.

## Power and analog startup

Use a protected single-cell LiPo, USB-C charger with suitable power-path behavior, and a 3.3V regulator sized for peak load. Exact charger and regulator MPNs are not selected. Joystick potentiometers use a quiet 3.0V rail; a high-side P-MOSFET holds them off during reset to satisfy the ESP32-S3 ADC startup input constraint, then GPIO42 enables them after 10 ms. Verify analog settling and filtering on hardware.

## USB storage safety

Never mount the same microSD filesystem locally and on the PC simultaneously. Before USB MSC ownership, unmount and flush it locally. On safe eject/disconnect, remount, validate and rescan.

## PCB direction

- Two-layer PCB target; approximate 125 x 65 mm envelope pending mechanical placement.
- ESP32 module antenna at an unobstructed board edge with full datasheet keepout.
- Keep SPI branches short; TFT and SD must have separate chip selects.
- Route analog stick wipers away from switching regulator and class-D audio currents.
- USB-C, ESD and VBUS protection grouped at connector.
- Exact display reset/backlight topology must be selected from a real panel datasheet.

## Release gates

No fabrication release until exact orderable MPNs are frozen, the module pad map and every peripheral circuit are verified against manufacturer datasheets, the KiCad schematic and PCB pass ERC/DRC, USB/battery/thermal/antenna design is reviewed, enclosure fit is verified, and a physical prototype is tested.
