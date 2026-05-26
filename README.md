Profe lo copio aqui los 7 ejercicios 

Ejercicio 1
# Clase base
class MaterialBiblioteca:
    def __init__(self, titulo, autor, codigo, disponible=True):
        self.titulo = titulo
        self.autor = autor
        self.codigo = codigo
        self.disponible = disponible

    def prestar(self):
        if self.disponible:
            self.disponible = False #Con el Bool aqui determinamos con un if si esta disponible o no
            print(f"El material '{self.titulo}' ha sido prestado.")
        else:
            print(f"El material '{self.titulo}' no está disponible.")

    def devolver(self):
        self.disponible = True
        print(f"El material '{self.titulo}' ha sido devuelto.")

    def mostrar_info(self):
        print(f"Título: {self.titulo}")
        print(f"Autor: {self.autor}")
        print(f"Código: {self.codigo}")
        print(f"Disponible: {self.disponible}")


# Clase hija Libro
class Libro(MaterialBiblioteca):
    def __init__(self, titulo, autor, codigo, numero_paginas, genero):
        super().__init__(titulo, autor, codigo)
        self.numero_paginas = numero_paginas
        self.genero = genero

    # Sobrescritura del método
    def mostrar_info(self):
        super().mostrar_info()
        print(f"Número de páginas: {self.numero_paginas}")
        print(f"Género: {self.genero}")
        print("-" * 40)


# Clase hija Revista
class Revista(MaterialBiblioteca):
    def __init__(self, titulo, autor, codigo, numero_edicion, fecha_publicacion):
        super().__init__(titulo, autor, codigo)
        self.numero_edicion = numero_edicion
        self.fecha_publicacion = fecha_publicacion

    # Sobrescritura del método
    def mostrar_info(self):
        super().mostrar_info()
        print(f"Número de edición: {self.numero_edicion}")
        print(f"Fecha de publicación: {self.fecha_publicacion}")
        print("-" * 40)

#Profe el ejercicio dice de crear 3 clases hijas pero solo indica 2



# Objetos de Libro


libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", "L001", 417, "Novela")
libro2 = Libro("Don Quijote", "Miguel de Cervantes", "L002", 863, "Clásico")
libro3 = Libro("1984", "George Orwell", "L003", 328, "Distopía")


# Objetos de Revista


revista1 = Revista("National Geographic", "Varios", "R001", 120, "Enero 2025")
revista2 = Revista("Semana", "Editorial Semana", "R002", 85, "Febrero 2025")
revista3 = Revista("Forbes", "Forbes Media", "R003", 50, "Marzo 2025")


# Programa principal


# Mostrarmos información
print("-" * 40)
libro1.mostrar_info()
revista1.mostrar_info()

# Aqui Jugamos con lo de  préstamo y devolución para que sea vea como funciona
libro1.prestar()
libro1.prestar()
libro1.devolver()
print("-" * 40)
# Mostrar nuevamente la información
libro1.mostrar_info()

Ejercicio 2
# Clase base
class EmpleadoHospital:
    def __init__(self, nombre, id, departamento, salario_base):
        self.nombre = nombre
        self.id = id
        self.departamento = departamento
        self.salario_base = salario_base

    def mostrar_info(self):
        print(f"Nombre: {self.nombre}")
        print(f"ID: {self.id}")
        print(f"Departamento: {self.departamento}")
        print(f"Salario base: ${self.salario_base}")


# Clase hija Medico
class Medico(EmpleadoHospital):
    def __init__(self, nombre, id, departamento, salario_base, especialidad, num_pacientes):
        super().__init__(nombre, id, departamento, salario_base)
        self.especialidad = especialidad
        self.num_pacientes = num_pacientes

    # Sobrescritura del método
    def mostrar_info(self):
        super().mostrar_info()
        print(f"Especialidad: {self.especialidad}")
        print(f"Número de pacientes atendidos: {self.num_pacientes}")
        print("-" * 40)


