# BudgetBoy Rev A cost target (CAD)

The P4 architecture is superseded. Rev A is a DIY-assembled ESP32-S3 design with microSD, a small SPI display and a two-layer PCB. This target is intentionally aggressive and is not a supplier quotation.

## Target BOM

| Item | Target CAD |
|---|---:|
| ESP32-S3-WROOM-1-N8R8 module | $5.00 |
| 2.0-inch SPI TFT | $5.00 |
| Two-layer PCB (small-batch share) | $5.00 |
| microSD socket | $0.80 |
| Buttons, D-pad contacts and two analog sticks | $4.50 |
| Protected 1-cell LiPo with NTC | $6.00 |
| Charger/power-path, 3.3V buck-boost, 3.0V LDO and stick switch | $9.00 |
| USB-C, ESD and connectors | $2.00 |
| Mono audio amplifier and speaker | $1.50 |
| Passives, switches and test pads | $2.20 |
| Simple 3D-printed enclosure / hardware allowance | $4.00 |
| **Target total** | **$45.00** |

This is a target for parts and a basic enclosure before shipping, tax, assembly labor, stencil/setup fees, certification, yield loss and replacement parts. A one-off shipped prototype may exceed CAD $50. The power block was increased from the earlier estimate because the ESP32-S3 needs a properly sized 3.3V rail; a tiny 500mA LDO is not an acceptable shortcut for the complete handheld.

## Candidate power parts

- TI BQ24074: single-cell charger with dynamic power-path management. The proposed design starts with conservative 500mA USB/charge limits and a battery NTC; verify the exact resistor settings and thermal performance.
- TI TPS63070: 3.3V buck-boost candidate with 2A output-current capability in buck and boost modes. Verify inductor, capacitors, load-step response and PCB thermal behavior.
- TLV70030-class LDO and AO3401A-class P-channel MOSFET for the switched 3.0V joystick rail.

Candidate parts are not yet frozen. Availability, suffix, package, footprint and final values must be checked before ordering.

## Cost controls

- ESP32-S3 module with flash and PSRAM integrated.
- No P4, C6, eMMC or external 64 MB NOR.
- Two-layer board, but retain a continuous bottom ground plane and minimize bottom traces.
- SPI display instead of RGB/parallel display.
- microSD instead of soldered mass storage.
- Digital L/R shoulder buttons; omit analog triggers.
- Mono audio.
- Keep analog sticks only if their sourced cost and mechanical fit stay within budget; otherwise retain footprints but allow a no-stick assembly option.

## Performance trade-off

This budget supports a native ESP32-S3 game console, not guaranteed full-speed GBA emulation. GBA-style 2D and selected low-poly 3D homebrew are the target. Driv3r-inspired driving graphics must be validated with a real prototype.
