# Rev A gameplay signal flow

This diagram shows the proposed signal routing. It is a logical connection map, not a PCB layout.

```mermaid
flowchart LR
  subgraph Inputs
    KEYS["12 buttons + 12 isolation diodes"]
    STICKS["2 analog sticks"]
  end
  subgraph MCU["ESP32-S3-WROOM-1-N8R8"]
    MATRIX["GPIO matrix scan\nRows 6-9 / Cols 10,21,38"]
    ADC["ADC1\nGPIO 1,2,4,5"]
    CPU["Game logic + renderer"]
    SPI["SPI host\nSCLK 12 / MOSI 11 / MISO 13"]
    I2S["I2S\nBCLK 39 / WS 40 / DOUT 41"]
    USB["Native USB\nGPIO19/20"]
  end
  SD["microSD\nCS 18"]
  TFT["ST7789 TFT\nCS 14 / D-C 15"]
  AMP["Mono class-D I2S amp"]
  SPK["8-ohm speaker"]
  USBPORT["USB-C + ESD"]
  KEYS --> MATRIX --> CPU
  STICKS --> ADC --> CPU
  CPU <--> SPI
  SPI <--> SD
  SPI --> TFT
  CPU --> I2S --> AMP --> SPK
  USBPORT <--> USB
```

## Example simulated gameplay frame

1. The player holds **Right + A + Start**. The row scanner selects the relevant matrix row and reads the matching columns. The diodes isolate keys to prevent ghosting.
2. Both analog sticks are powered only after the reset-time ADC guard. Firmware waits 10 ms after reset, enables the stick rail with GPIO42, waits a further 1 ms for settling, then samples ADC1.
3. Game logic consumes the button states and four stick readings.
4. The storage driver selects the microSD with SD_CS_N (GPIO18), reads a 512-byte block over SPI, then releases the bus.
5. The display driver selects TFT_CS_N (GPIO14), sets D/C (GPIO15), and sends a 240x160 RGB565 framebuffer over the same SPI wires.
6. The audio engine sends mono samples over I2S GPIO39/40/41 to the amplifier.

## Bus budget

A full 240x160 RGB565 frame is 76,800 bytes. At a theoretical 40 MHz TFT SPI clock, raw pixel transfer is 15.36 ms. That is below the 33.33 ms frame interval for 30 fps, but excludes command overhead, DMA setup, CPU work, SD traffic and panel timing. It is a bandwidth sanity check, not a measured 30-fps result. SD starts at 20 MHz and the SPI peripheral is reconfigured between SD and TFT transactions.

## Electrical conditions to preserve

- Never assert both TFT_CS_N and SD_CS_N at once.
- Keep native USB on GPIO19/20.
- Do not use strapping pins GPIO0/3/45/46.
- GPIO39–42 overlap with pad-JTAG functions; use USB serial/JTAG for development or document the chosen JTAG configuration.
- The joystick rail must remain off through the first 5 ms after CHIP_PU; 10 ms is the firmware target. ADC input pulldowns keep the pins low while the sticks are unpowered.
- Exact power, charger, USB ESD, display backlight/reset and audio components remain to be selected and electrically checked.
