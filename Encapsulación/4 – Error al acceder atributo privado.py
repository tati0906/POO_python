class CuentaBancaria:
    def __init__(self, titular, saldo_inicial, pin):
        self.__pin = pin

cuenta = CuentaBancaria("Ana García", 1000, "1234")

try:
    print(cuenta.__pin)
except AttributeError as e:
    print(f"Error: {e}")

print(cuenta._CuentaBancaria__pin)