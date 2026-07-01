def es_entero_positivo(cadena: str) -> bool:
    """Valida algorítmicamente si una cadena es numérica carácter por carácter."""
    es_numero = True
    limite_caracteres = len(cadena)
    
    if limite_caracteres == 0:
        es_numero = False
    else:
        for i in range(limite_caracteres):
            caracter = cadena[i]
            if caracter < "0" or caracter > "9":
                es_numero = False
                
    return es_numero

def validar_nota(mensaje: str) -> int:
    """Solicita una nota y valida que sea un entero entre 1 y 10."""
    continuar = True
    while continuar:
        entrada = input(mensaje)
        if es_entero_positivo(entrada) == True:
            nota = int(entrada)
            if 1 <= nota <= 10:
                return nota
            print("Error: La nota debe estar entre 1 y 10.")
        else:
            print("Error: Entrada inválida. Debe ingresar un número entero.")

def pedir_opcion_menu() -> str:
    return input("Seleccione una opción (1-6): ")

def pedir_sub_opcion() -> str:
    print("\n--- Opciones de Carga ---")
    print("1. Carga Secuencial (Manual - 7 alumnos)")
    print("2. Carga desde archivo CSV")
    mensaje = input("Elija opción (1 o 2): ")
    return mensaje 

def validar_opcion_invalida(opcion: str) -> bool:
    """Retorna True si la opción NO está entre 1 y 6 ()."""
    es_invalida = True
    
    # Comprobamos linealmente si coincide con alguna opción válida
    if opcion == "1" or opcion == "2" or opcion == "3" or opcion == "4" or opcion == "5" or opcion == "6":
        es_invalida = False
        
    return es_invalida

def es_opcion_informes(opcion: str) -> bool:
    """Retorna True si la opción corresponde a un informe estadístico (2 a 5)."""
    es_informe = False
    if opcion == "2" or opcion == "3" or opcion == "4" or opcion == "5":
        es_informe = True
    return es_informe
