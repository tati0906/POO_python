class Estudiante:
    universidad = "Universidad X"

    def __init__(self, nombre):
        self.nombre = nombre

e = Estudiante("Ana")

print(e.universidad)
print(Estudiante.universidad)