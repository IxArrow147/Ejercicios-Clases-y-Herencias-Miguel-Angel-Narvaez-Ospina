"""
5. Sistema de mascotas
Crea un programa que registre diferentes tipos de mascotas:
1.	Define una clase base llamada Mascota con los atributos:
o	nombre: el nombre de la mascota.
o	edad: la edad de la mascota (en años).
o	especie: el tipo de animal (e.g., perro, gato).
2.	Implementa el método mostrar_info(), que imprime los detalles básicos de la mascota.
3.	Crea tres clases hijas:
o	Perro: añade el atributo raza y el método ladrar(), que imprime "Guau, guau".
o	Gato: añade el atributo color y el método maullar(), que imprime "Miau".
"""



# Clase base
class Mascota:

    def __init__(self, nombre, edad, especie):
        self.nombre = nombre
        self.edad = edad
        self.especie = especie

    def mostrar_info(self):
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad} años")
        print(f"Especie: {self.especie}")


# Clase hija Perro
class Perro(Mascota):

    def __init__(self, nombre, edad, especie, raza):
        super().__init__(nombre, edad, especie)
        self.raza = raza

    # Sobrescritura del método
    def mostrar_info(self):
        super().mostrar_info()
        print(f"Raza: {self.raza}")
        print("-" * 40)

    def ladrar(self):
        print("Guau, guau")


# Clase hija Gato
class Gato(Mascota):

    def __init__(self, nombre, edad, especie, color):
        super().__init__(nombre, edad, especie)
        self.color = color

    # Sobrescritura del método
    def mostrar_info(self):
        super().mostrar_info()
        print(f"Color: {self.color}")
        print("-" * 40)

    def maullar(self):
        print("Miau")



# Objetos Perro


perro1 = Perro("Max", 3, "Perro", "Labrador")
perro2 = Perro("Rocky", 5, "Perro", "Pastor Alemán")
perro3 = Perro("Toby", 2, "Perro", "Bulldog")


# Objetos Gato


gato1 = Gato("Milo", 4, "Gato", "Negro")
gato2 = Gato("Luna", 1, "Gato", "Blanco")
gato3 = Gato("Simba", 6, "Gato", "Naranja")


# Programa principal


# Mostrar información de perros
print()
print("*"*40,"Perros","*"*40)
perro1.mostrar_info()
perro1.ladrar()

perro2.mostrar_info()
perro2.ladrar()

perro3.mostrar_info()
perro3.ladrar()

# Mostrar información de gatos
print()
print("*"*40,"Gatos","*"*40)
gato1.mostrar_info()
gato1.maullar()

gato2.mostrar_info()
gato2.maullar()

gato3.mostrar_info()
gato3.maullar()