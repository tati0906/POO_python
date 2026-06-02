import math

class Circulo:
    def __init__(self, radio):
        self._radio = radio

    @property
    def radio(self):
        return self._radio

    @radio.setter
    def radio(self, valor):
        self._radio = valor

    @property
    def perimetro(self):
        return 2 * math.pi * self._radio

c = Circulo(5)

print(c.perimetro)

c.radio = 10

print(c.perimetro)