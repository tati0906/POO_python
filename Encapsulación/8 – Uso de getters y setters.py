class Persona:
    def __init__(self, nombre, edad):
        self._nombre = nombre
        self._edad = edad

    def get_nombre(self):
        return self._nombre

    def set_nombre(self, nombre):
        self._nombre = nombre

    def get_edad(self):
        return self._edad

    def set_edad(self, edad):
        if edad >= 0:
            self._edad = edad
        else:
            raise ValueError("Edad inválida")

ana = Persona("Ana", 29)

print(ana.get_nombre())
print(ana.get_edad())

ana.set_nombre("Ana María")
ana.set_edad(30)

print(ana.get_nombre())
print(ana.get_edad())