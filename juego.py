import pygame, time, random, sys
from funciones_cvs import cargar_configuracion, cargar_preguntas_desde_csv
from colores import *

pygame.init()
clock = pygame.time.Clock()

# === COLORES ===
NEGRO = (0,0,0)
BLANCO = (255,255,255)
VERDE_OSCURO = (0,100,0)
VERDE_AGREGADO = (0,200,0)
ROJO = (200,0,0)
GRIS_CLARO = (200,200,200)

# === PANTALLA ===
ANCHO, ALTO = 1600, 900
ventana = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Trivia de fútbol")
fuente = pygame.font.SysFont("Arial", 50)
fuente_grande = pygame.font.SysFont("Arial", 85)
fuente_chica = pygame.font.SysFont("Arial", 32)

# === CARGA DE RECURSOS ===
fondo_menu = pygame.image.load(r"C:\Users\Valen\Desktop\Repo programacion\Garbuglio.Valentino.Bast.Alex.SegundoParcial\Tp.Final\pygame\Score hero.jpg")
fondo_menu = pygame.transform.scale(fondo_menu, (ANCHO, ALTO))

fondo_juego = pygame.image.load(r"C:\Users\Valen\Desktop\Repo programacion\Garbuglio.Valentino.Bast.Alex.SegundoParcial\Tp.Final\pygame\Cancha_de_futbol.jpg")
fondo_juego = pygame.transform.scale(fondo_juego, (ANCHO, ALTO))

logo_config = pygame.image.load(r"C:\Users\Valen\Desktop\Repo programacion\Garbuglio.Valentino.Bast.Alex.SegundoParcial\Tp.Final\pygame\6002fa9051c2ec00048c6c7a.png")
logo_config = pygame.transform.scale(logo_config, (80, 80))  # tamaño reducido

fondo_trivia = pygame.image.load(r"C:\Users\Valen\Desktop\Repo programacion\Garbuglio.Valentino.Bast.Alex.SegundoParcial\Tp.Final\pygame\ChatGPT Image 13 sept 2025, 08_36_29 p.m..png")
fondo_trivia = pygame.transform.scale(fondo_trivia, (ANCHO, ALTO))

sonido_click = pygame.mixer.Sound(r"C:\Users\Valen\Desktop\Repo programacion\Garbuglio.Valentino.Bast.Alex.SegundoParcial\Tp.Final\pygame\Mouse Click Sound Effect (mp3cut.net) (1).mp3")

fondo_ranking = pygame.image.load(r"pygame/ChatGPT Image 24 sept 2025, 12_17_15 a.m..png")
fondo_ranking = pygame.transform.scale(fondo_ranking, (ANCHO, ALTO))

# === Configuracion (desde JSON + defaults) ===
cfg = cargar_configuracion("configuracion.json") or {}
CANTIDAD_PREGUNTAS = int(cfg.get("cantidad_preguntas", 5))     # preguntas por jugador
TIEMPO_PREGUNTA    = int(cfg.get("tiempo_por_pregunta", 15))   # segundos por pregunta

# === Puntajes por dificultad ===
PUNTAJES = {"facil": 10, 
            "media": 20,
            "dificil": 30
            }

# === Cargar preguntas desde CSV ===
TODAS = cargar_preguntas_desde_csv("preguntas.csv") 

# === Utilidades ===
def crear_jugador(nombre):
    return {"nombre": nombre, 
            "puntaje": 0, 
            "aciertos": 0, 
            "fallos": 0
            }

def pedir_texto(mensaje):
    texto = ""
    escribiendo = True
    while escribiendo:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                quit()
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_RETURN:
                    escribiendo = False
                    return texto
                elif e.key == pygame.K_BACKSPACE:
                    texto = texto[:-1]
                else:
                    texto = texto + e.unicode
        ventana.fill(NEGRO)
        ventana.blit(fuente.render(mensaje, True, BLANCO), (50, 360))
        ventana.blit(fuente.render(texto, True, BLANCO), (50, 430))
        pygame.display.update()

def pedir_dificultad(jugador_nombre):
    while True:
        ventana.blit(fondo_juego, (0, 0))
        ventana.blit(fuente.render(f"Turno de: {jugador_nombre}", True, NEGRO), (340, 140))
        ventana.blit(fuente.render("Elegí dificultad:", True, NEGRO), (340, 270))
        ventana.blit(fuente.render("1-Fácil", True, NEGRO), (420, 370))
        ventana.blit(fuente.render("2-Media", True, NEGRO), (420, 440))
        ventana.blit(fuente.render("3-Difícil", True, NEGRO), (420, 510))
        ventana.blit(fuente_chica.render("Presioná 1, 2 o 3", True, NEGRO), (340, 580))
        pygame.display.update()

        for i in pygame.event.get():
            if i.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif i.type == pygame.KEYDOWN:
                teclas = {
                    pygame.K_1: "facil",
                    pygame.K_2: "media",
                    pygame.K_3: "dificil"
                }
                if i.key in teclas:
                    sonido_click.play()
                    return teclas[i.key]

