# BudgetBoy Rev A power design

**Status: candidate topology for schematic capture; component values and thermal limits still require datasheet-level review.**

This block is deliberately explicit because an ESP32-S3 handheld cannot safely run from an arbitrary 3.3V LDO connected directly to a one-cell LiPo.

## Proposed power path

```text
USB-C VBUS 5V
   |
   +-- CC1/CC2 Rd resistors (5.1k each), USB ESD / VBUS protection
   |
   v
BQ24074 1-cell charger + dynamic power-path management
   |                         ^
   | OUT / SYS               | BAT
   v                         |
TPS63070 3.3V buck-boost      +---- protected 1S LiPo (with 10k NTC)
   |
   +-- ESP32-S3 module 3V3
   +-- TFT logic/backlight supply (subject to display current details)
   +-- I2S class-D amplifier
   |
   +-- TLV70030-class 3.0V low-noise LDO
           |
           +-- P-channel high-side switch controlled by GPIO42
                   |
                   +-- both analog sticks (3.0V)
```

## Candidate components and why

| Function | Candidate | Reason / design caveat |
|---|---|---|
| Charger and power path | TI BQ24074 | Single-cell charger with integrated dynamic power-path management, input current limiting, thermal regulation and battery temperature monitoring. Set USB input and charge current conservatively (initial target 500 mA); validate the resistor-programmed limits and thermal dissipation. |
| Main 3.3V rail | TI TPS63070 | Buck-boost topology accepts a one-cell battery/power-path voltage above or below 3.3V. TI specifies up to 2A output in buck and boost modes; still verify the 3.3V operating point, inductor, capacitor, PCB thermal performance and load transients. |
| Stick analog rail | 3.0V low-noise LDO, TLV70030-class | Only powers four 10k stick potentiometers; exact package and stability caps to be selected. |
| Stick power gate | Small P-channel MOSFET, AO3401A-class | Defaults OFF with gate pulled to source; GPIO42 pulls gate low after startup to enable the stick rail. Confirm gate threshold, RDS(on), leakage and footprint. |
| Battery | Protected 1S LiPo with 10k NTC | Must have protection and continuous discharge rating suitable for the converter input current; do not choose the cell only by capacity. |

These are candidate part families, not a released BOM. Check lifecycle, availability, package pinout, recommended external components and exact orderable suffix before schematic capture.

## Current and thermal constraints

- Espressif recommends a 3.3V supply capable of at least 500mA for the ESP32-S3 alone. The display, audio amplifier and SD card add to that load.
- Design the main rail for at least 1A continuous and short higher transients; the TPS63070 candidate provides more output-current headroom than the TPS63031 alternative.
- At a 3.3V, 1.5A output load, the rail supplies 4.95W. At a 3.0V battery and 85% conversion efficiency, battery current is approximately 1.94A. The battery, protection FETs, connector and PCB copper must tolerate that load.
- BQ24074 is a linear charger. At 5V input and 500mA charge current, charger dissipation can approach roughly (5.0V - 3.7V) × 0.5A = 0.65W before thermal regulation. Provide the required exposed-pad copper and validate junction temperature; do not blindly set charge current to 1.5A.
- The USB input-current limit must account for the system load. The battery may supplement brief peaks through the power path; it does not make an undersized USB source or charger thermal design disappear.
- Add at least 10µF at the main power entry and local bulk/ceramic decoupling at the ESP32 module. Follow the module reference schematic and layout guidelines.
- Use a hardware undervoltage cutoff / brownout-safe shutdown strategy so the console does not repeatedly brown out as the cell discharges.

## Operating behavior

- Console may operate while USB is connected only through the charger's designed power-path output.
- Charger controls battery current independently of system load; do not wire the system directly across the battery and assume charge termination will remain correct.
- Battery NTC must be connected to the charger's temperature-sense input using the datasheet's recommended network.
- The 3.3V rail is generated from the charger's system output/battery path by the buck-boost converter, not from the 3.0V analog LDO.
- Joystick rail is off during reset. ADC nodes have 100k pulldowns. After at least 10ms from CHIP_PU, firmware asserts GPIO42 to enable the P-MOSFET and waits 1ms before sampling.

## Layout rules

- Keep TPS63070 switching loop (IC, inductor, input/output capacitors) extremely compact and follow TI's reference layout.
- Keep the switch node away from the ESP32 antenna, ADC stick inputs, TFT flex and audio input.
- Use a continuous ground plane; keep speaker and converter return currents out of the ADC reference path.
- Place BQ24074 close to USB-C and battery connectors; provide exposed-pad copper and thermal vias as required by its datasheet.
- Place the main 10µF/1µF/100nF decoupling close to the ESP32 module power pins.
- Place battery connector polarity and NTC labels clearly on silkscreen.

## References

- [Espressif ESP32-S3 schematic checklist](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html) — 3.3V supply and current recommendations, decoupling and power entry.
- [Espressif ESP32-S3 PCB layout guidance](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html) — two-layer and four-layer layout recommendations.
- [TI BQ24074 datasheet](https://www.ti.com/lit/ds/symlink/bq24074.pdf) — power-path, USB current limits, charging and thermal behavior.
- [TI TPS63070 product/datasheet](https://www.ti.com/product/TPS63070) — 2A buck/boost current capability and operating range.

## Still required before release

Run the exact BQ24074 resistor programming and thermal calculations, TPS63070 inductor/capacitor and loop-layout design, battery discharge/NTC compatibility, USB-C input protection review, and load-step simulation using the final component values. Do not fabricate from this candidate topology alone.
