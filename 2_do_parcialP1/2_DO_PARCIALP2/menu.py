import inputs
import funciones
import archivos
import prints

def ejecutar_menu() -> None:
    # Variables de control e inicialización del sistema de egresados
    lista_principal_alumnos = []
    datos_cargados = False
    archivo_datos = "alumnos.json"
    ejecutar_programa = True
    
    while ejecutar_programa == True:
        prints.mostrar_menu_principal()
        opcion = input("Seleccione una opción (1-6): ")
        
        #OPCIÓN 1: CARGAR ALUMNOS
        if opcion == "1":
            print("\n--- Opciones de Carga ---")
            print("1. Cargar desde archivo JSON")
            print("2. Carga manual de alumno")
            tipo_carga = inputs.pedir_entero_rango("Seleccione tipo de carga (1-2): ", 1, 2)
            
            # SUBOPCIÓN 1: CARGA DESDE ARCHIVO JSON
            if tipo_carga == 1:
                datos_leidos = archivos.leer_json(archivo_datos)
                if datos_leidos != None:
                    largo_leidos = len(datos_leidos)
                    if len(lista_principal_alumnos) > 0:
                        print(f"\n Ya existen {len(lista_principal_alumnos)} alumnos en memoria.")
                        print("1. Mantener datos actuales (añadir los nuevos al final)")
                        print("2. Sobreescribir la lista con los datos del archivo")
                        decision = inputs.pedir_entero_rango("Seleccione una opción (1-2): ", 1, 2)
                        
                        if decision == 1:
                            for i in range(largo_leidos):
                                lista_principal_alumnos.append(datos_leidos[i])
                            print(f"\n Se añadieron {largo_leidos} alumnos.")
                        else:
                            while len(lista_principal_alumnos) > 0:
                                lista_principal_alumnos.pop()
                            for i in range(largo_leidos):
                                lista_principal_alumnos.append(datos_leidos[i])
                            print(f"\nLista sobreescrita con {largo_leidos} alumnos.")
                    else:
                        for i in range(largo_leidos):
                            lista_principal_alumnos.append(datos_leidos[i])
                        print(f"\nSe cargaron {largo_leidos} alumnos desde el archivo JSON.")
                    datos_cargados = True
                else:
                    print("\nNo se pudo leer el archivo o el mismo no existe.")

            #SUBOPCIÓN 2: CARGA MANUAL DE ALUMNO
            elif tipo_carga == 2:
                print("\n--- Ingrese Datos del Alumno ---")
                nombre = inputs.pedir_cadena("Nombre: ")
                apellido = inputs.pedir_cadena("Apellido: ")
                egreso = inputs.pedir_egreso("Año de egreso (1991-2026): ")
                plan = inputs.pedir_plan("Plan de estudio (1991, 2003, 2024): ")
                nota = inputs.pedir_nota_promedio("Nota promedio (6.0 - 10.0): ")
                
                legajo = funciones.generar_legajo_unico(lista_principal_alumnos)
                nuevo_alumno = {
                    "legajo": legajo,
                    "nombre": nombre,
                    "apellido": apellido,
                    "egreso": egreso,
                    "plan": plan,
                    "nota_promedio": nota
                }
                
                prints.mostrar_datos_confirmacion(nuevo_alumno)
                if inputs.pedir_confirmacion("¿Confirma agregar este alumno? (s/n): ") == True:
                    lista_principal_alumnos.append(nuevo_alumno)
                    datos_cargados = True
                    print("\nAlumno agregado de manera exitosa.")
                else:
                    print("\nOperación declinada. Registro descartado.")

        # OPCIÓN 2: EGRESADOS POR PLAN
        elif opcion == "2":
            if datos_cargados == True:
                plan_buscado = inputs.pedir_plan("\nIngrese el plan a consultar (1991, 2003, 2024): ")
                resultados_plan = []
                if funciones.filtrar_alumnos_por_plan(lista_principal_alumnos, plan_buscado, resultados_plan) == True:
                    print(f"\n--- LISTADO DE EGRESADOS - PLAN {plan_buscado} ---")
                    prints.mostrar_lista_alumnos(resultados_plan)
                else:
                    print(f"\nNo hay alumnos recibidos del plan {plan_buscado} todavía.")
            else:
                print("\nOperación denegada. Primero debe cargar los alumnos en la opción 1.")

        # OPCIÓN 3: ANTERIORES AL AÑO 2000 
        elif opcion == "3":
            if datos_cargados == True:
                resultados_anteriores = []
                if funciones.filtrar_alumnos_anteriores_por_año(lista_principal_alumnos, 2000, resultados_anteriores) == True:
                    print("\n--- EGRESADOS ANTERIORES AL AÑO 2000 ---")
                    prints.mostrar_lista_alumnos(resultados_anteriores)
                    promedio = funciones.calcular_promedio_general(resultados_anteriores)
                    print(f"Nota promedio general de los egresados encontrados: {promedio:.2f}")
                else:
                    print("\nNo se encontraron egresados anteriores al año 2000 en el sistema.")
            else:
                print("\nOperación denegada. Primero debe cargar los alumnos en la opción 1.")

        #OPCIÓN 4: BUSCAR POR NOMBRE/APELLIDO 
        elif opcion == "4":
            if datos_cargados == True:
                termino = inputs.pedir_cadena("\nIngrese el nombre o apellido a buscar (mínimo 3 letras): ")
                resultados_busqueda = []
                cantidad = funciones.buscar_alumnos_por_criterio(lista_principal_alumnos, termino, resultados_busqueda)
                print(f"\nCantidad de alumnos encontrados: {cantidad}")
                
                if cantidad > 0:
                    print("--- ALUMNOS ENCONTRADOS ---")
                    prints.mostrar_lista_alumnos(resultados_busqueda)
                else:
                    print("No se encontraron alumnos que coincidan con la búsqueda.")
            else:
                print("\nOperación denegada. Primero debe cargar los alumnos en la opción 1.")

        #OPCIÓN 5: SALÓN DE LA FAMA 
        elif opcion == "5":
            if datos_cargados == True:
                resultados_fama = []
                if funciones.obtener_salon_fama(lista_principal_alumnos, resultados_fama) == True:
                    print("\n--- SALÓN DE LA FAMA (Promedio >= 9, Ordenados de Mayor a Menor) ---")
                    prints.mostrar_lista_alumnos(resultados_fama)
                else:
                    print("\nNo se encontró ningún alumno con nota promedio mayor o igual a 9.")
            else:
                print("\nOperación denegada. Primero debe cargar los alumnos en la opción 1.")

        # OPCIÓN 6: SALIR 
        elif opcion == "6":
            if archivos.guardar_json(archivo_datos, lista_principal_alumnos) == True:
                print("\n[OK] Base de datos actualizada en el JSON de manera segura.")
            else:
                print("\nLos datos no pudieron almacenarse.")
            print("¡Gracias por utilizar el sistema de egresados de la UTN FRA!")
            ejecutar_programa = False
            
        else:
            print("\nOpción inválida. Por favor, elija un número del 1 al 6.")
