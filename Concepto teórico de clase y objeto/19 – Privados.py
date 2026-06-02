class Cuenta:
    def __init__(self):
        self.__pin = "1234"

c = Cuenta()

print("Acceso indirecto:", c._Cuenta__pin)