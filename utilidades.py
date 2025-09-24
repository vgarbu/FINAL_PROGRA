from funciones_json_cvs import *

DIFICULTADES = ["Facil", "Media", "Dificil"]
CATEGORIAS = ["Mundiales", "Jugadores", "Clubes", "Futbol europeo", "Futbol sudamericano"]

config_juego = cargar_configuracion("configuracion.json")
config_jugador = {
    "tiempo_por_pregunta": config_juego["tiempo_por_pregunta"],
    "preguntas_disponibles": cargar_preguntas_desde_csv("preguntas.csv"),
}

def verificar_tiempo(tiempo_por_pregunta, tiempo):
    if tiempo > tiempo_por_pregunta:
        print("⏰ Su tiempo ha finalizado. No suma puntos.")
        return False
    return True

def calificacion_puntajes():
    puntos = {
        "Facil": 10,
        "Media": 20,
        "Dificil": 30
    }
    return puntos

def obtener_puntaje(dificultad):
    puntajes = calificacion_puntajes()
    puntaje = 0
    if dificultad in puntajes:
        puntaje = puntajes[dificultad]
    return puntaje