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

# Vida
vida = 100

# Fuente
fuente = pygame.font.SysFont(None, 40)

# Estado juego
game_over = False

clock = pygame.time.Clock()

ejecutando = True

while ejecutando:

    # Eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False

    # Movimiento jugador
    teclas = pygame.key.get_pressed()

    if not game_over:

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

    # IA enemigo
    dx = jugador_x - enemigo_x
    dy = jugador_y - enemigo_y

    distancia = math.sqrt(dx**2 + dy**2)

    if distancia > 0 and not game_over:
        enemigo_x += (dx / distancia) * velocidad_enemigo
        enemigo_y += (dy / distancia) * velocidad_enemigo

    # Colisión
    jugador_rect = pygame.Rect(jugador_x, jugador_y, 50, 50)
    enemigo_rect = pygame.Rect(enemigo_x, enemigo_y, 50, 50)

    if jugador_rect.colliderect(enemigo_rect):
        vida -= 0.2

        if vida <= 0:
            vida = 0
            game_over = True

    # Dibujar
    pantalla.fill(NEGRO)

    pygame.draw.rect(
        pantalla,
        AZUL,
        (jugador_x, jugador_y, 50, 50)
    )

    pygame.draw.rect(
        pantalla,
        ROJO,
        (enemigo_x, enemigo_y, 50, 50)
    )

    texto_vida = fuente.render(
        f"VIDA: {int(vida)}",
        True,
        (255, 255, 255)
    )

    pantalla.blit(texto_vida, (20, 20))

    if game_over:

        texto_go = fuente.render(
            "GAME OVER",
            True,
            (255, 0, 0)
        )

        pantalla.blit(
            texto_go,
            (
                ANCHO // 2 - texto_go.get_width() // 2,
                ALTO // 2
            )
        )

    pygame.display.flip()

    clock.tick(60)

pygame.quit()