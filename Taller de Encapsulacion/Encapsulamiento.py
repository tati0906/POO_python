class CuentaBancaria:
    def __init__(self, titular: str, saldo: float = 0):
        """
        Constructor de la clase CuentaBancaria.

        Args:
            titular (str): Nombre del titular de la cuenta.
            saldo (float): Saldo inicial de la cuenta (por defecto 0).
        """
        self._titular = titular
        self.saldo = saldo  # Usa el setter para validar desde el inicio

    # ── Propiedades ──────────────────────────────────────────────────────────

    @property
    def titular(self):
        """Propiedad de solo lectura para el titular."""
        return self._titular

    @property
    def saldo(self):
        """Propiedad de lectura/escritura para el saldo."""
        return self._saldo

    @saldo.setter
    def saldo(self, valor: float):
        if valor < 0:
            raise ValueError("El saldo no puede ser negativo")
        self._saldo = valor

    # ── Métodos ──────────────────────────────────────────────────────────────

    def depositar(self, cantidad: float) -> bool:
        """
        Incrementa el saldo si la cantidad es positiva.

        Args:
            cantidad (float): Monto a depositar.

        Returns:
            bool: True si la operación fue exitosa, False en caso contrario.
        """
        if cantidad > 0:
            self._saldo += cantidad
            return True
        return False

    def retirar(self, cantidad: float) -> bool:
        """
        Disminuye el saldo si hay fondos suficientes.

        Args:
            cantidad (float): Monto a retirar.

        Returns:
            bool: True si la operación fue exitosa, False en caso contrario.
        """
        if 0 < cantidad <= self._saldo:
            self._saldo -= cantidad
            return True
        return False

    def __str__(self):
        return (
            f"Cuenta de : {self._titular}\n"
            f"Saldo     : ${self._saldo:,.2f}"
        )


# ── Pruebas ───────────────────────────────────────────────────────────────────

def main():
    print("=== Creación de cuenta ===")
    cuenta = CuentaBancaria("Gabriela Torres", 1000)
    print(cuenta)

    # Propiedad titular (solo lectura)
    print("\n=== Titular (solo lectura) ===")
    print(f"Titular: {cuenta.titular}")
    try:
        cuenta.titular = "Otro nombre"       # Debe lanzar AttributeError
    except AttributeError as e:
        print(f"Error al modificar titular: {e}")

    # Propiedad saldo con validación
    print("\n=== Saldo con validación ===")
    print(f"Saldo actual: ${cuenta.saldo:,.2f}")
    try:
        cuenta.saldo = -500                  # Debe lanzar ValueError
    except ValueError as e:
        print(f"Error al asignar saldo negativo: {e}")

    # Depósitos
    print("\n=== Depósitos ===")
    print(f"Depositar $500   → Exitoso: {cuenta.depositar(500)}")
    print(f"Depositar $0     → Exitoso: {cuenta.depositar(0)}")
    print(f"Depositar -$200  → Exitoso: {cuenta.depositar(-200)}")
    print(cuenta)

    # Retiros
    print("\n=== Retiros ===")
    print(f"Retirar $300     → Exitoso: {cuenta.retirar(300)}")
    print(f"Retirar $0       → Exitoso: {cuenta.retirar(0)}")
    print(f"Retirar $5000    → Exitoso: {cuenta.retirar(5000)}")   # Sin fondos
    print(cuenta)


if __name__ == "__main__":
    main()