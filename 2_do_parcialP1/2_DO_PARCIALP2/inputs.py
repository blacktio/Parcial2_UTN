def es_cadena_valida(cadena: str) -> bool:
    #Valida que tenga mínimo 3 caracteres, letras y espacios usando índices.
    largo = len(cadena)
    if largo < 3:
        return False
        
    for i in range(largo):
        caracter = cadena[i]
        orden = ord(caracter)
        es_letra_base = (65 <= orden <= 90) or (97 <= orden <= 122) or orden == 32
        es_letra_especial = orden in (209, 241, 193, 225, 201, 233, 205, 237, 211, 243, 218, 250)
        
        if (es_letra_base or es_letra_especial) == False:
            return False
    return True

def es_numero_entero(cadena: str) -> bool:
    #Retorna True si la cadena contiene únicamente dígitos del 0 al 9.
    largo = len(cadena)
    if largo == 0:
        return False
    for i in range(largo):
        caracter = cadena[i]
        orden = ord(caracter)
        if (48 <= orden <= 57) == False:
            return False
    return True

def es_numero_flotante(cadena: str) -> bool:
    #Retorna True si contiene dígitos y un punto decimal válido.
    largo = len(cadena)
    if largo == 0:
        return False
    contador_puntos = 0
    for i in range(largo):
        caracter = cadena[i]
        orden = ord(caracter)
        if orden == 46:  # Punto decimal '.'
            contador_puntos += 1
        elif (48 <= orden <= 57) == False:
            return False
    return contador_puntos <= 1

def pedir_cadena(mensaje: str) -> str:
    #Solicita una cadena de texto válida (mínimo 3 caracteres, solo letras y espacios).
    while True:
        cadena = input(mensaje)
        if es_cadena_valida(cadena) == True:
            return cadena
        print("Error: Debe ingresar mínimo 3 caracteres (solo letras y espacios).")

def pedir_entero_rango(mensaje: str, minimo: int, maximo: int) -> int:
    #Solicita un número entero dentro de un rango específico y valida la entrada.
    while True:
        ingreso = input(mensaje)
        if es_numero_entero(ingreso) == True:
            valor = int(ingreso)
            if minimo <= valor <= maximo:
                return valor
            print(f"Error: El número debe estar entre {minimo} y {maximo}.")
        else:
            print("Error: Debe ingresar un número entero válido.")

def pedir_egreso(mensaje: str) -> int:
    #Solicita un año de egreso entre 1991 y 2026, validando la entrada.
    while True:
        ingreso = input(mensaje)
        if es_numero_entero(ingreso) == True:
            anio = int(ingreso)
            if 1991 <= anio <= 2026:
                return anio
            print("Error: El año de egreso debe estar entre 1991 y 2026.")
        else:
            print("Error: Debe ingresar un año numérico válido.")

def pedir_plan(mensaje: str) -> int:
    #Solicita un plan de estudio válido (1991, 2003, 2024) y valida la entrada.
    while True:
        ingreso = input(mensaje)
        if es_numero_entero(ingreso) == True:
            plan = int(ingreso)
            if plan == 1991 or plan == 2003 or plan == 2024:
                return plan
            print("Error: Los planes válidos son solo 1991, 2003 o 2024.")
        else:
            print("Error: Debe ingresar un año de plan numérico válido.")

def pedir_nota_promedio(mensaje: str) -> float:
    #Solicita una nota promedio entre 6.0 y 10.0, validando la entrada como flotante.
    while True:
        ingreso = input(mensaje)
        if es_numero_flotante(ingreso) == True:
            valor = float(ingreso)
            if 6.0 <= valor <= 10.0:
                return valor
            print(f"Error: La nota promedio debe estar entre 6.0 y 10.0.")
        else:
            print("Error: Debe ingresar un valor numérico decimal válido.")

def pedir_confirmacion(mensaje: str) -> bool:
    #Solicita una confirmación de sí o no, aceptando varias formas de respuesta y validando la entrada.
    while True:
        opcion = input(mensaje)
        if opcion == "s" or opcion == "S" or opcion == "si" or opcion == "SI" or opcion == "Si":
            return True
        if opcion == "n" or opcion == "N" or opcion == "no" or opcion == "NO" or opcion == "No":
            return False
        print("Error: Ingrese una opción válida (s/n).")
