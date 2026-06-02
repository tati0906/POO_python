class Cuenta:
    def __init__(self):
        self.saldo = 0

    def depositar(self, cantidad):
        self.saldo += cantidad

c = Cuenta()
c.depositar(100)

print(c.saldo)