def elegir_pregunta(disponibles, dificultad):
    dif = dificultad.lower()
    lista_candidatas = []
    for i in disponibles:
        if i["dificultad"].lower() == dif:
            lista_candidatas.append(i)
    if len(lista_candidatas) == 0:
        pregunta = None
    else:
        pregunta = random.choice(lista_candidatas)
    return pregunta


def mostrar_pregunta_y_leer_respuesta(pregunta, jugador_nombre, tiempo_max):
    # Mezclar opciones UNA sola vez y conservar ese orden
    opciones_mostradas = []
    for i in pregunta["opciones"]:
        opciones_mostradas.append(i)

    letras = ["A", "B", "C", "D"]
    tecla_a_idx = {"A":0, "B":1, "C":2, "D":3}

    inicio = time.time()
    seleccion = None  # "A"/"B"/"C"/"D"
    respuesta_final = None

    while True:
        restante = int(tiempo_max - (time.time() - inicio))
        if restante <= 0:
            respuesta_final = None
            break  # Salimos del bucle cuando se acaba el tiempo

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                quit()
            elif e.type == pygame.KEYDOWN:
                if e.unicode.upper() in letras:
                    sonido_click.play()
                    seleccion = e.unicode.upper()
                elif e.key == pygame.K_RETURN:
                    if seleccion is None:
                        respuesta_final = None
                    else:
                        idx = tecla_a_idx[seleccion]
                        respuesta_final = opciones_mostradas[idx]
                    break  # Salimos del bucle cuando confirma

        # Si ya tenemos respuesta, salimos
        if respuesta_final is not None:
            break

        # Dibujo
        ventana.blit(fondo_trivia, (0, 0))
        ventana.blit(fuente.render(f"Turno: {jugador_nombre}", True, NEGRO), (680, 22))

        # Enunciado
        enun = pregunta["enunciado"]
        ventana.blit(fuente.render(enun, True, NEGRO), (200, 110))

        # Opciones
        y = 255
        for i in range(len(opciones_mostradas)):
            opcion = opciones_mostradas[i]
            texto =  opcion
            ventana.blit(fuente.render(texto, True, NEGRO), (380, y))
            y += 110

        # UI de ayuda
        ventana.blit(fuente_chica.render("Elegi A/B/C/D y presioná ENTER para confirmar", True, NEGRO), (430, 830))
        ventana.blit(fuente_chica.render(f"Tiempo: {restante}s", True, NEGRO), (140, 830))
        if seleccion:
            ventana.blit(fuente_grande.render(f"Seleccionado: {seleccion}", True, NEGRO), (240, 700))

        pygame.display.update()
        clock.tick(60)

    # Mensaje de tiempo acabado
    if respuesta_final is None and restante <= 0:
        ventana.fill(ROJO)
        ventana.blit(fuente.render("Se acabó el tiempo! No suma puntos.", True, BLANCO), (200, 400))
        pygame.display.update()
        pygame.time.delay(1500)

    return respuesta_final, opciones_mostradas

def partir_texto(texto, font, max_width):
    """Divide un texto en líneas para que no se corte fuera de la pantalla."""
    palabras = texto.split(" ")
    lineas, actual = [], ""
    for i in palabras:
        prueba = (actual + " " + i).strip()
        if font.size(prueba)[0] <= max_width:
            actual = prueba
        else:
            if actual:
                lineas.append(actual)
            actual = i
    if actual:
        lineas.append(actual)
    return lineas

def puntaje_por_dificultad(dif):
    return PUNTAJES.get(dif.lower(), 0)

def verificar_ganador(j1, j2):
    ganador = None
    if j1["puntaje"] > j2["puntaje"]:
        ganador = j1["nombre"]
    elif j2["puntaje"] > j1["puntaje"]:
        ganador = j2["nombre"]
    return ganador

# === ESTADOS DEL JUEGO ===
estado = "menu"
turno = 1  # 1 -> jugador1, 2 -> jugador2
ronda = 0  # cada ronda = ambos jugadores respondieron una (total = CANTIDAD_PREGUNTAS rondas)
jug1 = jug2 = None

# Para no repetir preguntas exactas, iremos sacando del pool general cuando se usen
pool_preguntas = []
for p in TODAS:
    pool_preguntas.append(p) 

