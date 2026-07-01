
import json
import os

def guardar_json(ruta_archivo: str, objeto_guardar: any) -> bool:
    #Serializa y guarda la lista de alumnos calculando la ruta exacta del script."""
    if type(ruta_archivo) == str:
        # os.path.dirname(__file__) detecta la carpeta exacta donde está parado este archivos.py
        carpeta_script = os.path.dirname(__file__)
        ruta_completa = os.path.join(carpeta_script, ruta_archivo)
        
        retorno = True
        with open(ruta_completa, "w") as archivo:
            json.dump(objeto_guardar, archivo, indent=4)
        del archivo
    else:
        retorno = False

    return retorno

def leer_json(ruta_archivo: str) -> any | None:
    #Lee el archivo JSON calculando dinámicamente su ruta absoluta."""
    if type(ruta_archivo) == str:
        # Detecta automáticamente la subcarpeta 2_DO_PARCIALP2
        carpeta_script = os.path.dirname(__file__)
        ruta_completa = os.path.join(carpeta_script, ruta_archivo)
        
        if os.path.exists(ruta_completa) == True:
            with open(ruta_completa, "r") as archivo:
                alumnos = json.load(archivo)
            del archivo
        else:
            alumnos = None
    else:
        alumnos = None

    return alumnos
