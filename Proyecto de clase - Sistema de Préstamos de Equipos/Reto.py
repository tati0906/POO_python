#              Sistema de Préstamos de Equipos                      

from datetime import date

# ── Inventario inicial (diccionario anidado) ──────────────────────────────────
# Estructura de cada equipo:
#   "Nombre equipo": {
#       "disponible": bool,
#       "prestamos" : lista de tuplas (usuario, fecha)
#   }
equipos = {
    "Laptop Dell": {
        "disponible": True,
        "prestamos": []
    },
    "Laptop HP": {
        "disponible": True,
        "prestamos": []
    },
    "Tablet Samsung": {
        "disponible": True,
        "prestamos": []
    },
    "Proyector Epson": {
        "disponible": False,
        "prestamos": [("Carlos Ruiz", "2025-04-10")]   # préstamo de ejemplo
    },
}


# ── Utilidades de presentación ────────────────────────────────────────────────

def separador(titulo=""):
    """Imprime una línea decorativa opcional con título."""
    linea = "─" * 52
    if titulo:
        print(f"\n╔{'═' * 52}╗")
        print(f"║  {titulo:<50}║")
        print(f"╚{'═' * 52}╝")
    else:
        print(linea)


# ── 1. Mostrar equipos ────────────────────────────────────────────────────────

def mostrar_equipos():
    """Muestra todos los equipos y su estado de disponibilidad."""
    separador("INVENTARIO DE EQUIPOS")

    if not equipos:
        print("   No hay equipos registrados en el sistema.")
        return

    print(f"  {'Equipo':<25} {'Estado'}")
    print(f"  {'─'*25} {'─'*15}")

    for nombre, datos in equipos.items():
        estado = " Disponible" if datos["disponible"] else " Prestado"
        print(f"  {nombre:<25} {estado}")


# ── 2. Registrar préstamo ─────────────────────────────────────────────────────

def registrar_prestamo():
    """Registra un nuevo préstamo de un equipo disponible."""
    separador("REGISTRAR PRÉSTAMO")
    mostrar_equipos()

    # Filtrar solo disponibles
    disponibles = [n for n, d in equipos.items() if d["disponible"]]
    if not disponibles:
        print("\n    No hay equipos disponibles en este momento.")
        return

    # Solicitar equipo
    print()
    equipo = input("  Ingresa el nombre exacto del equipo a prestar: ").strip()

    if equipo not in equipos:
        print(f"\n   El equipo '{equipo}' no existe en el sistema.")
        return

    if not equipos[equipo]["disponible"]:
        print(f"\n   El equipo '{equipo}' ya está prestado.")
        return

    # Solicitar usuario
    usuario = input("  Nombre del usuario que recibe el equipo: ").strip()
    if not usuario:
        print("\n   El nombre del usuario no puede estar vacío.")
        return

    # Registrar préstamo como tupla inmutable (usuario, fecha)
    fecha_hoy = str(date.today())
    registro: tuple = (usuario, fecha_hoy)

    equipos[equipo]["prestamos"].append(registro)  # lista de tuplas
    equipos[equipo]["disponible"] = False           # marcar como no disponible

    print(f"\n   Préstamo registrado exitosamente.")
    print(f"     Equipo  : {equipo}")
    print(f"     Usuario : {usuario}")
    print(f"     Fecha   : {fecha_hoy}")


# ── 3. Devolver equipo ────────────────────────────────────────────────────────

def devolver_equipo():
    """Marca un equipo prestado como devuelto (disponible)."""
    separador("DEVOLUCIÓN DE EQUIPO")

    equipo = input("  Ingresa el nombre exacto del equipo a devolver: ").strip()

    if equipo not in equipos:
        print(f"\n   El equipo '{equipo}' no existe en el sistema.")
        return

    if equipos[equipo]["disponible"]:
        print(f"\n   El equipo '{equipo}' ya está disponible en el inventario.")
        return

    equipos[equipo]["disponible"] = True  # restaurar disponibilidad

    # Mostrar quién lo tenía (último préstamo en la lista)
    ultimo = equipos[equipo]["prestamos"][-1]
    print(f"\n    Equipo devuelto exitosamente.")
    print(f"     Equipo  : {equipo}")
    print(f"     Usuario : {ultimo[0]}")   # tupla[0] = usuario
    print(f"     Prestado: {ultimo[1]}")   # tupla[1] = fecha


# ── 4. Ver historial ──────────────────────────────────────────────────────────

def ver_historial():
    """Muestra el historial completo de préstamos de todos los equipos."""
    separador("HISTORIAL DE PRÉSTAMOS")

    for nombre, datos in equipos.items():
        print(f"\n   {nombre}")
        historial = datos["prestamos"]   # lista de tuplas

        if not historial:
            print("      Sin préstamos registrados.")
        else:
            # Cada elemento es una tupla (usuario, fecha)
            for i, (usuario, fecha) in enumerate(historial, start=1):
                print(f"      {i}. {usuario:<25}  {fecha}")


# ── 5. Agregar equipo ─────────────────────────────────────────────────────────

def agregar_equipo():
    """Agrega un nuevo equipo al inventario del sistema."""
    separador("AGREGAR NUEVO EQUIPO")

    nombre = input("  Nombre del nuevo equipo: ").strip()

    if not nombre:
        print("\n   El nombre no puede estar vacío.")
        return

    if nombre in equipos:
        print(f"\n    El equipo '{nombre}' ya existe en el sistema.")
        return

    # Agregar al diccionario con estado disponible y sin historial
    equipos[nombre] = {
        "disponible": True,
        "prestamos": []        # lista vacía para futuros registros (tuplas)
    }

    print(f"\n    Equipo '{nombre}' registrado exitosamente en el inventario.")


# ── 6. Menú principal ─────────────────────────────────────────────────────────

def menu():
    """Función principal: menú interactivo del sistema."""

    # Mapa de opciones → funciones
    opciones = {
        "1": mostrar_equipos,
        "2": registrar_prestamo,
        "3": devolver_equipo,
        "4": ver_historial,
        "5": agregar_equipo,
    }

    while True:
        separador("SISTEMA DE PRÉSTAMOS DE EQUIPOS")
        print("  1. Ver equipos disponibles")
        print("  2. Registrar préstamo")
        print("  3. Devolver equipo")
        print("  4. Ver historial de préstamos")
        print("  5. Agregar nuevo equipo")
        print("  6. Salir")
        separador()

        opcion = input("  Selecciona una opción (1-6): ").strip()

        if opcion == "6":
            print("\n   ¡Hasta luego! Sistema cerrado.\n")
            break
        elif opcion in opciones:
            opciones[opcion]()   # llama la función correspondiente
        else:
            print("\n   Opción inválida. Por favor elige entre 1 y 6.")

        input("\n   Presiona ENTER para continuar...")


# ── Punto de entrada ──────────────────────────────────────────────────────────

if __name__ == "__main__":
    menu()