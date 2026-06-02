class ProcesadorTexto:
    def __init__(self):
        self._texto = ""

    def procesar(self, texto):
        self._texto = self.__normalizar(texto)

    def __normalizar(self, texto):
        return texto.lower().strip()

    def mostrar(self):
        print(self._texto)

p = ProcesadorTexto()

p.procesar(" Hola Mundo ")
p.mostrar()