class Empleado:
    def __init__(self, salario, horas, tarifa):
        self._salario = salario
        self._horas = horas
        self._tarifa = tarifa

    @property
    def salario_total(self):
        return self._salario + (self._horas * self._tarifa)

emp = Empleado(2000, 15, 20)

print(emp.salario_total)