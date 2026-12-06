from machine import Pin
import neopixel, time

led = neopixel.NeoPixel(Pin(8), 1)   # the C6's RGB LED is on GPIO8
colors = [(20, 0, 0), (0, 20, 0), (0, 0, 20)]

while True:
    for c in colors:
        led[0] = c
        led.write()
        time.sleep(0.05)
