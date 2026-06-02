class Producto:
    def __init__(self, nombre, precio):
        self._nombre = nombre
        self._precio = precio

    @property
    def info(self):
        return f"{self._nombre}: {self._precio}"

class ProductoDigital(Producto):
    def __init__(self, nombre, precio, tamaño):
        super().__init__(nombre, precio)
        self._tamaño = tamaño

    @property
    def info(self):
        return f"{self._nombre}: {self._precio} ({self._tamaño} MB)"

p1 = Producto("Teclado", 50)
p2 = ProductoDigital("Ebook", 20, 15)

print(p1.info)
print(p2.info)