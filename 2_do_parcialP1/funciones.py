from datetime import datetime
import os
import inputs

def reemplazar_caracteres(cadena_original: str, caracter_viejo: str, caracter_nuevo: str) -> str:
    # Validación de tipos de datos
    if type(cadena_original) == str and type(caracter_viejo) == str and type(caracter_nuevo) == str:
        cadena_nueva = ""
        for i in range(len(cadena_original)):
            if cadena_original[i] == caracter_viejo:
                cadena_nueva += caracter_nuevo
            else:
                cadena_nueva += cadena_original[i]
        return cadena_nueva
    else:
        return "" 

def separar_cadena(cadena: str, separador: str) -> list:
    # Validación de tipos de datos
    lista_separada = []
    if type(cadena) == str and type(separador) == str:
        palabra_actual = ""
        for i in range(len(cadena)):
            if cadena[i] == separador:
                lista_separada.append(palabra_actual)
                palabra_actual = "" 
            else:
                palabra_actual += cadena[i]
    lista_separada.append(palabra_actual)        
    return lista_separada

def unir_cadena(lista: list, separador: str = ",") -> str:
    cadena_nueva = ""
    for i in range(len(lista)):
        if i == len(lista) - 1:
            cadena_nueva += f"{str(lista[i])}"
        else:
            cadena_nueva += f"{str(lista[i])}{separador}"
    return cadena_nueva

def normalizar_fila_entero(fila: list) -> None:
    for i in range(len(fila)):
        if inputs.es_entero_positivo(fila[i]) == True:
            fila[i] = int(fila[i])

def obtener_cantidad_columnas(matriz: list) -> int:
    cantidad_columnas = 0
    if type(matriz) == list and len(matriz) > 0:
        cantidad_columnas = len(matriz)
    return cantidad_columnas

def cargar_secuencial() -> list:
    matriz_local = []
    print("\n--- Carga Secuencial de Notas (7 Alumnos) ---")
    
    for fil in range(7):
        print(f"\nAlumno {fil + 1}:")
        notas_alumno = []
        for col in range(3):
            nota = inputs.validar_nota(f"  Ingrese nota del Trimestre {col + 1}: ")
            notas_alumno.append(nota)
        matriz_local.append(notas_alumno)
        
    print("\nNotas cargadas exitosamente de forma manual.")
    return matriz_local

def cargar_desde_csv() -> list:
    matriz_local = []
    nombre_archivo = "notas.csv"

    if os.path.exists(nombre_archivo):
        archivo = open(nombre_archivo, 'r', encoding="utf-8")
        archivo.readline()  # Falsa lectura de encabezado de clase
        
        linea = archivo.readline()
        while linea:
            linea = reemplazar_caracteres(linea, "\n", "")
            if len(linea) > 0:
                fila_valores = separar_cadena(linea, ",")
                normalizar_fila_entero(fila_valores)
                matriz_local.append(fila_valores)
            linea = archivo.readline()
            
        archivo.close()
        print(f"\nMatriz generada desde el archivo CSV. Total alumnos: {len(matriz_local)}")
    else:
        print("\nError: El archivo 'notas.csv' no existe.")
    
    return matriz_local

def mostrar_desaprobados(matriz_notas: list) -> None:
    print("\n--- Alumnos Desaprobados (Al menos una nota < 7) ---")
    encontrado = False
    limite_filas = len(matriz_notas)
    
    for fil in range(limite_filas):
        # Corrección: Acceso individual a cada columna/trimestre de la sublista
        if matriz_notas[fil][0] < 7 or matriz_notas[fil][1] < 7 or matriz_notas[fil][2] < 7:
            notas_texto = unir_cadena(matriz_notas[fil], ", ")
            print(f"Alumno {fil + 1}: Notas -> [{notas_texto}]")
            encontrado = True
            
    if encontrado == False:
        print("No existen alumnos desaprobados")

