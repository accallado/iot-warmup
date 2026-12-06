# IoT warm-up, Project 1: a Wi-Fi room sensor

An ESP32-C6 board reads temperature, humidity and air pressure from a BME280 sensor and serves the readings as a web page on my home Wi-Fi. Any phone or computer on the network can open it. The board runs MicroPython and needs no computer once it is powered.

Built in one afternoon (5 December 2026), in four sessions: flash and blink, read the sensor, serve the page, write-up.

## Photo

![Breadboard: ESP32-C6 and BME280](photo-breadboard.jpg)

![The page on my phone](photo-phone.png)

## Wiring

Parts:

- Espressif ESP32-C6-DevKitC-1 (8 MB flash)
- ShillehTek GY-BME280, 6-pin version
- ELEGOO 830-point breadboard, 8 jumper wires

The C6 straddles the centre channel: left pins in column b, right pins in column i, rows 1–16, antenna end at row 1. The sensor sits in column c, rows 50–55, away from the board's heat.

| BME280 pin | Connects to | Why |
|---|---|---|
| VCC | 3.3 V rail (from C6 3V3) | Power. Never 5 V. |
| GND | GND rail (from C6 GND) | Ground |
| SCL | GPIO7 | I²C clock |
| SDA | GPIO6 | I²C data |
| CSB | 3.3 V rail | Selects I²C mode (low would select SPI) |
| SDO | GND rail | Sets I²C address 0x76 (3.3 V would give 0x77) |

Wire colours: red = 3.3 V, black or brown = ground, white = SCL, green = SDA.

## Procedure

1. Flash MicroPython v1.29.0 (`ESP32_GENERIC_C6`) at address 0x0 with Espressif's web flasher, through the board's native USB port.
2. Open Viper IDE (browser editor, Chrome or Edge) and connect over USB.
3. Copy these files to the board:
   - `bme280_float.py`: sensor driver by robert-hh (github.com/robert-hh/BME280), MIT-style licence, unchanged.
   - `sensor.py`: prints the I²C scan, the chip ID and a reading every 2 seconds. A wiring test.
   - `main.py`: joins the Wi-Fi and serves the page. Runs by itself at every power-on.
   - `secrets.py`: two lines, `SSID = "…"` and `PASSWORD = "…"`. **Not in this repository.**
4. Press RESET. Open `http://c6-sensor.local`, or the number address the board prints at start-up.

`blink.py` is the first test: it cycles the board's RGB LED (GPIO8) through red, green and blue.

## Numbers

| What | Value |
|---|---|
| Chip | ESP32-C6, revision 1; flash 8 MB |
| Firmware write | 1,967,664 bytes in 7.7 s, MD5 hash verified |
| Board storage used | 16 KiB of about 6 MiB |
| I²C address found | 0x76 |
| Chip ID (register 0xD0) | 0x60 = real BME280 (a BMP280 answers 0x58 and has no humidity sensor) |
| First reading, basement | 18.7 °C (65.7 °F), 52 % relative humidity, 991.9 hPa |
| Pressure at sea level (estimate) | about 1019 hPa: the sensor reads pressure at my elevation; weather reports add about 27 hPa here |
| Oversampling | humidity 1×, temperature 16×, pressure 16× |
| Page refresh | every 5 seconds |
| Factory accuracy (datasheet) | ±1 °C, ±3 % RH, ±1 hPa |

Finger test: holding the sensor raised temperature and humidity within seconds.

## What broke

**The C6 would not go into the breadboard.** The new ELEGOO holes were too tight for 32 pins at once. I opened each hole with a 0.8 mm pick from my iFixit kit. Those holes are now a little loose, so I keep them for the C6 and put thin leads in other rows.

**My BME280 has six pins, not four.** The instructions assumed the four-pin board. The extra pins, CSB and SDO, must not float: CSB picks the bus and SDO picks the address. I tied CSB to 3.3 V and SDO to ground, through the breadboard's power rails, because the C6 has only one free 3V3 hole and one free GND hole.

**The sensor sat too close to the board.** The first plan put it a few rows from the C6, whose chip and regulator warm up when Wi-Fi is on. I moved it to rows 50–55, so it reads the room, not the board.

**"Download" in Viper is not a download.** The green icon saves the open file to the board, not to the Mac. Files on the board are lost if the flash is erased, so I keep copies of every file in this folder.

**c6-sensor.local works on my Mac, not on my Android phone.** Many Android phones do not look up .local names. On the phone I use the number address instead. `ping -c 1 c6-sensor.local` on the Mac shows the number if it changes.

**No reference thermometer.** I could not check the temperature reading against a second instrument, so the reading has the factory accuracy only (±1 °C). Calibration waits for a thermometer.

**Not a fault:** Viper's code checker flags a `.format()` string in the driver. It is a style warning; the code runs, and I left the driver unchanged.
