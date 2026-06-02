class Formulario:
    def __init__(self):
        self._errores = {}

    def validar(self, datos):
        self.__validar_email(datos.get("email", ""))
        return len(self._errores) == 0

    def __validar_email(self, email):
        if "@" not in email:
            self._errores["email"] = "Correo inválido"

    def obtener_errores(self):
        return self._errores

form = Formulario()

if not form.validar({"email": "correo_invalido"}):
    print(form.obtener_errores())