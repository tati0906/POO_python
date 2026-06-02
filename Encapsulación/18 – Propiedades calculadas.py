class Empleado:
    def __init__(self, nombre, salario, horas_extra, tarifa):
        self._nombre = nombre
        self._salario = salario
        self._horas_extra = horas_extra
        self._tarifa = tarifa

    @property
    def salario_total(self):
        return self._salario + (self._horas_extra * self._tarifa)

emp = Empleado("Laura", 2000, 10, 15)

print(emp.salario_total)