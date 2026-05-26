"""
4. Sistema de vehículos de Carreras
Construye un sistema para gestionar vehículos de carreras.
1.	Crea una clase base llamada VehiculoCarreras con los siguientes atributos:
o	marca: la marca del vehículo.
o	modelo: el modelo del vehículo.
o	velocidad_maxima: la velocidad máxima del vehículo (en km/h).
2.	Implementa el método mostrar_info(), que imprime los detalles básicos del vehículo.
3.	Crea 2 clases hijas:
o	CocheF1: añade el atributo tipo_neumaticos (tipo de llantas utilizadas).
o	MotoGP: añade el atributo tipo_carenado (tipo de estructura aerodinámica).
"""

# Clase base
class VehiculoCarreras:

    def __init__(self, marca, modelo, velocidad_maxima):
        self.marca = marca
        self.modelo = modelo
        self.velocidad_maxima = velocidad_maxima

    def mostrar_info(self):
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Velocidad máxima: {self.velocidad_maxima} km/h")


# Clase hija CocheF1
class CocheF1(VehiculoCarreras):

    def __init__(self, marca, modelo, velocidad_maxima, tipo_neumaticos):
        super().__init__(marca, modelo, velocidad_maxima)
        self.tipo_neumaticos = tipo_neumaticos

    # Sobrescritura del método
    def mostrar_info(self):
        super().mostrar_info()
        print(f"Tipo de neumáticos: {self.tipo_neumaticos}")
        print("-" * 40)


# Clase hija MotoGP
class MotoGP(VehiculoCarreras):

    def __init__(self, marca, modelo, velocidad_maxima, tipo_carenado):
        super().__init__(marca, modelo, velocidad_maxima)
        self.tipo_carenado = tipo_carenado

    # Sobrescritura del método
    def mostrar_info(self):
        super().mostrar_info()
        print(f"Tipo de carenado: {self.tipo_carenado}")
        print("-" * 40)



# Objetos F1


coche1 = CocheF1("Ferrari", "SF-24", 350, "Blandos")
coche2 = CocheF1("Mercedes", "W15", 340, "Medios")
coche3 = CocheF1("Red Bull", "RB20", 355, "Duros")


# Objetos MotoGP


moto1 = MotoGP("Yamaha", "YZR-M1", 320, "Aerodinámico")
moto2 = MotoGP("Ducati", "Desmosedici GP", 360, "Deportivo")
moto3 = MotoGP("Honda", "RC213V", 330, "Ligero")


# Programa principal


# Mostrar información de coches F1
print()
print("*"*40,"Formula 1","*"*40)
coche1.mostrar_info()
coche2.mostrar_info()
coche3.mostrar_info()

# Mostrar información de motos GP
print()
print("*"*40,"Motos GP","*"*40)
moto1.mostrar_info()
moto2.mostrar_info()
moto3.mostrar_info()