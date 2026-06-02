# Clase con métodos estáticos
class MathUtils:

    @staticmethod
    def es_primo(n):
        """Verifica si un número es primo"""
        if n <= 1:
            return False
        if n <= 3:
            return True
        if n % 2 == 0 or n % 3 == 0:
            return False
        
        i = 5
        while i * i <= n:
            if n % i == 0 or n % (i + 2) == 0:
                return False
            i += 6
        return True

    @staticmethod
    def factorial(n):
        """Calcula el factorial de un número"""
        if n < 0:
            raise ValueError("No existe factorial de negativos")
        if n == 0 or n == 1:
            return 1
        return n * MathUtils.factorial(n - 1)

# Uso de métodos estáticos (NO se necesita crear objeto)
print("¿17 es primo?", MathUtils.es_primo(17))
print("¿20 es primo?", MathUtils.es_primo(20))
print("Factorial de 5:", MathUtils.factorial(5))