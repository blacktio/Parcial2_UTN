def mostrar_submenu_carga() -> None:
    #Muestra el submenú de opciones para la carga de alumnos en la consola.
    print("\n--- Opciones de Carga de Alumnos ---")
    print("1. Cargar desde el archivo (alumnos.json)")
    print("2. Carga manual de un nuevo alumno")
    
def mostrar_menu_principal() -> None:
    #Muestra el menú principal de opciones del sistema en la consola."""
    print("\n--- SISTEMA DE EGRESADOS - UTN FRA ---")
    print("1. Cargar Alumnos (Archivo o Manual)")
    print("2. Mostrar Egresados por Plan")
    print("3. Mostrar Egresados anteriores al año 2000")
    print("4. Buscar Alumno por Nombre/Apellido (Avanzado)")
    print("5. Salón de la Fama (Promedio >= 9)")
    print("6. Salir")
    


def mostrar_datos_confirmacion(alumno: dict) -> None:
    #Muestra los datos del alumno para confirmación antes de guardarlo.
    print("\n[CONFIRMACIÓN] Verifique los datos del alumno:")
    print(f"Legajo Asignado: {alumno['legajo']}")
    print(f"Nombre: {alumno['nombre']}")
    print(f"Apellido: {alumno['apellido']}")
    print(f"Año de Egreso: {alumno['egreso']}")
    print(f"Plan de Estudio: {alumno['plan']}")
    print(f"Nota Promedio: {alumno['nota_promedio']:.2f}")
 

def mostrar_alumno(alumno: dict) -> None:
    #Imprime los datos individuales de un alumno en un formato prolijo.
    print(f"Legajo: {alumno['legajo']} | {alumno['apellido']}, {alumno['nombre']} | Plan: {alumno['plan']} | Egreso: {alumno['egreso']} | Promedio: {alumno['nota_promedio']:.2f}")

def mostrar_lista_alumnos(lista_alumnos: list) -> None:
    #Recorre e imprime una lista completa de alumnos usando índices.
    largo = len(lista_alumnos)
    for i in range(largo):
        mostrar_alumno(lista_alumnos[i])

