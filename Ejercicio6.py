"""

"""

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