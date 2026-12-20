# Fabrication release checklist

**Current state: BLOCKED — no fabrication files are approved.**

- [ ] Exact ESP32-P4 module MPN, revision and land pattern selected.
- [ ] ESP32-C6 integration and antenna strategy selected.
- [ ] Module vendor reference schematic and layout rules reviewed.
- [ ] External 64 MB NOR exact MPN, package, voltage and timing verified.
- [ ] 4 GB eMMC exact MPN, BGA land pattern, rails, decoupling and SDMMC timing verified.
- [ ] Exact IPS display MPN and FPC drawing frozen.
- [ ] Battery, charger, protection and power-path topology frozen.
- [ ] USB-C CC, ESD, VBUS protection and data routing reviewed.
- [ ] Joystick and trigger ADC mapping implemented.
- [ ] Expansion connector pinout, current limits and protection finalized.
- [ ] Schematic ERC clean; exceptions documented.
- [ ] PCB DRC clean; no unrouted nets; clearances reviewed.
- [ ] High-speed interfaces, return paths and antenna keepout reviewed.
- [ ] Thermal and peak-current budgets measured or simulated.
- [ ] Gerbers independently inspected in CAM viewer.
- [ ] Drill, BOM, centroid and assembly drawings generated.
- [ ] First prototype power-up and boot tests passed.
- [ ] USB MSC, eMMC, display, audio and controls soak tests passed.

A completed checklist is necessary but not sufficient; first-article testing is still required.