# Fabrication release checklist — BudgetBoy Rev A

**Current state: BLOCKED — no KiCad schematic, routed PCB or fabrication files are approved.**

## Architecture and pinout

- [x] Removed invalid GPIO47/48 assignments; GPIO map uses module-exposed pins only.
- [x] GPIO0/3/45/46 strapping pins left unused.
- [x] Native USB reserved on GPIO19/20.
- [x] Button matrix, ADC1 stick channels, SPI bus and I2S allocation behaviorally checked.
- [ ] Verify every module pad number and GPIO against the exact purchased module datasheet/land pattern.
- [ ] Document GPIO39–42 pad-JTAG conflict and USB-JTAG debug configuration.

## Parts to freeze

- [ ] Exact ST7789 display module/FPC drawing, reset timing and backlight current-limiting arrangement.
- [ ] microSD socket footprint, card-detect option, ESD and pull-up requirements.
- [ ] Exact analog-stick MPN, potentiometer resistance, dimensions and current.
- [ ] 3.0V stick LDO, high-side P-MOSFET, gate pull-up and ADC input RC network.
- [ ] Exact I2S mono amplifier and speaker impedance/power.
- [ ] BQ24074 charger package and programmed USB/charge current; validate thermal pad and NTC network.
- [ ] TPS63070 buck-boost package, inductor, capacitors, feedback and 3.3V output performance.
- [ ] Protected 1S LiPo with 10k NTC and adequate continuous discharge rating.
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
- [ ] TPS63070 load-step, inductor saturation, loop layout and thermal budget checked.
- [ ] BQ24074 input current, charge current, battery NTC and linear thermal dissipation checked.
- [ ] Display reset RC pulse and backlight current checked against exact display documentation.
- [ ] Battery charging and system power-path behavior validated.

## Simulation and first article

- [x] Behavioral gameplay signal test passes 16/16 checks (matrix, ADC startup/settling, SPI CS exclusivity, USB/I2S mapping and theoretical TFT transfer budget).
- [ ] Run KiCad ERC/DRC on the actual schematic/PCB.
- [ ] Run SPICE or equivalent component-level checks for power, charger, load steps and analog startup.
- [ ] Inspect Gerbers/drills in an independent CAM viewer.
- [ ] Generate BOM, centroid and assembly drawing from the same PCB revision.
- [ ] First prototype powers up without abnormal current or heating.
- [ ] Test reset/boot/programming, USB data, microSD read/write, display, audio, controls and both sticks.
- [ ] Run sustained gameplay and measure frame rate, rail droop, thermal behavior and battery runtime.
- [ ] Test safe USB MSC ownership handoff and filesystem remount/eject.

A behavioral signal test does not replace electrical simulation, KiCad ERC/DRC, CAM inspection or first-article testing.
