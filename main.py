import pygame
import math

pygame.init()

# Ventana
ANCHO = 1000
ALTO = 600

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Rubio Survivor")

# Colores
NEGRO = (20, 20, 20)
AZUL = (0, 120, 255)
ROJO = (255, 50, 50)

# Jugador
jugador_x = 500
jugador_y = 300
velocidad_jugador = 5

# Enemigo
enemigo_x = 100
enemigo_y = 100
velocidad_enemigo = 2

clock = pygame.time.Clock()

ejecutando = True

while ejecutando:

    # Eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False

    # Movimiento jugador
    teclas = pygame.key.get_pressed()

    if teclas[pygame.K_w]:
        jugador_y -= velocidad_jugador

    if teclas[pygame.K_s]:
        jugador_y += velocidad_jugador

    if teclas[pygame.K_a]:
        jugador_x -= velocidad_jugador

    if teclas[pygame.K_d]:
        jugador_x += velocidad_jugador

    # Limitar jugador a la pantalla
    jugador_x = max(0, min(jugador_x, ANCHO - 50))
    jugador_y = max(0, min(jugador_y, ALTO - 50))

    # ==========================
    # IA DEL ENEMIGO
    # ==========================

    dx = jugador_x - enemigo_x
    dy = jugador_y - enemigo_y

    distancia = math.sqrt(dx**2 + dy**2)

    if distancia > 0:
        enemigo_x += (dx / distancia) * velocidad_enemigo
        enemigo_y += (dy / distancia) * velocidad_enemigo

    # ==========================
    # DIBUJADO
    # ==========================

    pantalla.fill(NEGRO)

    # Jugador
    pygame.draw.rect(
        pantalla,
        AZUL,
        (jugador_x, jugador_y, 50, 50)
    )

    # Enemigo
    pygame.draw.rect(
        pantalla,
        ROJO,
        (enemigo_x, enemigo_y, 50, 50)
    )

    pygame.display.flip()

    clock.tick(60)

pygame.quit()