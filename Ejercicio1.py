"""
Diseña un programa que permita gestionar los materiales de una biblioteca. Sigue estas indicaciones:
1.	Crea una clase base llamada MaterialBiblioteca con los siguientes atributos:
o	titulo: el título del material.
o	autor: el nombre del autor.
o	codigo: un código único para identificar el material.
o	disponible: un indicador (verdadero/falso) que indique si el material está disponible para préstamo (por defecto True).
2.	Implementa los métodos:
o	prestar(): cambia el estado de disponible a False si el material está disponible.
o	devolver(): cambia el estado de disponible a True.
o	mostrar_info(): imprime los detalles del material.
3.	A partir de esta clase, crea tres clases hijas:
o	Libro: añade los atributos numero_paginas y genero.
o	Revista: añade los atributos numero_edicion y fecha_publicacion.

"""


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