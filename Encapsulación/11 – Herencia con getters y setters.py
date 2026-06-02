class Producto:
    def __init__(self, nombre, precio):
        self._nombre = nombre
        self._precio = precio

class Electronico(Producto):
    def __init__(self, nombre, precio, garantia):
        super().__init__(nombre, precio)
        self._garantia = garantia

    def get_garantia(self):
        return self._garantia

telefono = Electronico("iPhone", 5000, 24)

print(telefono.get_garantia())