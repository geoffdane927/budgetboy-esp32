# Hardware architecture

## Recommended first-revision topology

Use an ESP32-P4-WIFI6-M-class module platform rather than routing the bare P4 and high-speed memory on revision A. This module class is advertised with 32 MB PSRAM and 32 MB NOR flash; an ESP32-C6 provides wireless connectivity. The P4 is the game processor; the C6 is not a second game CPU.

### Memory map
- Module onboard NOR: firmware and boot chain. Do not assume it is freely interchangeable with external flash.
- 32 MB PSRAM: working memory, framebuffers, textures and geometry.
- External 64 MB SPI NOR: asset cache and game resources on a dedicated SPI host after pin and bus validation.
- 4 GB eMMC: game packages and saves, connected to P4 SDMMC 4-bit interface.
- FAT32 game partition capped to 1 GiB if the requested 1 GB library limit is retained; remaining capacity for saves and metadata.

## Boot and USB behaviour
1. Sample START at reset using a pulled-up GPIO.
2. If START is held, enter game manager.
3. Otherwise boot shell / last-selected game.
4. Game manager indexes .bboy packages on eMMC.
5. USB transfer mode unmounts local filesystem and exposes the game partition as USB MSC.
6. After host eject/disconnect, firmware remounts, validates and indexes files.

Never mount the same FAT filesystem locally and on the host simultaneously. Provide a safe-eject screen.

## Display
Use a 2.8-inch 240x320 ST7789V2 IPS panel as the cost-sensitive first revision. Freeze the exact manufacturer part number and obtain its drawing before selecting the FPC connector. A generic controller-compatible description is not a procurement specification.

## 3D expectations
The P4 is a stronger platform than RP2040/S3, but is not a PlayStation-compatible GPU. Software must implement geometry, depth, texture sampling and game runtime. Describe the goal as PS1-inspired low-poly homebrew, not guaranteed PS1 emulation.

## Expansion connector
Provide keyed 2x10, 2.00 mm connector with 3V3, optional fused VBAT, USB 5V input (not driven outward unless enabled), four grounds, UART TX/RX, I2C SDA/SCL, SPI SCK/MOSI/MISO/CS, four GPIO/interrupt pins, RESET and ID/detect. Exact pin assignment must be captured in schematic and firmware header. Not hot-plug safe by default.

## Power and safety
Single-cell protected Li-ion/LiPo; charger with power-path management; separate regulated rails for compute, display/backlight and audio as needed; USB-C CC and ESD protection; battery NTC; reverse-current and brownout analysis. Never connect raw battery voltage directly to 3V3 peripherals.