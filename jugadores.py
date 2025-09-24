import time
from funciones_json_cvs import *
from preguntas import *
from respuestas import *
from utilidades import *
from colorama import *


def jugar():
    jugador1 = input("Jugador 1. Ingrese su usuario: ")
    jugador2 = input("Jugador 2. Ingrese su usuario: ")
    cantidad = config_juego["cantidad_preguntas"]
    resultado1 = crear_diccionario_jugador(jugador1)
    resultado2 = crear_diccionario_jugador(jugador2)

    jugar_rondas(cantidad, resultado1, resultado2, config_jugador)
    definir_ganador(resultado1, resultado2, jugador1, jugador2)

    for resultado in [resultado1, resultado2]:
        guardar_estadisticas("estadisticas.json", resultado)

def crear_diccionario_jugador(jugador):
    diccionario = {
        "nombre": jugador, 
        "puntaje": 0, 
        "aciertos": 0, 
        "fallos": 0, 
        "tiempo": 0,
        "descartes": 1,
        "pistas": 1
    }
    return diccionario

def definir_ganador(resultado1, resultado2, jugador1, jugador2):
    ganador =  verificar_ganador(resultado1, resultado2, jugador1, jugador2, "puntaje")
    if not ganador:
        #juego_bonus(jugador1, jugador2)
        pass

def verificar_ganador(resultado1, resultado2, jugador1, jugador2, mensaje):
    ganador = False
    if resultado1[f"{mensaje}"] > resultado2[f"{mensaje}"]:
        print()
        print(f"El ganador de la trivia es el usuario {jugador1}")
        ganador = True
    elif resultado1[f"{mensaje}"] < resultado2[f"{mensaje}"]:
        print()
        print(f"El ganador de la trivia es el usuario {jugador2}")
        ganador = True
    return ganador

def jugar_rondas(cantidad, resultado1, resultado2, config_jugador):
    for ronda in range(cantidad):
        print(f"Ronda {ronda + 1}")
        print(f"Turno de {resultado1["nombre"]}")
        jugar_por_tiempo(resultado1, config_jugador)

        print(f"Turno de {resultado2["nombre"]}")
        jugar_por_tiempo(resultado2, config_jugador)

def actualizar_estadisticas(puntos, jugador):
    if puntos > 0:
        jugador["aciertos"] += 1
    else:
        jugador["fallos"] += 1

def jugar_por_tiempo(jugador, config_jugador):
    inicio = time.time()
    jugar_turno(jugador, config_jugador)
    fin = time.time()
    jugador["tiempo"] += round(fin - inicio, 2)

def jugar_turno(jugador, config_jugador):
    pregunta_elegida = seleccionar_pregunta(config_jugador["preguntas_disponibles"], DIFICULTADES, CATEGORIAS)
    if pregunta_elegida != None:
        print(Fore.YELLOW + "Tenes 15 segundos para responder")
        mostrar_pregunta(pregunta_elegida,jugador)
        puntos = verificar_respuesta(pregunta_elegida, config_jugador["tiempo_por_pregunta"], jugador)
        jugador["puntaje"] += puntos
        actualizar_estadisticas(puntos, jugador)
    else:
        print("No vale repetir la pregunta 🙅‍♂️")