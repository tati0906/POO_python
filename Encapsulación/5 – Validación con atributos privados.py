class Producto:
    def __init__(self, nombre, precio):
        self._nombre = nombre

        if precio < 0:
            raise ValueError("El precio no puede ser negativo")

        self._precio = precio

producto = Producto("Laptop", 2500)

print(producto._nombre)
print(producto._precio)