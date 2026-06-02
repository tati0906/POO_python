class Ejemplo:
    def metodo_publico(self, datos):
        resultado = [self.__duplicar(x) for x in datos]
        return resultado

    def __duplicar(self, x):
        return x * 2

obj = Ejemplo()

print(obj.metodo_publico([1, 2, 3]))