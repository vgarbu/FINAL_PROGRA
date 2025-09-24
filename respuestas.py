import time
from colorama import *
from utilidades import *
from preguntas import *

def verificar_respuesta(pregunta,tiempo_por_pregunta, jugador):
    inicio = time.time()
    puntaje = 0
    while True:
        respuesta = input("Ingrese su respuesta: ").strip().capitalize()
        fin = time.time()
        total = round(fin - inicio, 2)

        if not verificar_tiempo(tiempo_por_pregunta, total):
            break 

        if respuesta in ["A", "B"]:
            definir_comodines(respuesta, pregunta, jugador)
            continue

        if respuesta.isdigit():
            numero = int(respuesta)
            if 1 <= numero <= 4:
                respuesta_usuario = pregunta["opciones"][numero - 1]
                puntaje = evaluar_respuesta(respuesta_usuario, pregunta)
                break
            elif respuesta in pregunta["opciones"]:
                puntaje = evaluar_respuesta(respuesta, pregunta)
                break
            else:
                print("Número fuera de rango. Intente nuevamente.")
                continue
        elif respuesta in pregunta["opciones"]:
                puntaje = evaluar_respuesta(respuesta, pregunta)
                break
        else:
            print("Respuesta no reconocida. Intente nuevamente.")
            continue

    return puntaje

def evaluar_respuesta(respuesta, pregunta):
    if respuesta in pregunta["respuesta"]:
        print(Fore.GREEN + "Correcto 👏")
        puntaje = obtener_puntaje(pregunta["dificultad"])
        print(f"Ganaste {puntaje} puntos")
    else:
        print(Fore.RED + "Incorrecto 👎")
        print(f"La respuesta correcta es: {pregunta["respuesta"][0]}")
        puntaje = 0
    return puntaje

def definir_comodines(respuesta, pregunta, jugador):
    if respuesta == "A":
        if jugador["descartes"] > 0:
            mostrar_descartes(pregunta)
            jugador["descartes"] -= 1
        else:
            print("No te quedan descartes.")
    elif respuesta == "B":
        if jugador["pistas"] > 0:
            if pregunta["dificultad"] == "Dificil":
                mostrar_pista(pregunta)
                jugador["pistas"] -= 1
            else:
                print("La pista solo se puede usar en preguntas difíciles.")
        else:
            print("No te quedan pistas")
    else:
        print("No es valida")
