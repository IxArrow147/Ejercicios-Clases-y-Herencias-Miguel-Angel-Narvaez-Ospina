"""
3. Sistema de figuras 3D
Diseña un programa que permita trabajar con figuras tridimensionales.
1.	Define una clase base llamada Figura3D que tenga el método calcular_volumen(), el cual inicialmente imprime "Método no implementado".
2.	Crea dos clases hijas:
o	Cubo:
	Añade el atributo lado.
	Implementa el método calcular_volumen() usando la fórmula lado^3.
o	Esfera:
	Añade el atributo radio.
	Implementa el método calcular_volumen() usando la fórmula (4/3) * math.pi * (radio ** 3)

"""


import math #importante

# Clase base
class Figura3D:

    def calcular_volumen(self):
        print("Método no implementado")


# Clase hija Cubo
class Cubo(Figura3D):

    def __init__(self, lado):
        self.lado = lado

    # Sobrescritura del método
    def calcular_volumen(self):
        volumen = self.lado ** 3
        print(f"El volumen del cubo es: {volumen}")


# Clase hija Esfera
class Esfera(Figura3D):

    def __init__(self, radio):
        self.radio = radio

    # Sobrescritura del método
    def calcular_volumen(self):
        volumen = (4 / 3) * math.pi * (self.radio ** 3)
        print(f"El volumen de la esfera es: {volumen:.2f}")



# Objetos Cubo

cubo1 = Cubo(2)
cubo2 = Cubo(5)
cubo3 = Cubo(8)

# Objetos Esfera

esfera1 = Esfera(3)
esfera2 = Esfera(6)
esfera3 = Esfera(10)

# =========================
# Programa principal
# =========================

# Calcular volumen de los cubos
print()
print("*"*40,"Cubos","*"*40)
cubo1.calcular_volumen()
cubo2.calcular_volumen()
cubo3.calcular_volumen()

# Calcular volumen de las esferas
print()
print("*"*40,"Esferas","*"*40)
esfera1.calcular_volumen()
esfera2.calcular_volumen()
esfera3.calcular_volumen()