# -*- coding: utf-8 -*-
"""Actividades a partir de ideas de «The MicroBlocks microbook», de Bernat Romagosa (CC BY-SA 4.0).
Solo se toma la idea: los textos y programas se escriben aparte, en los tres editores."""
from common import practica, P, box
from c_comenzamos import bm
from c_experto import S, J, R
from c_experto_ideas import idea, LIBRO

# =================================================================== Matemáticas
practica('matematicas', 'M15', 'numeros-mayas', 'Números mayas', 2, 'P2', '40 min', ['sistemas de numeración', 'división entera', 'resto'],
    'Los mayas contaban de 20 en 20 y escribían sus cifras con puntos (que valen 1), rayas (que valen 5) y un símbolo especial para el cero. '
    'Convierte la micro:bit en una tabla de cifras mayas: con A y B cambias el número del 0 al 19 y la pantalla lo dibuja.',
    ['Crea la variable <i>n</i> con valor 0.',
     'Crea un programa que dibuje <i>n</i> (en MakeCode, una función; en MicroBlocks, un guion que empieza al recibir el mensaje «dibujar»): [[borrar]] y, si <i>n</i> es 0, dibuja el cero.',
     'Si no es 0: el [[resto]] de <i>n</i> entre 5 dice cuántos puntos van en la fila de arriba, y la división entera de <i>n</i> entre 5 dice cuántas rayas van debajo, de una en una, desde la tercera fila.',
     'Con A resta 1 a <i>n</i> (sin bajar de 0) y con B suma 1 (sin pasar de 19). Después de cada cambio, vuelve a dibujar.',
     'Al tocar el logotipo, muestra <i>n</i> en nuestras cifras y vuelve a dibujar la cifra maya.'],
    ['Por ejemplo, 17 = 3 rayas (15) + 2 puntos: 17 entre 5 da 3 y sobran 2.',
     'En MicroBlocks, la división entre números enteros ya da el cociente sin decimales.',
     'El cero maya se representaba con una concha: aquí la dibujamos como un óvalo con una línea.'],
    '''let n = 0
function dibujar () {
    basic.clearScreen()
    if (n == 0) {
        basic.showLeds(`
            . . . . .
            . # # # .
            # . # . #
            . # # # .
            . . . . .
            `)
    } else {
        for (let i = 0; i <= n % 5 - 1; i++) {
            led.plot(i, 0)
        }
        for (let j = 0; j <= Math.idiv(n, 5) - 1; j++) {
            for (let x = 0; x <= 4; x++) {
                led.plot(x, 2 + j)
            }
        }
    }
}
input.onButtonPressed(Button.A, function () {
    if (n > 0) {
        n += -1
    }
    dibujar()
})
input.onButtonPressed(Button.B, function () {
    if (n < 19) {
        n += 1
    }
    dibujar()
})
input.onLogoEvent(TouchButtonEvent.Pressed, function () {
    basic.showNumber(n)
    dibujar()
})
dibujar()''',
    ("whenStarted\nn = 0\nsendBroadcast 'dibujar'\n---\n"
     "whenBroadcastReceived 'dibujar'\n'[display:mbDisplayOff]'\nif (n == 0) {\n  '[display:mbDisplay]' %d\n} else {\n  for i (n %% 5) {\n    '[display:mbPlot]' i 1\n  }\n  for j (n / 5) {\n    for x 5 {\n      '[display:mbPlot]' x (2 + j)\n    }\n  }\n}\n---\n"
     "whenButtonPressed 'A'\nif (n > 0) {\n  n += -1\n}\nsendBroadcast 'dibujar'\n---\n"
     "whenButtonPressed 'B'\nif (n < 19) {\n  n += 1\n}\nsendBroadcast 'dibujar'\n---\n"
     "whenCondition (touchPin_logoTouched)\nscroll_text n\nsendBroadcast 'dibujar'") % bm('00000', '01110', '10101', '01110', '00000'),
    '''from microbit import *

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
        dibujar()''',
    ['Juego por parejas: una persona dibuja un número maya y la otra lo dice en voz alta.',
     'Con dos placas y la radio, escribe números del 20 al 399: los mayas ponían una cifra encima de otra y la de arriba valía 20 veces más.',
     'Compara con los números romanos: ¿cuál de los dos sistemas tiene cero?'],
    icono='calculadora', fuente=idea('el proyecto final «Maya Numerals» de ' + LIBRO))

