class ProductoV1:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

producto = ProductoV1("Teclado", 100)

print(producto.nombre)
print(producto.precio)