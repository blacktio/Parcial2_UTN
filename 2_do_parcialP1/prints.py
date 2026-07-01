def mostrar_menu_principal() -> None:
    print("\n========================================")
    print("            MENU DE OPCIONES")
    print("========================================")
    print("1. Cargar notas")
    print("2. Mostrar alumnos desaprobados")
    print("3. Mostrar alumnos con aplazos")
    print("4. Mostrar porcentaje de aprobados/desaprobados")
    print("5. Mostrar trimestre con mejor promedio")
    print("6. Salir")
    print("========================================")

def mostrar_error_carga() -> None:
    print("\nBloqueado: No se puede acceder sin haber realizado previamente la carga de datos (Opción 1).")

def mostrar_error_sub_opcion() -> None:
    print("Opción inválida.")

def mostrar_despedida() -> None:
    print("\nPrograma finalizado con éxito.")
