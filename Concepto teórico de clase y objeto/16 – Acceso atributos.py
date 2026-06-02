class Producto:
    impuesto = 0.21

    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

p = Producto("Laptop", 1000)

print(p.nombre)
print(p.impuesto)