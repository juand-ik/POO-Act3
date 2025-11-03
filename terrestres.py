from vehiculo import Vehiculo

class Auto(Vehiculo):
    def __init__(self, marca, modelo, puertas):
        super().__init__(marca, modelo)
        self.puertas = puertas

    def tocar_claxon(self):
        print(f"El {self.marca} {self.modelo} toca el claxon: ¡Beep Beep!")


class Motocicleta(Vehiculo):
    def __init__(self, marca, modelo, tipo):
        super().__init__(marca, modelo)
        self.tipo = tipo

    def hacer_caballito(self):
        print(f"La motocicleta {self.marca} {self.modelo} está haciendo un caballito")