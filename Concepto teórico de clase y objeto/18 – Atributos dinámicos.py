class Persona:
    def __init__(self, nombre):
        self.nombre = nombre

p = Persona("Juan")

p.edad = 30

print(p.nombre, p.edad)