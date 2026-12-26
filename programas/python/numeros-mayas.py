from microbit import *

CERO = Image("00000:"
             "09990:"
             "90909:"
             "09990:"
             "00000")
n = 0

def dibujar():
    display.clear()
    if n == 0:
        display.show(CERO)
    else:
        for i in range(n % 5):
            display.set_pixel(i, 0, 9)
        for j in range(n // 5):
            for x in range(5):
                display.set_pixel(x, 2 + j, 9)

dibujar()
while True:
    if button_a.was_pressed() and n > 0:
        n -= 1
        dibujar()
    if button_b.was_pressed() and n < 19:
        n += 1
        dibujar()
    if pin_logo.is_touched():
        display.scroll(n)
        dibujar()
