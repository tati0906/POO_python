import math

class Forma:
    def calcular_area(self):
        return self._obtener_area()

    def _obtener_area(self):
        raise NotImplementedError

class Circulo(Forma):
    def __init__(self, radio):
        self._radio = radio

    def _obtener_area(self):
        return math.pi * self._radio ** 2

c = Circulo(5)

print(c.calcular_area())