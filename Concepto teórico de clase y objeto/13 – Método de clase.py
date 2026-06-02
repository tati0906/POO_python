class Fecha:
    def __init__(self, dia, mes, año):
        self.dia = dia
        self.mes = mes
        self.año = año

    @classmethod
    def desde_texto(cls, texto):
        dia, mes, año = map(int, texto.split('-'))
        return cls(dia, mes, año)

fecha = Fecha.desde_texto("25-12-2023")

print(fecha.dia, fecha.mes, fecha.año)