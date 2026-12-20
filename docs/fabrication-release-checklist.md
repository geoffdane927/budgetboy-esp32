# Fabrication release checklist — BudgetBoy Rev A

**Current state: BLOCKED — no KiCad schematic, routed PCB or fabrication files are approved.**

## Architecture and pinout

- [ ] Exact ESP32-S3-WROOM-1-N8R8 orderable MPN, revision and footprint frozen.
- [x] Removed invalid GPIO47/48 assignments; GPIO map now uses module-exposed pins only.
- [x] GPIO0/3/45/46 strapping pins left unused.
- [x] Native USB reserved on GPIO19/20.
- [x] Button matrix, ADC1 stick channels, SPI bus and I2S signal allocation behaviorally checked.
- [ ] Verify every module pad number and GPIO against the exact purchased module datasheet/land pattern.
- [ ] Decide whether GPIO39–42 are used as ordinary GPIO/I2S with USB-JTAG debug, and document debug configuration.

## Parts to freeze

- [ ] Exact ST7789 display module/FPC drawing, reset timing and backlight current-limiting arrangement.
- [ ] microSD socket footprint, card-detect option, ESD and pull-up requirements.
- [ ] Exact analog-stick MPN, potentiometer resistance, mechanical dimensions and supply current.
- [ ] Stick 3.0V LDO, high-side P-MOSFET, gate pull-up and ADC input RC network.
- [ ] Exact I2S mono amplifier and speaker impedance/power.
- [ ] Battery cell, protection, charger/power-path and USB-C connector.
- [ ] 3.3V regulator sized for ESP32-S3 peak current plus display/audio load; verify dropout, transient response and thermal rise.
- [ ] USB-C CC resistors, VBUS protection and low-capacitance USB ESD protection.
- [ ] Exact passive values and all footprints.

## Schematic and PCB

- [ ] Complete KiCad schematic with annotated power, reset/boot, USB, display, microSD, button matrix, sticks and audio.
- [ ] Confirm every net has a single intended source/destination; no accidental shorts or floating required pins.
- [ ] ERC clean; all exceptions documented and reviewed.
- [ ] Two-layer PCB placed/routed with no unrouted nets; DRC clean.
- [ ] ESP32 antenna keepout follows module datasheet; no battery/display flex/copper/metal in the keepout.
- [ ] USB differential pair, SPI return paths, ground plane and high-current power paths reviewed.
- [ ] ADC analog traces separated from switching regulator, backlight and class-D speaker currents.
- [ ] Thermal and peak-current budgets simulated or measured.
- [ ] Display reset RC pulse and backlight current checked against exact display documentation.
- [ ] Battery charging and simultaneous-play behavior validated; no unsafe cell charging arrangement.

## Simulation and first article

- [x] Behavioural gameplay signal test passes 16/16 checks (matrix, ADC startup, SPI CS exclusivity, USB and I2S mapping).
- [ ] Run KiCad ERC/DRC on the actual schematic/PCB.
- [ ] Run SPICE or equivalent component-level checks for power, charger and analog startup.
- [ ] Inspect Gerbers/drills in an independent CAM viewer.
- [ ] Generate BOM, centroid and assembly drawing from the same PCB revision.
- [ ] First prototype powers up without abnormal current or heating.
- [ ] Test reset/boot/programming, USB data, microSD read/write, display, audio, controls and both sticks.
- [ ] Run sustained gameplay and measure frame rate, rail droop, thermal behavior and battery runtime.
- [ ] Test safe USB MSC ownership handoff and filesystem remount/eject.

A behavioral signal test does not replace electrical simulation, KiCad ERC/DRC, CAM inspection or first-article testing.
