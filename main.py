from entidades.paranoia import Paranoia
from excepciones.paranoiaerror import ParanoiaError
from txtanim import typewriter
try:

    print("¿cuál es tu pregunta? espero que no seas un rojo")

    mensaje = str(input())

    ia = Paranoia(mensaje)

    respuesta = ia.responder()

    typewriter(respuesta, speed=0.05)


except ParanoiaError as ex:
    print(ex.mensaje)
