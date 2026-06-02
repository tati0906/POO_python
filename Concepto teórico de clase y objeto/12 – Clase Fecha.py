class Fecha:
    def __init__(self, dia, mes, año):
        self.dia = dia
        self.mes = mes
        self.año = año

fecha = Fecha(1, 1, 2024)

print(fecha.dia, fecha.mes, fecha.año)