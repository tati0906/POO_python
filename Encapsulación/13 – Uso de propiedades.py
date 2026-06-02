class Temperatura:
    def __init__(self, celsius):
        self._celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, valor):
        self._celsius = valor

    @property
    def fahrenheit(self):
        return self._celsius * 9 / 5 + 32

temp = Temperatura(25)

print(temp.celsius)
print(temp.fahrenheit)

temp.celsius = 30

print(temp.celsius)
print(temp.fahrenheit)