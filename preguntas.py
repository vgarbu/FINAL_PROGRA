import random
from utilidades import *
from colorama import *


def mostrar_pregunta(pregunta,jugador):
    print(f"Categoria elegida: {pregunta["categoria"]}")
    print(f"Dificultad elegida: {pregunta["dificultad"]}")
    print(Fore.LIGHTYELLOW_EX + f"{pregunta['enunciado']}")
    for i in range(len(pregunta["opciones"])):
        print(Fore.LIGHTCYAN_EX + f"{i + 1}. {pregunta['opciones'][i]}")
    print(f"A. Comodin de descarte(Elimina dos opciones falsas): usos {jugador["descartes"]}")
    print(f"B. Comodin de pista(Unicamente se pueden utilizar en las preguntas dificiles): usos {jugador["pistas"]}")

def seleccionar_pregunta(preguntas_disponibles, dificultades, categorias):
    dificultad = validar_temas(dificultades, "Elija la dificultad de la pregunta (Facil, Media, Dificil): ")
    categoria = random.choice(categorias)
    preguntas = filtrar_preguntas_por_tema(preguntas_disponibles, categoria, dificultad)
    indice_elegido, pregunta_elegida = random.choice(preguntas)
    pregunta_elegida = preguntas_disponibles.pop(indice_elegido)

    return pregunta_elegida

def filtrar_preguntas_por_tema(preguntas_disponibles, categoria, dificultad):
    preguntas = []
    for i in range(len(config_jugador["preguntas_disponibles"])):
        if preguntas_disponibles[i]["categoria"] == categoria and preguntas_disponibles[i]["dificultad"] == dificultad:
            preguntas.append((i, preguntas_disponibles[i]))
    return preguntas

def validar_temas(lista, mensaje):
    categoria = input(f"{mensaje}: ").strip().capitalize()
    while categoria not in lista:
        categoria = input(f"{mensaje}: ").strip().capitalize()

    return categoria

def mostrar_descartes(pregunta):
    opciones = pregunta["opciones"]
    respuestas_correctas = pregunta["respuesta"] 
    opciones_incorrectas = almacenar_incorrectas(opciones, respuestas_correctas)
    descartadas = random.sample(opciones_incorrectas, 2)
    restantes = obtener_opciones_restantes(opciones, descartadas)

    print("Opciones descartadas:")
    for i in descartadas:
        print(Fore.RED + f"- {opciones[i]}")
    print("Opciones restantes:")
    for i in restantes:
        print(Fore.GREEN + f"{i + 1}. {opciones[i]}")

def almacenar_incorrectas(opciones, respuestas_correctas):
    opciones_incorrectas = []
    for i in range(len(opciones)):
        if opciones[i] not in respuestas_correctas:
            opciones_incorrectas.append(i)
    return opciones_incorrectas

def obtener_opciones_restantes(opciones, descartadas):
    opciones_restantes = []
    for i in range(len(opciones)):
        if i not in descartadas:
            opciones_restantes.append(i)
    return opciones_restantes

def mostrar_pista(pregunta):
    pista = pregunta.get("pista", "")
    if pista:
        print(Fore.LIGHTMAGENTA_EX + f"Pista: {pista}")
    else:
        print("No hay pista disponible para esta pregunta.")