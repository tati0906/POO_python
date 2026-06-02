class Base:
    def __metodo_privado(self):
        print("Privado")

class Derivada(Base):
    def probar(self):
        try:
            self.__metodo_privado()
        except AttributeError as e:
            print(f"Error: {e}")

obj = Derivada()

obj.probar()