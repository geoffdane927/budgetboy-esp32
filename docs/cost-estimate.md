# BudgetBoy Rev A cost target (CAD)

The former P4 design exceeded the CAD $50 target and is superseded. Rev A is a DIY-assembled ESP32-S3 design with microSD, a small SPI display and a two-layer PCB.

## Target BOM

| Item | Target CAD |
|---|---:|
| ESP32-S3-WROOM-1-N8R8 module | $5.00 |
| 2.0-inch SPI TFT | $5.00 |
| Two-layer PCB (small-batch share) | $5.00 |
| microSD socket | $0.80 |
| Buttons, D-pad contacts and two analog sticks | $4.50 |
| Protected 1-cell LiPo | $6.00 |
| Charger, power-path and 3.3V regulation | $4.00 |
| USB-C, ESD and connectors | $2.00 |
| Mono audio amplifier and speaker | $1.50 |
| Passives, switches and test pads | $2.20 |
| Simple 3D-printed enclosure / hardware allowance | $4.00 |
| **Target total** | **$40.00** |

This is an aggressive engineering target, not a supplier quote. It excludes shipping, tax, assembly labor, development tools, stencil/setup fees, certification, yield loss and replacement parts. A one-off assembled unit is unlikely to land below CAD $50 after shipping and taxes. The target is most plausible with DIY soldering, economical display/module sourcing and a small batch of PCBs.

## Cost controls

- ESP32-S3 module with flash and PSRAM integrated; do not use bare-chip RF design for Rev A.
- No P4, C6, eMMC or external 64 MB NOR.
- Two-layer board.
- SPI display instead of RGB/parallel display.
- microSD instead of soldered mass storage.
- Digital L/R shoulder buttons; omit analog triggers.
- Mono audio.
- Keep the 2-axis analog sticks only if sourcing supports the budget; they can be replaced with optional unpopulated footprints if cost or layout becomes problematic.

## Performance trade-off

This cost target supports a native ESP32-S3 game console, not a guaranteed full-speed GBA emulator. GBA-style 2D and selected low-poly 3D homebrew are the target. Driv3r-inspired driving graphics must be validated with a real prototype.
