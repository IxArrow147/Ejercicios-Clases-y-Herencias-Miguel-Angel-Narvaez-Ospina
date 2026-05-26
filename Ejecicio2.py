"""
2. Sistema de empleados de un hospital
Crea un sistema para registrar y describir empleados de un hospital.
1.	Diseña una clase base llamada EmpleadoHospital con los atributos:
o	nombre: el nombre del empleado.
o	id: un identificador único para cada empleado.
o	departamento: el área donde trabaja (e.g., pediatría, urgencias).
o	salario_base: el salario inicial del empleado.
2.	Implementa el método mostrar_info(), que imprime los detalles del empleado.
3.	Crea 2 clases hijas:
o	Medico: añade los atributos especialidad (e.g., cardiología) y num_pacientes (número de pacientes atendidos).
o	Enfermero: añade los atributos turno (mañana o noche) y planta (el número de la planta en el hospital).
"""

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