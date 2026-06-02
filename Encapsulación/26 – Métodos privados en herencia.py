class Base:
    def metodo_publico(self):
        self.__metodo_privado()

    def __metodo_privado(self):
        print("Método privado de Base")

class Derivada(Base):
    pass

obj = Derivada()

obj.metodo_publico()