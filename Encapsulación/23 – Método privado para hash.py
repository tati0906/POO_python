import hashlib

class Autenticador:
    def __init__(self, usuario, contraseña):
        self._usuario = usuario
        self._contraseña_hash = self.__generar_hash(contraseña)

    def __generar_hash(self, contraseña):
        return hashlib.sha256(contraseña.encode()).hexdigest()

    def verificar(self, contraseña):
        return self.__generar_hash(contraseña) == self._contraseña_hash

usuario = Autenticador("admin", "1234")

print(usuario.verificar("1234"))