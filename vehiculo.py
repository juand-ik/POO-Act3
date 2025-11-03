class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def encender(self):
        print(f"El {self.marca} {self.modelo} está encendido.")

    def acelerar(self):
        print(f"El vehiculo está acelarando.")

    def apagar(self):
        print(f"El {self.marca} {self.modelo} está apagado.")