class Ejemplo:
    def __init__(self, valor):
        self.valor = valor

obj = Ejemplo(10)

print(obj.__class__)
print(obj.__dict__)