while True:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            pygame.quit(); raise SystemExit
        elif i.type == pygame.KEYDOWN and i.key == pygame.K_ESCAPE:
            estado = "menu"

    if estado == "menu":
        ventana.blit(fondo_menu, (0, 0))
        ventana.blit(logo_config, (ANCHO - 100, 20))
        ventana.blit(fuente_grande.render("TRIVIA DE FÚTBOL", True, BLANCO), (420, 330))
        boton_rect = pygame.Rect(450, 490, 580, 87)  
        pygame.draw.rect(ventana, AZUL_CLARO, boton_rect, border_radius=15)
        texto_boton = fuente.render("Haz click aquí para iniciar", True, BLANCO)
        ventana.blit(texto_boton,(450, 500))

        pygame.display.update()

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                quit()
            elif boton_rect.collidepoint(pygame.mouse.get_pos()):
                if pygame.mouse.get_pressed()[0]:  
                    sonido_click.play()
                    nombre1 = pedir_texto("Nombre jugador 1")
                    nombre2 = pedir_texto("Nombre jugador 2")
                    jug1 = crear_jugador(nombre1)
                    jug2 = crear_jugador(nombre2)
                    turno = 1
                    ronda = 0
                    pool_preguntas = []
                    for p in TODAS:
                        pool_preguntas.append(p) 
                    estado = "juego"
                    time.sleep(0.15)


    elif estado == "juego":
        ventana.blit(fondo_trivia, (0, 0))
        if ronda < CANTIDAD_PREGUNTAS:
            if turno == 1:
                jugador = jug1
            else:
                jugador = jug2
            dif = pedir_dificultad(jugador["nombre"])

            # Elegir una pregunta disponible de esa dificultad
            pregunta = elegir_pregunta(pool_preguntas, dif)
            if pregunta is None:
                # Si no hay de esa dif, avisar y dejar elegir otra
                ventana.fill(ROJO)
                ventana.blit(fuente.render(f"No hay preguntas de dificultad '{dif}'.", True, NEGRO), (200, 380))
                ventana.blit(fuente_chica.render("Presioná cualquier tecla para elegir otra dificultad.", True, NEGRO), (200, 450))
                pygame.display.update()
                continue

            # Realizar pregunta
            elegida, orden_mostrado = mostrar_pregunta_y_leer_respuesta(pregunta, jugador["nombre"], TIEMPO_PREGUNTA)

            # Verificar acierto (comparando por texto, sin remezclar)
            correcta_texto = pregunta["respuesta"]
            if pregunta["respuesta"][0] != pregunta["respuesta"]:
                correcta_texto = pregunta["respuesta"][0]

            if elegida is not None and elegida == correcta_texto:
                acierto = True
            else:
                acierto = False

            puntos = 0  
            if acierto:
                puntos = puntaje_por_dificultad(dif)

            # Feedback breve
            ventana.fill(VERDE_AGREGADO if acierto else ROJO)
            msg = "Incorrecto. Correcta: " + str(correcta_texto)
            if acierto:
                msg = "Correcto"
            ventana.blit(fuente.render(msg, True, BLANCO), (200, 400))
            pygame.display.update()
            pygame.time.delay(1200)

            # Actualizar stats
            if acierto:
                jugador["aciertos"] += 1
                jugador["puntaje"] += puntos
            else:
                jugador["fallos"] += 1

            # Sacar la pregunta del pool para no repetirla EXACTA
            try:
                pool_preguntas.remove(pregunta)
            except ValueError:
                pass

            # Cambiar turno / ronda
            if turno == 1:
                turno = 2
            else:
                turno = 1
                ronda += 1
        else:
            estado = "resultado"
            continue  

    elif estado == "resultado":
        ventana.blit(fondo_ranking, (0, 0))

        # --- Determinar ganador ---
        if jug1["puntaje"] > jug2["puntaje"]:
            primero, segundo = jug1, jug2
        elif jug2["puntaje"] > jug1["puntaje"]:
            primero, segundo = jug2, jug1
        else:  # empate
            primero, segundo = jug1, jug2  

        ventana.blit(fuente.render(f"{primero['nombre']}", True, BLANCO), (400, 310)) 
        ventana.blit(fuente.render(f"Puntos: {primero['puntaje']} (Aciertos: {primero['aciertos']})", True, BLANCO), (400, 360))

        ventana.blit(fuente.render(f"{segundo['nombre']}", True, BLANCO), (400, 550))  
        ventana.blit(fuente.render(f"Puntos: {segundo['puntaje']} (Aciertos: {segundo['aciertos']})", True, BLANCO), (400, 600))

        if jug1["puntaje"] == jug2["puntaje"]:
            ventana.blit(fuente.render("Empate", True, BLANCO), (660, 220))
        else:
            ventana.blit(fuente.render(f"Ganador: {primero['nombre']}", True, BLANCO), (660, 220))

        ventana.blit(fuente_chica.render("Presioná ESC para volver al menú y jugar otra vez.", True, BLANCO), (480, 760))

        pygame.display.update()

    clock.tick(60)
