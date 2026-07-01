import prints
import inputs
import funciones

def ejecutar_menu() -> None:
    matriz_notas = []
    cargo_manualmente = False
    ejecutar = True
    
    while ejecutar:
        prints.mostrar_menu_principal()
        opcion = inputs.pedir_opcion_menu()
        
        if opcion == "1":
            sub_opcion = inputs.pedir_sub_opcion()
            if sub_opcion == "1":
                matriz_notas = funciones.cargar_secuencial()
                cargo_manualmente = True
            if sub_opcion == "2":
                matriz_notas = funciones.cargar_desde_csv()
                cargo_manualmente = False
            if sub_opcion != "1" and sub_opcion != "2":
                prints.mostrar_error_sub_opcion()
                
        if inputs.es_opcion_informes(opcion) == True:
            if len(matriz_notas) == 0:
                prints.mostrar_error_carga()
            else:
                if opcion == "2":
                    funciones.mostrar_desaprobados(matriz_notas)
                if opcion == "3":
                    funciones.mostrar_aplazos(matriz_notas)
                if opcion == "4":
                    funciones.porcentaje_aprobados_desaprobados(matriz_notas)
                if opcion == "5":
                    funciones.trimestre_mejor_promedio(matriz_notas)
                    
        if opcion == "6":
            funciones.guardar_en_csv(matriz_notas, cargo_manualmente)
            prints.mostrar_despedida()
            ejecutar = False
            
        if inputs.validar_opcion_invalida(opcion) == True:
            prints.mostrar_error_sub_opcion()

