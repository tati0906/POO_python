class Coche:
    def __init__(self):
        self.encendido = False

    def encender(self):
        self.encendido = True
        return "Encendido"

c = Coche()

print(c.encender())