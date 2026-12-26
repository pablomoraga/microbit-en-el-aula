from microbit import *
import math

def fuerza():
    x, y, z = accelerometer.get_values()
    return math.sqrt(x * x + y * y + z * z)

vuelo = 0
while True:
    if fuerza() < 300:
        inicio = running_time()
        while fuerza() < 300:
            pass
        vuelo = running_time() - inicio
        if vuelo > 100:
            display.scroll(vuelo)
    if button_a.was_pressed():
        display.scroll(vuelo * vuelo * 981 // 8000000)