# =================================================================== Juegos
practica(S, 'J7', 'el-fantasma', 'El fantasma', 1, 'P2', '30 min', ['radio', 'acelerómetro', 'juego en grupo'],
    'Un juego para moverse por la clase con varias placas. En cada placa vive un fantasma que ve el más mínimo movimiento: '
    'si mueves la tuya demasiado rápido, aparece en tu pantalla y desaparece de las demás. Solo hay un fantasma a la vez: siempre está en la última placa que se ha movido.',
    ['En [[al_iniciar]], [[radio_grupo]] con el mismo número en todas las placas.',
     'En [[para_siempre]], mira la fuerza total del acelerómetro. Quieta, la placa nota 1 g (la gravedad); si la fuerza se aleja de ese valor, es que se ha movido.',
     'Si se ha movido, muestra el fantasma, envía el mensaje «fantasma» con [[radio_enviar_texto]] y haz una [[pausa]] de un segundo.',
     'Con [[radio_recibir_texto]], [[borrar]]: el fantasma se ha ido a otra placa.',
     'Cargad el programa en al menos tres placas y probad a llevarlas de un lado a otro de la clase sin que os pille.'],
    ['La fuerza total se mide en milésimas de g en MakeCode y Python (quieta, unas 1024) y en centésimas de g en MicroBlocks (quieta, unas 100).',
     'Cuanto más pequeño sea el margen (150 o 15), más sensible es el fantasma. Ajustadlo jugando.',
     'Una placa no recibe sus propios mensajes: por eso el fantasma no se borra en la placa que lo envía.'],
    '''radio.setGroup(5)
basic.forever(function () {
    if (Math.abs(input.acceleration(Dimension.Strength) - 1024) > 150) {
        basic.showIcon(IconNames.Ghost)
        radio.sendString("fantasma")
        basic.pause(1000)
    }
})
radio.onReceivedString(function (receivedString) {
    basic.clearScreen()
})''',
    "whenStarted\n'[radio:setGroup]' 5\nforever {\n  fuerza = ('[sensors:acceleration]')\n  if (or (fuerza > 115) (fuerza < 85)) {\n    led_displayImage 'ghost'\n    '[radio:sendString]' 'fantasma'\n    waitMillis 1000\n  }\n}\n---\nwhenCondition ('[radio:messageReceived]')\n'[display:mbDisplayOff]'",
    '''from microbit import *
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
        display.clear()''',
    ['Reto de clase: llevar todas las placas de la puerta a la pizarra. Si el fantasma aparece en la tuya, vuelves a la salida.',
     'Cuenta cuántas veces te ha pillado el fantasma y muéstralo con A.',
     'Que suene un sonido de susto cuando aparezca el fantasma.'],
    group=J, icono='antena', materiales=['Tres o más micro:bits con portapilas'],
    fuente=idea('el proyecto «The Haunted Board» de ' + LIBRO))

# =================================================================== Retos
practica(S, 'R8', 'cuanto-tiempo-vuela', '¿Cuánto tiempo vuela?', 3, 'ESO', '45 min', ['acelerómetro', 'física', 'tiempo'],
    'Mientras cae libremente, la placa no nota la gravedad: su acelerómetro marca casi 0. Aprovecharemos eso para medir cuánto tiempo pasa en el aire al lanzarla y, con una fórmula de física, a qué altura ha subido.',
    ['Sujeta bien el portapilas a la placa con una goma o cinta de doble cara.',
     'En [[para_siempre]], si la fuerza total del acelerómetro baja de 0,3 g, la placa está volando: guarda el [[tiempo]] de ese momento.',
     'Espera [[mientras]] siga por debajo de 0,3 g. Cuando suba, la placa ha aterrizado: calcula cuántos milisegundos ha volado.',
     'Si ha volado más de 100 ms (para no contar pequeños golpes), muestra el tiempo.',
     'Con A, muestra la altura en centímetros: 981 × <i>t</i>² ÷ 8, con <i>t</i> en segundos.',
     'Lanza la placa hacia arriba, poco, y recógela a la misma altura, siempre sobre un cojín o una cama.'],
    ['Si la lanzas y la recoges a la misma altura, sube la mitad del tiempo y baja la otra mitad. Por eso la altura es g × (<i>t</i>/2)² ÷ 2 = g × <i>t</i>² ÷ 8.',
     'Si en vez de lanzarla la dejas caer desde quieta, la altura es g × <i>t</i>² ÷ 2: cuatro veces más con el mismo tiempo.',
     'El acelerómetro mide unas 50 veces por segundo, así que el tiempo tiene un error de unos 20 ms.',
     'En MicroBlocks la fuerza se mide en centésimas de g: 0,3 g es 30.'],
    '''let inicio = 0
let vuelo = 0
basic.forever(function () {
    if (input.acceleration(Dimension.Strength) < 300) {
        inicio = input.runningTime()
        while (input.acceleration(Dimension.Strength) < 300) {
            basic.pause(5)
        }
        vuelo = input.runningTime() - inicio
        if (vuelo > 100) {
            basic.showNumber(vuelo)
        }
    }
})
input.onButtonPressed(Button.A, function () {
    basic.showNumber(Math.round(vuelo * vuelo * 981 / 8000000))
})''',
    "whenCondition (('[sensors:acceleration]') < 30)\nresetTimer\nwaitUntil (('[sensors:acceleration]') > 30)\nvuelo = (timer)\nif (vuelo > 100) {\n  scroll_text vuelo\n}\n---\nwhenButtonPressed 'A'\nscroll_text ((((vuelo * vuelo) / 8000) * 981) / 1000)",
    '''from microbit import *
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
        display.scroll(vuelo * vuelo * 981 // 8000000)''',
    ['Haz cinco lanzamientos, apunta los tiempos y calcula la media.', 'Mide con una cinta métrica la altura real y compárala con la calculada.',
     'Dibuja la gráfica de la fuerza del acelerómetro durante un lanzamiento (en MicroBlocks, con el bloque de gráfica).'],
    group=R, icono='acelerometro', materiales=['Una micro:bit con portapilas bien sujeto', 'Un cojín, una colchoneta o una cama'],
    nota=box('ojo', 'Que no se caiga al suelo', P('Lanza la placa solo unos centímetros y siempre sobre algo blando. Sujeta el portapilas para que no se suelte el conector, '
        'y no lo hagas con el cable USB puesto.')),
    fuente=idea('el proyecto «Free Fall» de ' + LIBRO))
