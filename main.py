import pygame

pygame.init()

# Ventana
ANCHO = 1000
ALTO = 600

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Rubio Survivor")

# Colores
NEGRO = (20, 20, 20)
AZUL = (0, 120, 255)

# Jugador
jugador_x = 500
jugador_y = 300
velocidad = 5

# FPS
clock = pygame.time.Clock()

ejecutando = True

while ejecutando:

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False

    teclas = pygame.key.get_pressed()

    if teclas[pygame.K_w]:
        jugador_y -= velocidad

    if teclas[pygame.K_s]:
        jugador_y += velocidad

    if teclas[pygame.K_a]:
        jugador_x -= velocidad

    if teclas[pygame.K_d]:
        jugador_x += velocidad

    pantalla.fill(NEGRO)

    pygame.draw.rect(
        pantalla,
        AZUL,
        (jugador_x, jugador_y, 50, 50)
    )

    pygame.display.flip()

    clock.tick(60)

pygame.quit()