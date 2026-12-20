# Hardware source

Rev A is now defined around an ESP32-S3-WROOM-1-N8R8 module, 2.0-inch SPI TFT, microSD, two analog sticks, digital controls, mono audio and a 1-cell LiPo supply. See [rev-a-electrical-design.md](rev-a-electrical-design.md) for the preliminary GPIO assignment, circuit blocks and layout rules.

**No routed KiCad PCB or fabrication files exist yet.** The former repository contained architecture documentation only, not an existing board to modify. The Rev A electrical design file is the baseline for creating the actual schematic and layout; it is not a manufacturing release.

Planned KiCad deliverables:
- `BudgetBoy.kicad_pro`
- `BudgetBoy.kicad_sch`
- `BudgetBoy.kicad_pcb`
- Fabrication Gerbers and drill files after ERC/DRC
- BOM, pick-and-place and assembly drawing

Board target: two layers, approximately 125 x 65 mm pending mechanical layout. The ESP32 module antenna keepout, USB-C ESD, battery charging/power-path, 3.3V peak current, analog stick filtering and thermal performance are mandatory design reviews.
