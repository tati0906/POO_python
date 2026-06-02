class CuentaBancaria:
    def __init__(self, titular, saldo):
        self._titular = titular
        self._saldo = saldo

cuenta = CuentaBancaria("Ana García", 1000)

print(cuenta._saldo)