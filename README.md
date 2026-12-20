# BudgetBoy ESP32 — low-cost GBA-style handheld

**Status: preliminary Rev A electrical design / NOT RELEASED FOR FABRICATION.**

Rev A uses a single ESP32-S3-WROOM-1-N8R8 module, SPI display and microSD to target the CAD $50 budget. The original repository contained no PCB layout; this is an electrical design baseline, not a modified or routed board.

## Rev A architecture

- ESP32-S3-WROOM-1-N8R8, 8 MB flash and 8 MB PSRAM.
- 2.0-inch 240x320 ST7789 SPI TFT, landscape, 240x160 logical game viewport.
- microSD game storage; no eMMC or separate asset NOR.
- D-pad, ABXY, Start/Select and L/R via a diode-isolated 4x3 button matrix.
- Two analog sticks on ADC1.
- Mono I2S audio output.
- Protected single-cell LiPo, USB-C charging and regulated power.
- Two-layer PCB target.
- USB-C PC transfer; firmware must unmount microSD before host USB mass-storage access.

## Signal verification

The corrected GPIO map uses only pins exposed by the selected WROOM-1 module. It avoids GPIO0/3/45/46 strapping pins and reserves GPIO19/20 for native USB. GPIO47/48 from the earlier draft have been removed. See [hardware/rev-a-electrical-design.md](hardware/rev-a-electrical-design.md) and [hardware/rev-a-pinmap.csv](hardware/rev-a-pinmap.csv).

The signal route is diagrammed in [hardware/gameplay-signal-flow.md](hardware/gameplay-signal-flow.md). A behavioural test script and its output are in [hardware/simulate_rev_a.py](hardware/simulate_rev_a.py) and [hardware/simulation-report.json](hardware/simulation-report.json). It passes 16 logical checks, including matrix scanning, ADC startup/settling, SPI chip-select exclusivity, I2S routing and a theoretical TFT transfer budget. It is not SPICE or PCB ERC/DRC. The candidate battery/charger/regulator topology is documented in [hardware/rev-a-power-design.md](hardware/rev-a-power-design.md).

## Performance target

The goal is a native ESP32-S3 game runtime for GBA-style 2D games and selected low-poly 3D effects. A Driv3r-inspired driving demo is the benchmark for road perspective, textured scenery, vehicles and stable frame pacing. This does not promise full-speed emulation of arbitrary GBA ROMs or a port of the original Driv3r. Performance must be measured on physical hardware.

## Cost target

Target BOM: approximately **CAD $45**, an aggressive DIY/small-batch target rather than a supplier quote. Shipping, tax, one-off assembly and battery freight may push a single prototype above $50. See [docs/cost-estimate.md](docs/cost-estimate.md).

## Fabrication status

No KiCad schematic, routed PCB, Gerbers, drill files, pick-and-place data or manufacturing BOM are released. Before ordering, freeze exact MPNs, verify the power and display circuits against manufacturer datasheets, create the KiCad schematic and routed PCB, run ERC/DRC, check antenna/thermal/battery safety, verify enclosure fit, and test a prototype.

## Repository layout

- `hardware/rev-a-electrical-design.md`: corrected signal assignment and electrical design notes.
- `hardware/rev-a-pinmap.csv`: machine-readable pin map.
- `hardware/simulate_rev_a.py`: behavioural gameplay signal test.
- `hardware/simulation-report.json`: recorded simulation output and limitations.
- `docs/`: architecture, cost and release assumptions.