def mostrar_aplazos(matriz_notas: list) -> None:
    print("\n--- Alumnos con Aplazos (Al menos una nota < 4) ---")
    encontrado = False
    limite_filas = len(matriz_notas)
    
    for fil in range(limite_filas):
        # Corrección: Acceso individual a cada columna/trimestre de la sublista
        if matriz_notas[fil][0] < 4 or matriz_notas[fil][1] < 4 or matriz_notas[fil][2] < 4:
            notas_texto = unir_cadena(matriz_notas[fil], ", ")
            print(f"Alumno {fil + 1}: Notas -> [{notas_texto}]")
            encontrado = True
            
    if encontrado == False:
        print("No existen alumnos con aplazos.")

def porcentaje_aprobados_desaprobados(matriz_notas: list) -> None:
    total_alumnos = len(matriz_notas)
    aprobados = 0
    
    for fil in range(total_alumnos):
        # Corrección: Un alumno aprueba si las tres notas individuales son mayores o iguales a 7
        if matriz_notas[fil][0] >= 7 and matriz_notas[fil][1] >= 7 and matriz_notas[fil][2] >= 7:
            aprobados += 1
            
    desaprobados = total_alumnos - aprobados
    porcentaje_ap = (aprobados / total_alumnos) * 100
    porcentaje_des = (desaprobados / total_alumnos) * 100
    
    print("\n--- Porcentaje de aprobados/desaprobados ---")
    print(f"Aprobados: {porcentaje_ap:.2f}% ({aprobados} alumnos)")
    print(f"Desaprobados: {porcentaje_des:.2f}% ({desaprobados} alumnos)")

def trimestre_mejor_promedio(matriz_notas: list) -> None:
    total_alumnos = len(matriz_notas)
    suma_t1 = 0
    suma_t2 = 0
    suma_t3 = 0
    
    for fil in range(total_alumnos):
        # Corrección: Se extrae y suma cada columna por separado
        suma_t1 += matriz_notas[fil][0]
        suma_t2 += matriz_notas[fil][1]
        suma_t3 += matriz_notas[fil][2]
        
    promedio_t1 = suma_t1 / total_alumnos
    promedio_t2 = suma_t2 / total_alumnos
    promedio_t3 = suma_t3 / total_alumnos
    
    promedios = [promedio_t1, promedio_t2, promedio_t3]
    mejor_promedio = max(promedios)
    
    print("\n--- Promedios por Trimestre ---")
    print(f"Trimestre 1: {promedio_t1:.2f}")
    print(f"Trimestre 2: {promedio_t2:.2f}")
    print(f"Trimestre 3: {promedio_t3:.2f}")
    
    mejores_trimestres = []
    if promedio_t1 == mejor_promedio:
        mejores_trimestres.append("Trimestre 1")
    if promedio_t2 == mejor_promedio:
        mejores_trimestres.append("Trimestre 2")
    if promedio_t3 == mejor_promedio:
        mejores_trimestres.append("Trimestre 3")
            
    texto_trimestres = unir_cadena(mejores_trimestres, ", ")
    print(f"\nEl/Los trimestre(s) con mejor promedio: {texto_trimestres} ({mejor_promedio:.2f})")

def guardar_en_csv(matriz_notas: list, cargo_manualmente: bool) -> None:
    if cargo_manualmente == True:
        if len(matriz_notas) > 0:
            fecha_actual = datetime.now().strftime("%d-%m-%Y")
            nombre_archivo = f"{fecha_actual}.csv"
            
            archivo = open(nombre_archivo, "w", encoding="utf-8")
            archivo.write("trimestre1,trimestre2,trimestre3\n")
            
            limite_filas = len(matriz_notas)
            for fil in range(limite_filas):
                # Uso de join casero para formatear los valores separados por comas
                linea_notas = unir_cadena(matriz_notas[fil], ",")
                archivo.write(f"{linea_notas}\n")
                
            archivo.close()
            print(f"\nInformación guardada en: {nombre_archivo}")
