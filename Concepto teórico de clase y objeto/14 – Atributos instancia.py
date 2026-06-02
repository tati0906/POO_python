class Estudiante:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

e1 = Estudiante("Maria", 20)
e2 = Estudiante("Carlos", 22)

print(e1.nombre)
print(e2.nombre)