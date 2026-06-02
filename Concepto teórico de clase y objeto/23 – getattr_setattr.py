class Persona:
    def __init__(self, nombre):
        self.nombre = nombre

p = Persona("Laura")

print(hasattr(p, "nombre"))

setattr(p, "edad", 29)

print(p.edad)