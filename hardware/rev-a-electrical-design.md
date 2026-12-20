# BudgetBoy Rev A — corrected electrical design and signal map

**Status: preliminary, signal-map reviewed; NOT a routed or fabrication-ready PCB.** The previous pin assignment was invalid: GPIO47/48 are not exposed on the selected ESP32-S3-WROOM-1 module. This revision removes those assignments and uses only GPIOs confirmed by the module pinout. The repository previously had no KiCad schematic/layout to edit.

## Target architecture

- ESP32-S3-WROOM-1-N8R8, 8 MB flash + 8 MB PSRAM.
- 2.0-inch 240x320 ST7789 SPI display, landscape, 240x160 game viewport.
- microSD in SPI mode, sharing the display SPI bus.
- D-pad, ABXY, Start, Select, L/R through a 4x3 diode-isolated button matrix.
- Two 2-axis analog sticks on ADC1.
- Mono I2S audio amplifier and 8-ohm speaker.
- USB-C device/charging connector; native USB D-/D+ on GPIO19/20.
- Two-layer PCB target. No eMMC, P4, C6 or separate asset NOR.

## Corrected GPIO assignment

The ESP32-S3-WROOM-1 module exposes GPIO0–GPIO21 and GPIO38–GPIO42 (plus strapping pins GPIO45/46); GPIO47/48 are not module pads. GPIO0, GPIO3, GPIO45 and GPIO46 are left unused for boot/strap safety. GPIO19/20 are reserved for native USB.

| Signal | GPIO | Destination / notes |
|---|---:|---|
| SPI_SCLK | 12 | TFT and microSD shared clock |
| SPI_MOSI | 11 | TFT and microSD shared data out |
| SPI_MISO | 13 | microSD data out; TFT MISO unused |
| TFT_CS_N | 14 | Active-low display chip select |
| TFT_D_C | 15 | Display command/data select |
| SD_CS_N | 18 | Active-low microSD chip select |
| MATRIX_ROW0..3 | 6, 7, 8, 9 | MCU drives one row low at a time |
| MATRIX_COL0..2 | 10, 21, 38 | Inputs with pull-ups |
| STICK_LX | 1 | ADC1_CH0 |
| STICK_LY | 2 | ADC1_CH1 |
| STICK_RX | 4 | ADC1_CH3 |
| STICK_RY | 5 | ADC1_CH4 |
| I2S_BCLK | 39 | Audio bit clock |
| I2S_WS | 40 | Audio word select |
| I2S_DOUT | 41 | Mono audio data |
| STICK_PWR_EN | 42 | Enables high-side P-MOSFET for stick 3.0V rail after startup |
| USB_D- | 19 | Native USB D- |
| USB_D+ | 20 | Native USB D+ |
| UART0_TXD | module U0TXD pad | Debug/programming test pad; not counted as GPIO |
| UART0_RXD | module U0RXD pad | Debug/programming test pad; not counted as GPIO |

GPIO39–GPIO42 also have JTAG functions on the chip. Rev A uses native USB serial/JTAG on GPIO19/20; do not simultaneously assign an external pad-JTAG debugger to GPIO39–42. Firmware must configure I2S on GPIO39–41.

## Button matrix wiring

The 12 keys are wired as a 4-row x 3-column matrix:

| Row | Column 0 | Column 1 | Column 2 |
|---|---|---|---|
| R0 | Up | Down | Left |
| R1 | Right | A | B |
| R2 | X | Y | Start |
| R3 | Select | L | R |

Each key has its own small-signal diode. Diode **anode connects to the column** and **cathode (band) connects to the row**. The three column lines have pull-ups. Firmware drives one row low at a time while the other rows are high-impedance, then samples columns. This direction allows column-to-row current and prevents multi-key ghost paths. Verify diode orientation in the schematic and silkscreen/test fixture.

## Analog-stick startup protection

GPIO1/2/4/5 are ADC1 inputs. Espressif's hardware guidance warns that ADC inputs must remain at or below 1.4 V or above 2.0 V during the first 5 ms after CHIP_PU rises. A centered potentiometer can sit near 1.5 V, so do not power the sticks immediately at reset.

Rev A solution:
1. Feed the sticks from a quiet 3.0 V analog rail through a high-side P-channel MOSFET.
2. Pull the MOSFET gate up to its source so the rail defaults OFF during reset.
3. Put 100 kΩ pulldowns on the four ADC input nodes so they remain near 0 V while the stick rail is off.
4. GPIO42 enables the rail only after firmware waits at least 10 ms after reset.
5. Add a small series resistor and 100 nF filter capacitor at each ADC input. Calibrate min/center/max in firmware.

