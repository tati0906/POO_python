class Producto:
    def __init__(self, nombre, precio, stock):
        self._nombre = nombre
        self._precio = precio
        self._stock = stock
        self._descuento = 0

    def get_precio(self):
        return self._precio * (1 - self._descuento)

    def set_descuento(self, descuento):
        self._descuento = descuento

    def get_stock(self):
        return self._stock

    def set_stock(self, stock):
        self._stock = stock

laptop = Producto("Laptop XPS", 1200, 10)

print(laptop.get_precio())

laptop.set_descuento(0.15)

print(laptop.get_precio())

laptop.set_stock(9)

print(laptop.get_stock())