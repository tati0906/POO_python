class Coche:
    def __init__(self):
        self.velocidad = 0

    def acelerar(self, v):
        self.velocidad += v
        return self.velocidad

c = Coche()

print(c.acelerar(50))