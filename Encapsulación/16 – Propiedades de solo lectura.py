import math

class Circulo:
    def __init__(self, radio):
        self._radio = radio

    @property
    def radio(self):
        return self._radio

    @property
    def area(self):
        return math.pi * self._radio ** 2

circulo = Circulo(5)

print(circulo.radio)
print(circulo.area)