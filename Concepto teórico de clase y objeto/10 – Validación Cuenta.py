class Cuenta:
    def __init__(self, titular, saldo_inicial):
        self.titular = titular

        if saldo_inicial < 0:
            raise ValueError("El saldo inicial no puede ser negativo")

        self.saldo = saldo_inicial

cuenta_ana = Cuenta("Ana García", 1000)

try:
    cuenta = Cuenta("Juan", -500)
except ValueError as e:
    print("Error:", e)