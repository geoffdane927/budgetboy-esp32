# Hardware source

Rev A electrical design baseline: ESP32-S3-WROOM-1-N8R8, 2.0-inch SPI TFT, microSD, 4x3 diode button matrix, two ADC1 analog sticks, mono I2S audio and single-cell LiPo.

- [rev-a-electrical-design.md](rev-a-electrical-design.md): corrected module GPIO map, circuit topology and layout rules.
- [rev-a-pinmap.csv](rev-a-pinmap.csv): machine-readable signal assignment.\n- [gameplay-signal-flow.md](gameplay-signal-flow.md): gameplay signal diagram and frame-transfer estimate.
- [simulate_rev_a.py](simulate_rev_a.py): behavioural signal-routing test.
- [simulation-report.json](simulation-report.json): recorded test result and limitations.

**No KiCad schematic or routed PCB exists yet.** The repository began with architecture documents only. These files verify and document the proposed signal topology; they are not manufacturing data.

Planned KiCad deliverables:
- `BudgetBoy.kicad_pro`
- `BudgetBoy.kicad_sch`
- `BudgetBoy.kicad_pcb`
- Gerbers and drill files after ERC/DRC
- BOM, pick-and-place and assembly drawing

Board target: two layers, approximately 125 x 65 mm pending mechanical placement. The ESP32 antenna keepout, USB-C ESD, battery charger/power-path, regulator peak-current and thermal behavior, ADC startup, display reset/backlight and audio current returns must be reviewed before release.
