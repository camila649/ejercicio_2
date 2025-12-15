from mini_turtle_oo import Tortuga

def dibujar_escalera(tortuga):
    tortuga.adelante(10)
    tortuga.abajo(4)

    tortuga.adelante(15)
    tortuga.abajo(5)

    tortuga.adelante(20)
    tortuga.abajo(3)

# Crear dos objetos independientes
t1 = Tortuga()
t2 = Tortuga()

print("Dibujo de escalera con la tortuga 1:")
dibujar_escalera(t1)

print("\nDibujo con la tortuga 2:")
t2.adelante(5)
t2.abajo(6)

print("\nReiniciando la tortuga 1...")
t1.reiniciar()

print("\nDibujo después de reiniciar la tortuga 1:")
t1.adelante(5)
t1.abajo(6)
