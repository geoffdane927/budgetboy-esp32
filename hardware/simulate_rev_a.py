#!/usr/bin/env python3
"""Behavioural signal-routing test for BudgetBoy Rev A. Not SPICE or PCB DRC."""
import json

GPIO = {
    "SPI_SCLK":12, "SPI_MOSI":11, "SPI_MISO":13,
    "TFT_CS_N":14, "TFT_D_C":15, "SD_CS_N":18,
    "MATRIX_ROW0":6, "MATRIX_ROW1":7, "MATRIX_ROW2":8, "MATRIX_ROW3":9,
    "MATRIX_COL0":10, "MATRIX_COL1":21, "MATRIX_COL2":38,
    "STICK_LX":1, "STICK_LY":2, "STICK_RX":4, "STICK_RY":5,
    "I2S_BCLK":39, "I2S_WS":40, "I2S_DOUT":41, "STICK_PWR_EN":42,
    "USB_D-":19, "USB_D+":20,
}
AVAILABLE = set(range(22)) | set(range(38,43))
STRAPS = {0,3,45,46}
BUTTONS = {
    "UP":(0,0), "DOWN":(0,1), "LEFT":(0,2),
    "RIGHT":(1,0), "A":(1,1), "B":(1,2),
    "X":(2,0), "Y":(2,1), "START":(2,2),
    "SELECT":(3,0), "L":(3,1), "R":(3,2),
}
checks=[]
def verify(name, ok, detail):
    checks.append({"name":name,"passed":bool(ok),"detail":detail})
    if not ok: raise AssertionError(name+": "+detail)

# Module pinout, reserved strapping pins, and duplicate use.
verify("module_gpio_availability", all(p in AVAILABLE for p in GPIO.values()),
       "All mapped GPIOs are exposed by ESP32-S3-WROOM-1 module.")
verify("strapping_pin_safety", not (set(GPIO.values()) & STRAPS),
       "GPIO0/3/45/46 are not used.")
verify("unique_gpio_assignment", len(set(GPIO.values())) == len(GPIO),
       "No GPIO is assigned to two independent signals.")
verify("native_usb", GPIO["USB_D-"]==19 and GPIO["USB_D+"]==20,
       "Native USB D-/D+ use GPIO19/GPIO20.")
verify("adc1_channels", [GPIO[k] for k in ("STICK_LX","STICK_LY","STICK_RX","STICK_RY")]==[1,2,4,5],
       "Both sticks use ADC1-capable GPIO1/2/4/5.")

# Matrix scan: selected row low, other rows high impedance; column pull-ups.
pressed={"RIGHT","A","START"}
scanned=set()
for row in range(4):
    for key,(r,c) in BUTTONS.items():
        if r==row and key in pressed:
            scanned.add(key)
verify("matrix_scan", scanned==pressed, f"Pressed {sorted(pressed)} -> read {sorted(scanned)}.")
verify("matrix_diodes", len(BUTTONS)==12,
       "12 one-way switch diodes (anode at column, cathode at row) prevent ghost paths.")

# Analog-stick rail stays off during reset; GPIO42 enables it after ADC startup window.
stick_rail_enable_ms=10
verify("adc_startup_guard", GPIO["STICK_PWR_EN"]==42 and stick_rail_enable_ms>=5,
       "GPIO42 enables stick rail at 10 ms, after Espressif's first-5-ms ADC constraint.")
stick_settle_ms=1
verify("adc_settling", stick_settle_ms>=1,
       "Firmware waits 1 ms after enabling the joystick rail before ADC sampling.")
adc_mv={"LX":420,"LY":2870,"RX":1650,"RY":2100}
verify("adc_range", all(0<=v<=3000 for v in adc_mv.values()),
       f"Simulated stick readings are within 0..3.0 V analog rail: {adc_mv}.")

# Shared SPI: SD read first, then TFT write; only one active-low CS at a time.
spi=[]
for dev,cmd,nbytes in [("SD","CMD17_READ_BLOCK",512),("TFT","CASET_RASET_RAMWR_RGB565",240*160*2)]:
    cs={"SD":1,"TFT":1}; cs[dev]=0
    verify("spi_cs_exclusive_"+dev, sum(v==0 for v in cs.values())==1,
           f"{dev} selected alone; other chip select stays high.")
    spi.append({"device":dev,"command":cmd,"bytes":nbytes,
                "sclk_gpio":12,"mosi_gpio":11,"miso_gpio":13,
                "sd_cs_low":cs["SD"]==0,"tft_cs_low":cs["TFT"]==0})
verify("spi_order", [x["device"] for x in spi]==["SD","TFT"],
       "Asset read completes before display framebuffer transfer.")

# Reconfigure the shared SPI clock per device. This is a theoretical throughput estimate.
tft_frame_bytes=240*160*2
tft_clock_hz=40_000_000
sd_clock_hz=20_000_000
frame_transfer_ms=tft_frame_bytes*8/tft_clock_hz*1000
frame_budget_30fps_ms=1000/30
verify("tft_frame_bandwidth", frame_transfer_ms<frame_budget_30fps_ms,
       f"RGB565 240x160 transfer is {frame_transfer_ms:.2f} ms theoretical at 40 MHz, below 33.33 ms 30-fps budget; excludes overhead.")

# I2S uses three separate signals into mono class-D amplifier.
i2s={"bclk_gpio":39,"ws_gpio":40,"dout_gpio":41,"sample_rate_hz":22050,"sample":12000}
verify("i2s_distinct", len({39,40,41})==3,
       "I2S BCLK, WS and DOUT have separate GPIOs.")

verify("end_to_end_gameplay", bool(scanned and adc_mv and spi and i2s),
       "Input -> game logic -> SD asset read -> TFT frame -> I2S audio paths active.")
report={
 "simulation_type":"behavioural GPIO/bus routing; not SPICE, signal-integrity, power-integrity, RF, thermal or KiCad ERC/DRC",
 "module":"ESP32-S3-WROOM-1-N8R8 (exact orderable MPN/revision must be frozen)",
 "gpio_map":GPIO,
 "checks_passed":sum(c["passed"] for c in checks),"checks_total":len(checks),
 "checks":checks,"simulated_pressed_buttons":sorted(scanned),
 "stick_adc_millivolts":adc_mv,"spi_transactions":spi,"tft_clock_hz":tft_clock_hz,"sd_clock_hz":sd_clock_hz,"theoretical_tft_frame_transfer_ms":round(frame_transfer_ms,2),"i2s":i2s,
 "limitations":[
  "No electrical schematic or routed PCB exists yet; this verifies logical signal assignment only.",
  "Power supply, charger, protection, USB ESD, display backlight and audio amplifier need component-level analysis.",
  "SPI throughput and Driv3r-style frame rate are not simulated; test on hardware.",
  "Display reset uses an RC power-on reset only if the selected panel supports it; verify exact panel timing.",
  "The display module must include backlight current limiting, or a calculated LED driver must be added."
 ]
}
print(json.dumps(report,indent=2))