This is a proposed topology; choose the exact MOSFET/LDO and verify leakage, startup, ADC limits and analog settling before layout.

## Shared SPI bus behaviour

TFT and SD share SCLK/MOSI/MISO. TFT uses CS GPIO14 and D/C GPIO15. SD uses CS GPIO18. Only one CS may be low at a time. TFT MISO is not connected if the selected display module does not need readback. Add local decoupling and short bus branches. Firmware must finish an SD transaction and release SD_CS_N before selecting TFT_CS_N, and vice versa. Reconfigure the SPI clock per device: initial target 20 MHz for SD and 40 MHz for TFT, subject to the exact card and display module specifications. The behavioral model estimates a 240x160 RGB565 full-frame transfer at 40 MHz as 15.36 ms (theoretical, no command/driver overhead); this leaves room inside a 33.33 ms 30-fps budget but does not prove real frame rate.

## Display reset/backlight

The display reset is not assigned a GPIO in this pin-constrained design. Use an RC power-on reset only if the selected ST7789 module datasheet permits it and the reset pulse meets its timing; otherwise reclaim a GPIO by removing an optional feature or use a tiny I/O expander. The backlight is tied to the panel supply only if the chosen display module includes its own current limiting. For a bare panel, add a calculated LED current resistor/driver; do not connect a bare LED string directly to 3V3.

## Power architecture — still needs component selection

- USB-C receptacle as a USB device: 5.1 kΩ Rd on CC1 and CC2; ESD protection on D+/D-; VBUS protection.
- Protected 1-cell LiPo connector and charger with power-path/load sharing if play-while-charging is required.
- 3.3 V regulator must support the ESP32-S3 peak current plus display and audio loads; do not assume a small 500 mA LDO is adequate without thermal/transient analysis.
- Stable 3.0 V analog rail for joystick pots, switched by the P-MOSFET above.
- Audio amplifier supply decoupling and speaker current return kept away from ADC ground routing.
- Exact charger, buck-boost/regulator, battery protection, ESD and audio parts remain TBD. Do not route power based on an unselected generic part.

## Gameplay signal path

1. D-pad/action/shoulder button presses close one switch in the matrix. Firmware scans GPIO6–9 row outputs and GPIO10/21/38 column inputs; diode isolation prevents phantom presses.
2. Joystick wipers produce analog voltages on GPIO1/2/4/5 after GPIO42 enables their supply. Firmware samples ADC1 and applies calibration/dead-zone filtering.
3. Game logic consumes button states and stick values.
4. Game package/asset reads go from microSD through SPI_MISO/MOSI/SCLK with SD_CS_N low.
5. After SD_CS_N returns high, framebuffer writes go to the ST7789 over SPI_MOSI/SCLK with TFT_CS_N low and D/C selecting command/data.
6. Audio samples leave I2S DOUT with BCLK/WS and enter the mono class-D amplifier, then the speaker.
7. USB-C data uses GPIO19/20. USB mass-storage firmware must unmount the microSD filesystem before handing it to the host.

## Verification status

A behavioural routing test is in `hardware/simulate_rev_a.py`, with output in `hardware/simulation-report.json`. It checks pin availability, no duplicate GPIO assignments, button matrix scanning, ADC startup sequencing, exclusive SPI chip selects, and distinct I2S lines. It is **not** SPICE, signal-integrity, power-integrity, RF, thermal, throughput or KiCad ERC/DRC simulation.

## Remaining release blockers

- Select exact ESP32 module, display module/FPC, microSD socket, charger, 3.3 V buck-boost, 3.0 V LDO, P-MOSFET, audio amp, USB-C and battery MPNs.
- Confirm all chosen footprints and exact module pad numbering from manufacturer datasheets.
- Create actual KiCad schematic and 2-layer routed PCB; run ERC/DRC.
- Check antenna keepout, return-current paths, USB routing, battery/charger thermal limits and regulator load-step response.
- Confirm display reset/backlight electrical details against the exact panel.
- Build prototype and benchmark SPI display throughput and Driv3r-style rendering before claiming frame-rate targets.


## Primary references

- [Espressif ESP32-S3-WROOM-1 / WROOM-1U datasheet](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) — module pinout, module pad names and antenna keepout.
- [Espressif ESP32-S3 GPIO guide](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html) — GPIO availability and ADC-capable pins.
- [Espressif ESP32-S3 hardware design guidelines](https://documentation.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html) — ADC startup voltage condition and schematic review guidance.
- [ST7789 2.0-inch module example datasheet](https://surenoo.tech/download/05_SSP/SSP0200A-240320.pdf) — example interface only; not a frozen procurement part.
