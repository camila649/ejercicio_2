class Tortuga:
    def __init__(self):
        self.posicion_x = 0

    def adelante(self, pasosadelante):
        self.posicion_x = self.posicion_x + pasosadelante
        print("-" * pasosadelante + ">")

    def abajo(self, pasosabajo):
        
        print((" " * self.posicion_x + "|\n") * pasosabajo, end="")
        print(" " * self.posicion_x, end="v")

    def reiniciar(self):
        # Resetea la posición horizontal a 0
        self.posicion_x = 0