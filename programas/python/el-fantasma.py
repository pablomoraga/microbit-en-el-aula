from microbit import *
import radio
import math

radio.on()
radio.config(group=5)
while True:
    x, y, z = accelerometer.get_values()
    fuerza = math.sqrt(x * x + y * y + z * z)
    if abs(fuerza - 1024) > 150:
        display.show(Image.GHOST)
        radio.send("fantasma")
        sleep(1000)
    if radio.receive():
        display.clear()
