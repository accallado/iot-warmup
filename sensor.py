from machine import Pin, I2C
import time
import bme280_float as bme280

i2c = I2C(0, sda=Pin(6), scl=Pin(7), freq=100000)
print("Found:", [hex(a) for a in i2c.scan()])

chip = i2c.readfrom_mem(0x76, 0xD0, 1)[0]   # chip ID register
print("Chip:", {0x60: "BME280", 0x58: "BMP280"}.get(chip, hex(chip)))

bme = bme280.BME280(i2c=i2c, address=0x76,
      mode=(bme280.BME280_OSAMPLE_1,    # humidity
            bme280.BME280_OSAMPLE_16,   # temperature
            bme280.BME280_OSAMPLE_16))  # pressure

while True:
    t, p, h = bme.read_compensated_data()   # deg C, Pa, % RH
    print("%.1f C   %.1f hPa   %.0f %%" % (t, p / 100, h))
    time.sleep(2)
