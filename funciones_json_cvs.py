import json
from colorama import Fore, init

init(autoreset = True)

def guardar_estadisticas(nombre_archivo, jugador):
    partida = {
        "usuario": jugador["nombre"],
        "puntaje": jugador["puntaje"],
        "tiempo": jugador["tiempo"],
        "aciertos": jugador["aciertos"],
        "fallos": jugador["fallos"]
    }
    datos = []

    archivo = open(nombre_archivo, "r", encoding = "utf-8")
    contenido = archivo.read()
    if contenido != "":
        datos = json.loads(contenido)
    archivo.close()

    guardar_partida(datos,partida,jugador["nombre"])

    archivo = open(nombre_archivo, "w", encoding = "utf-8")
    json.dump(datos, archivo, indent = 4)
    archivo.close()

def guardar_partida(datos,partida,nombre_jugador):
    encontrado = False
    for i in range(len(datos)):
        if datos[i]["usuario"] == nombre_jugador:
            datos[i] = partida
            encontrado = True
            break
    if encontrado == False:
        datos.append(partida)

def cargar_configuracion(ruta):
    archivo = open(ruta, "r", encoding = "utf-8")
    config = json.load(archivo)
    archivo.close()
    return config

def cargar_preguntas_desde_csv(archivo):
    preguntas = []
    try:
        lineas = leer_archivo_csv(archivo)
        for i in range(1, len(lineas)):  
            linea = lineas[i].strip()
            partes = linea.split(",")
            enunciado = partes[0]
            opciones_str = partes[1]
            respuesta = partes[2].strip()
            categoria = partes[3].strip().capitalize()
            dificultad = partes[4].strip().capitalize()
            pista = partes[5].strip() 
            opciones = opciones_str.split("|")
            respuesta_nro = obtener_indice(opciones, respuesta)
            pregunta = crear_diccionario_preguntas(enunciado,opciones,respuesta, respuesta_nro, categoria,dificultad,pista)
            preguntas.append(pregunta)
    except FileNotFoundError:
        print(f"No se encontro el archivo de preguntas en {archivo}")
    return preguntas

def crear_diccionario_preguntas(enunciado,opciones,respuesta, respuesta_nro, categoria,dificultad,pista):
    diccionario_preguntas = {
            "enunciado": enunciado,
            "opciones": opciones,
            "respuesta": (respuesta, respuesta_nro),
            "categoria": categoria,
            "dificultad": dificultad,
            "pista": pista
        }
    return diccionario_preguntas

def leer_archivo_csv(nombre_archivo):
    with open(nombre_archivo, "r", encoding = "utf-8") as archivo:
        lineas = archivo.readlines()
    return lineas

def obtener_indice(opciones,respuesta):
    respuesta_nro = ""
    posicion = -1
    for i in range(len(opciones)):
        if opciones[i] == respuesta:
            posicion = i
            break
    if posicion != -1:
        respuesta_nro = str(posicion + 1)
    return respuesta_nro

def mostrar_estadisticas(nombre_archivo):
    print("--------------------------------------------------------------")
    print("###################### ESTADISITICAS #########################")
    print("--------------------------------------------------------------")
    datos = leer_archivos_json(nombre_archivo)
    for estadistica in datos:
        print(Fore.YELLOW + f"Usuario 👤: {estadistica['usuario']}")
        print(Fore.GREEN + f"Puntaje: {estadistica['puntaje']} ⭐")
        print(Fore.BLUE + f"Tiempo 🕑: {estadistica['tiempo']:.2f} segundos")
        print(Fore.GREEN + f"Aciertos: {estadistica['aciertos']} 🎉")
        print(Fore.RED + f"Fallos: {estadistica['fallos']} ❌")
        print()

def leer_archivos_json(nombre_archivo):
    with open(nombre_archivo, "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)
    return datos