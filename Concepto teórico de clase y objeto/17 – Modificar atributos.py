class Coche:
    def __init__(self, color):
        self.color = color

c = Coche("Azul")

print("Antes:", c.color)

c.color = "Rojo"

print("Después:", c.color)