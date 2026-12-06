import network, socket, time
from machine import Pin, I2C
import bme280_float as bme280
from secrets import SSID, PASSWORD

network.hostname("c6-sensor")   # name on your network: c6-sensor.local
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(SSID, PASSWORD)
while not wlan.isconnected():
    time.sleep(0.5)
    
print("Open http://%s or http://c6-sensor.local" % wlan.ifconfig()[0])
# print("Open http://%s" % wlan.ifconfig()[0])

i2c = I2C(0, sda=Pin(6), scl=Pin(7))
bme = bme280.BME280(i2c=i2c, address=0x76,
      mode=(bme280.BME280_OSAMPLE_1,    # humidity
            bme280.BME280_OSAMPLE_16,   # temperature
            bme280.BME280_OSAMPLE_16))  # pressure

PAGE = ('<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width">'
        '<meta http-equiv="refresh" content="5"><title>Workshop</title></head>'
        '<body style="font-family:sans-serif;text-align:center"><h1>Workshop</h1>'
        '<p style="font-size:2em">%.1f &deg;C<br>%.0f %%<br>%.0f hPa</p></body></html>')

s = socket.socket()
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(("0.0.0.0", 80))
s.listen(2)

while True:
    conn, addr = s.accept()
    conn.recv(1024)
    t, p, h = bme.read_compensated_data()
    conn.send("HTTP/1.0 200 OK\r\nContent-Type: text/html\r\n\r\n")
    conn.send(PAGE % (t, h, p / 100))
    conn.close()
