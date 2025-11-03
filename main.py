from terrestres import Auto, Motocicleta

# Crear objetos
auto1 = Auto("Honda", "Civic", 4)
moto1 = Motocicleta("Yamaha", "R1", "deportiva")

# Métodos heredados y propios
auto1.encender()
auto1.acelerar()
print("\n")

moto1.encender()
moto1.acelerar()
print("\n")

auto1.tocar_claxon()
moto1.hacer_caballito()
print("\n")

auto1.apagar()
moto1.apagar()