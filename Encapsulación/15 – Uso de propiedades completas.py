class Persona:
    def __init__(self, nombre):
        self._nombre = nombre
        self._amigos = []

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        self._nombre = valor

p = Persona("Carlos")

print(p.nombre)

p.nombre = "Carlos Rodríguez"

print(p.nombre)