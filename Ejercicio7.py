"""
7. Sistema de transporte público
Crea un sistema para registrar diferentes tipos de transporte público:
1.	Define una clase base llamada TransportePublico con los atributos:
o	tipo: el tipo de transporte (e.g., autobús, tren).
o	capacidad: el número máximo de pasajeros.
2.	Implementa el método mostrar_info(), que imprime los detalles básicos del transporte.
3.	Crea 2 clases hijas:
o	Autobus: añade el atributo ruta (número o nombre de la ruta).
o	Tren: añade el atributo numero_vagones (cantidad de vagones).
"""

# Clase base
class TransportePublico:

    def __init__(self, tipo, capacidad):
        self.tipo = tipo
        self.capacidad = capacidad

    def mostrar_info(self):
        print(f"Tipo de transporte: {self.tipo}")
        print(f"Capacidad máxima: {self.capacidad} pasajeros")


# Clase hija Autobus
class Autobus(TransportePublico):

    def __init__(self, tipo, capacidad, ruta):
        super().__init__(tipo, capacidad)
        self.ruta = ruta

    # Sobrescritura del método
    def mostrar_info(self):
        super().mostrar_info()
        print(f"Ruta: {self.ruta}")
        print("-" * 40)


# Clase hija Tren
class Tren(TransportePublico):

    def __init__(self, tipo, capacidad, numero_vagones):
        super().__init__(tipo, capacidad)
        self.numero_vagones = numero_vagones

    # Sobrescritura del método
    def mostrar_info(self):
        super().mostrar_info()
        print(f"Número de vagones: {self.numero_vagones}")
        print("-" * 40)



# Objetos Autobus


autobus1 = Autobus("Autobús urbano", 40, "Ruta 101")
autobus2 = Autobus("Autobús intermunicipal", 50, "Ruta Medellín - Envigado")
autobus3 = Autobus("Bus escolar", 30, "Ruta Escolar A")


# Objetos Tren


tren1 = Tren("Metro", 200, 6)
tren2 = Tren("Tren de carga", 120, 12)
tren3 = Tren("Tren turístico", 150, 8)


# Programa principal


# Mostrar información de autobuses
print()
print("*"*40,"Autobuses","*"*40)
autobus1.mostrar_info()
autobus2.mostrar_info()
autobus3.mostrar_info()

# Mostrar información de trenes
print()
print("*"*40,"Trenes","*"*40)
tren1.mostrar_info()
tren2.mostrar_info()
tren3.mostrar_info()