# BudgetBoy ESP32 — low-cost GBA-style handheld

**Status: preliminary Rev A electrical design / NOT RELEASED FOR FABRICATION.**

The original P4 proposal exceeded the user's hard **CAD $50 target**. Rev A now uses a single ESP32-S3 module, SPI display and microSD storage. The repository did not contain a PCB layout before this change; the new electrical design baseline is in [hardware/rev-a-electrical-design.md](hardware/rev-a-electrical-design.md).

## Rev A architecture

- ESP32-S3-WROOM-1-N8R8 module with 8 MB flash and 8 MB PSRAM.
- 2.0-inch 240x320 ST7789 SPI TFT, used in landscape with a 240x160 logical game viewport.
- microSD game storage; no eMMC or separate 64 MB NOR.
- D-pad, ABXY, Start/Select, L/R and two inexpensive analog sticks.
- Mono speaker output.
- Protected single-cell LiPo, USB-C charging and regulated 3.3V supply.
- Two-layer PCB target to reduce fabrication cost.
- USB-C PC transfer; firmware must unmount the microSD before exposing it to the host as USB mass storage.

## Performance target

The goal is a native ESP32-S3 game runtime for GBA-style 2D games and selected low-poly 3D effects. A Driv3r-inspired driving demo is the benchmark for road perspective, textured scenery, vehicles and stable frame pacing. This does **not** promise full-speed emulation of arbitrary GBA ROMs or a port of the original Driv3r. Performance must be measured on a physical prototype.

## Cost target

Target BOM: approximately **CAD $40**, leaving limited headroom under the CAD $50 goal. This is an aggressive DIY/small-batch target, not a supplier quote. Shipping, tax, one-off assembly and battery freight may put a single prototype above $50. See [docs/cost-estimate.md](docs/cost-estimate.md).

## Fabrication status

No Gerbers, drill files, pick-and-place data or manufacturing BOM are released. The electrical design is preliminary. Before ordering, freeze exact MPNs, verify all ESP32-S3 module pin assignments and power requirements against manufacturer datasheets, create the KiCad schematic and routed PCB, run ERC/DRC, check antenna/thermal/battery safety, verify enclosure fit, and test a prototype.

## Repository layout

- `hardware/rev-a-electrical-design.md`: Rev A electrical architecture, proposed GPIO assignment and layout rules.
- `hardware/`: KiCad source and manufacturing outputs after validation.
- `docs/`: architecture, cost and release assumptions.
- `firmware/`: boot manager, USB MSC, game runtime and graphics engine.
- `mechanical/`: enclosure and control/display fit.
