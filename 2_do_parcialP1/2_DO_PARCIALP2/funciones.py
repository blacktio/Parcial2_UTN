import random

def legajo_existe(legajo: int, lista_alumnos: list) -> bool:
    #verifica si un legajo ya se encuentra en la lista por medio de índices.
    largo = len(lista_alumnos)
    for i in range(largo):
        if lista_alumnos[i]["legajo"] == legajo:
            return True
    return False

def generar_legajo_unico(lista_alumnos: list) -> int:
    #Genera un entero aleatorio de 6 cifras que no esté duplicado.
    while True:
        legajo_candidato = random.randint(100000, 999999)
        if legajo_existe(legajo_candidato, lista_alumnos) == False:
            return legajo_candidato

def filtrar_alumnos_por_plan(lista_alumnos: list, plan_buscado: int, lista_filtrada: list) -> bool:
    
    #Filtra alumnos pertenecientes a un plan específico.
    #Llena la lista_filtrada por referencia y retorna True si encontró al menos uno.
    
    hubo_coincidencias = False
    largo = len(lista_alumnos)
    
    for i in range(largo):
        if lista_alumnos[i]["plan"] == plan_buscado:
            lista_filtrada.append(lista_alumnos[i])
            hubo_coincidencias = True
            
    return hubo_coincidencias

def filtrar_alumnos_anteriores_por_año(lista_alumnos: list, anio_limite: int, lista_filtrada: list) -> bool:
    #Filtra alumnos cuyo año de egreso sea menor al año límite.
    #Llena la lista_filtrada por referencia y retorna True si encontró al menos uno.
    
    hubo_coincidencias = False
    largo = len(lista_alumnos)
    
    for i in range(largo):
        if lista_alumnos[i]["egreso"] < anio_limite:
            lista_filtrada.append(lista_alumnos[i])
            hubo_coincidencias = True
            
    return hubo_coincidencias

def calcular_promedio_general(lista_alumnos: list) -> float:
    
    #Calcula la nota promedio general acumulando las notas manualmente y dividiendo por la cantidad de alumnos.
    #Si la lista está vacía retorna 0.0.
    #Retorna un valor flotante. Si la lista está vacía retorna 0.0.
    
    total_alumnos = len(lista_alumnos)
    if total_alumnos == 0:
        return 0.0
    
    acumulador_notas = 0.0
    for i in range(total_alumnos):
        acumulador_notas += lista_alumnos[i]["nota_promedio"]
        
    return acumulador_notas / total_alumnos

def caracteres_son_iguales_case_insensitive(char_a: str, char_b: str) -> bool:
    #Compara dos caracteres ignorando mayúsculas/minúsculas usando ASCII directo.
    if char_a == char_b:
        return True
        
    orden_a = ord(char_a)
    orden_b = ord(char_b)
    
    # Si char_a es mayúscula (65-90) y char_b es su minúscula correspondiente (+32)
    if 65 <= orden_a <= 90 and orden_b == orden_a + 32:
        return True
        
    # Si char_a es minúscula (97-122) y char_b es su mayúscula correspondiente (-32)
    if 97 <= orden_a <= 122 and orden_b == orden_a - 32:
        return True
        
    # Casos especiales de Ñ / ñ (ASCII 209 y 241)
    if (orden_a == 209 and orden_b == 241) or (orden_a == 241 and orden_b == 209):
        return True
        
    # Casos especiales de tildes (Á-á: 193-225, É-é: 201-233, Í-í: 205-237, Ó-ó: 211-243, Ú-ú: 218-250)
    if 193 <= orden_a <= 218 and orden_b == orden_a + 32:
        if orden_a in (193, 201, 205, 211, 218):
            return True
    if 225 <= orden_a <= 250 and orden_b == orden_a - 32:
        if orden_a in (225, 233, 237, 243, 250):
            return True
            
    return False

def contiene_subcadena(cadena_larga: str, subcadena: str) -> bool:
    #Algoritmo de ventana de caracteres parcial para buscar coincidencias de subcadenas ignorando mayúsculas/minúsculas.
    len_larga = len(cadena_larga)
    len_sub = len(subcadena)
    
    if len_sub > len_larga or len_sub == 0:
        return False
        
    for i in range(len_larga - len_sub + 1):
        coincide = True
        for j in range(len_sub):
            if caracteres_son_iguales_case_insensitive(cadena_larga[i + j], subcadena[j]) == False:
                coincide = False
                break
        if coincide == True:
            return True
    return False

def buscar_alumnos_por_criterio(lista_alumnos: list, termino_busqueda: str, lista_resultados: list) -> int:
    
    #Busca coincidencias en nombre o apellido usando coincidencia parcial.
    #Llena lista_resultados por referencia y retorna la cantidad encontrada.
    
    contador = 0
    largo = len(lista_alumnos)
    
    for i in range(largo):
        alumno = lista_alumnos[i]
        en_nombre = contiene_subcadena(alumno["nombre"], termino_busqueda)
        en_apellido = contiene_subcadena(alumno["apellido"], termino_busqueda)
        
        if en_nombre == True or en_apellido == True:
            lista_resultados.append(alumno)
            contador += 1
            
    return contador

def ordenar_alumnos_por_promedio_desc(lista_alumnos: list) -> list:
    
    # Ordena una lista de alumnos de mayor a menor según su nota promedio.
    # Adaptación del algoritmo de ordenamiento visto en clase para diccionarios.

    # Algoritmo de Ordenamiento 
    for i in range(len(lista_alumnos) - 1): # vueltas completas
        for j in range(len(lista_alumnos) - 1 - i): # comparaciones por vuelta
            # Compara las notas promedio para ordenar de MAYOR a MENOR (<)
            if lista_alumnos[j]["nota_promedio"] < lista_alumnos[j + 1]["nota_promedio"]:
                # Intercambio manual en la lista de diccionarios
                aux_alumno = lista_alumnos[j]
                lista_alumnos[j] = lista_alumnos[j + 1]
                lista_alumnos[j + 1] = aux_alumno
    
    return lista_alumnos

def obtener_salon_fama(lista_alumnos: list, lista_fama: list) -> bool:
    
    #Filtra los alumnos con promedio mayor o igual a 9.0 colocándolos en lista_fama.
    #Luego los ordena de mayor a menor reutilizando el algoritmo de clase.
    
    hubo_alumnos = False
    largo = len(lista_alumnos)
    
    # Filtrado por índices 
    for i in range(largo):
        if lista_alumnos[i]["nota_promedio"] >= 9.0:
            lista_fama.append(lista_alumnos[i])
            hubo_alumnos = True
            
    # Si encontramos alumnos, los ordenamos con la función adaptada
    if hubo_alumnos == True:
        ordenar_alumnos_por_promedio_desc(lista_fama)
        
    return hubo_alumnos