# Clase hija Enfermero
class Enfermero(EmpleadoHospital):
    def __init__(self, nombre, id, departamento, salario_base, turno, planta):
        super().__init__(nombre, id, departamento, salario_base)
        self.turno = turno
        self.planta = planta

    # Sobrescritura del método
    def mostrar_info(self):
        super().mostrar_info()
        print(f"Turno: {self.turno}")
        print(f"Planta: {self.planta}")
        print("-" * 40)



# Objetos de Medico


medico1 = Medico("Carlos Pérez", "M001", "Cardiología", 5000, "Cardiólogo", 30)
medico2 = Medico("Laura Gómez", "M002", "Pediatría", 4800, "Pediatra", 25)
medico3 = Medico("Andrés Ruiz", "M003", "Urgencias", 5500, "Urgenciólogo", 40)


# Objetos de Enfermero


enfermero1 = Enfermero("María Torres", "E001", "Urgencias", 2500, "Noche", 2)
enfermero2 = Enfermero("Juan López", "E002", "Pediatría", 2400, "Mañana", 1)
enfermero3 = Enfermero("Sofía Ramírez", "E003", "Cirugía", 2600, "Noche", 3)


# Programa principal


# Mostrarmos la información de médicos
print()
print("*"*40,"Medicos","*"*40)
medico1.mostrar_info()
medico2.mostrar_info()
medico3.mostrar_info()

# Mostrarmos la información de enfermeros
print()
print("*"*40,"Enfermeros","*"*40)
enfermero1.mostrar_info()
enfermero2.mostrar_info()
enfermero3.mostrar_info()





Ejercicio 3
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


Ejercicio 4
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

Ejercicio 5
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

Ejercicio 6
# Clase base
class ProductoElectronico:

    def __init__(self, nombre, precio, marca):
        self.nombre = nombre
        self.precio = precio
        self.marca = marca

    def mostrar_info(self):
        print(f"Nombre: {self.nombre}")
        print(f"Precio: ${self.precio}")
        print(f"Marca: {self.marca}")


# Clase hija TelefonoMovil
class TelefonoMovil(ProductoElectronico):

    def __init__(self, nombre, precio, marca, capacidad_bateria):
        super().__init__(nombre, precio, marca)
        self.capacidad_bateria = capacidad_bateria

    # Sobrescritura del método
    def mostrar_info(self):
        super().mostrar_info()
        print(f"Capacidad de batería: {self.capacidad_bateria} mAh")
        print("-" * 40)


# Clase hija Laptop
class Laptop(ProductoElectronico):

    def __init__(self, nombre, precio, marca, tamano_pantalla):
        super().__init__(nombre, precio, marca)
        self.tamano_pantalla = tamano_pantalla

    # Sobrescritura del método
    def mostrar_info(self):
        super().mostrar_info()
        print(f"Tamaño de pantalla: {self.tamano_pantalla} pulgadas")
        print("-" * 40)



# Objetos TelefonoMovil


telefono1 = TelefonoMovil("Galaxy S24", 999, "Samsung", 5000)
telefono2 = TelefonoMovil("iPhone 15", 1200, "Apple", 4500)
telefono3 = TelefonoMovil("Redmi Note 13", 350, "Xiaomi", 5100)


# Objetos Laptop


laptop1 = Laptop("ROG Strix", 1800, "ASUS", 15.6)
laptop2 = Laptop("MacBook Air", 1500, "Apple", 13.6)
laptop3 = Laptop("ThinkPad X1", 1700, "Lenovo", 14)


# Programa principal


# Mostrar información de teléfonos
print()
print("*"*40,"Telefono","*"*40)
telefono1.mostrar_info()
telefono2.mostrar_info()
telefono3.mostrar_info()

# Mostrar información de laptops
print()
print("*"*40,"Laptops","*"*40)
laptop1.mostrar_info()
laptop2.mostrar_info()
laptop3.mostrar_info()

Ejercicio 7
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









