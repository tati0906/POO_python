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

    @property
    def amigos(self):
        return self._amigos.copy()

    @amigos.deleter
    def amigos(self):
        self._amigos = []
        print("Amigos eliminados")