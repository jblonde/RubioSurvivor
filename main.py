import pygame
import math
import random

pygame.init()

# ==========================
# CONFIGURACIÓN
# ==========================

ANCHO = 1000
ALTO = 600

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Rubio Survivor")

#=========
# Carga del personaje principal
#=========

player_img = pygame.image.load("assets/player.png")
player_img = pygame.transform.scale(player_img, (90, 90))

enemy_img = pygame.image.load("assets/enemy.png")
enemy_img = pygame.transform.scale(enemy_img, (80, 80))

arrow_img = pygame.image.load("assets/arrow.png")
arrow_img = pygame.transform.scale(arrow_img, (104, 84))

boss_img = pygame.image.load("assets/boss.png")
boss_img = pygame.transform.scale(boss_img, (180, 180))

clock = pygame.time.Clock()

# ==========================
# COLORES
# ==========================

NEGRO = (20, 20, 20)
AZUL = (0, 120, 255)
ROJO = (255, 50, 50)
BLANCO = (255, 255, 255)
AMARILLO = (255, 255, 0)
VERDE = (0, 255, 0)

# ==========================
# JUGADOR
# ==========================

jugador_x = 500
jugador_y = 300
velocidad_jugador = 5

vida = 100

# ==========================
# ESTADÍSTICAS
# ==========================

kills = 0
boss = None

# ==========================
# ENEMIGOS
# ==========================

enemigos = [
    {
        "x": 100,
        "y": 100
    }
]

velocidad_enemigo = 2

# ==========================
# BALAS
# ==========================

balas = []

# ==========================
# TEMPORIZADORES
# ==========================

tiempo_spawn = 0
tiempo_disparo = 0

# ==========================
# SISTEMA
# ==========================

fuente = pygame.font.SysFont(None, 40)

game_over = False

ejecutando = True

# ==========================
# BUCLE PRINCIPAL
# ==========================

while ejecutando:

    # ----------------------
    # EVENTOS
    # ----------------------

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            ejecutando = False

    # ----------------------
    # MOVIMIENTO JUGADOR
    # ----------------------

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

    jugador_x = max(0, min(jugador_x, ANCHO - 50))
    jugador_y = max(0, min(jugador_y, ALTO - 50))

    # ----------------------
    # SPAWN ENEMIGOS
    # ----------------------

    if not game_over:

        tiempo_spawn += 1

        if tiempo_spawn >=25:

            tiempo_spawn = 0

            while True:

                x = random.randint(50, ANCHO - 50)
                y = random.randint(50, ALTO - 50)

                distancia = math.sqrt(
                        (x - jugador_x) ** 2 +
                        (y - jugador_y) ** 2
                    )

                if distancia > 300:
                    break

                enemigos.append(
                        {
                            "x": x,
                            "y": y
                        }
                    )

    # ----------------------
    # DISPARO AUTOMÁTICO
    # ----------------------

    if not game_over:

        tiempo_disparo += 1

        if tiempo_disparo >= 20 and len(enemigos) > 0:

            tiempo_disparo = 0

            if boss is not None:

                dx = boss["x"] - jugador_x
                dy = boss["y"] - jugador_y

            else:

                enemigo_cercano = min(

                enemigos,

                key=lambda e:

                (e["x"] - jugador_x) ** 2 +

                (e["y"] - jugador_y) ** 2

            )

            dx = enemigo_cercano["x"] - jugador_x
            dy = enemigo_cercano["y"] - jugador_y

            distancia = math.sqrt(dx**2 + dy**2)

            if distancia > 0:

                velocidad_bala = 8

                angulo = math.degrees(
                    math.atan2(-dy, dx)
                    )

                balas.append({
                "x": jugador_x + 48,
                "y": jugador_y + 48,
                "vx": (dx / distancia) * velocidad_bala,
                "vy": (dy / distancia) * velocidad_bala,
                "angulo": angulo
                            })

    # ----------------------
    # IA ENEMIGOS
    # ----------------------

    for enemigo in enemigos:

        dx = jugador_x - enemigo["x"]
        dy = jugador_y - enemigo["y"]

        distancia = math.sqrt(dx**2 + dy**2)

        if distancia > 0 and not game_over:

            enemigo["x"] += (
                dx / distancia
            ) * velocidad_enemigo

            enemigo["y"] += (
                dy / distancia
            ) * velocidad_enemigo
            # IA BOSS

            if boss is not None and not game_over:

                dx_boss = jugador_x - boss["x"]
                dy_boss = jugador_y - boss["y"]

                distancia_boss = math.sqrt(
                    dx_boss ** 2 + dy_boss ** 2
                )

                if distancia_boss > 0:

                    boss["x"] += (
                        dx_boss / distancia_boss
                    ) * 1.2

                    boss["y"] += (
                        dy_boss / distancia_boss
                    ) * 1.2

    # ----------------------
    # MOVIMIENTO BALAS
    # ----------------------

    for bala in balas:

        bala["x"] += bala["vx"]
        bala["y"] += bala["vy"]

    # ----------------------
    # COLISIÓN JUGADOR
    # ----------------------

    jugador_rect = pygame.Rect(
        jugador_x,
        jugador_y,
        50,
        50
    )

    for enemigo in enemigos:

        enemigo_rect = pygame.Rect(
            enemigo["x"],
            enemigo["y"],
            50,
            50
        )

        if jugador_rect.colliderect(enemigo_rect):

            vida -= 0.2

            if vida <= 0:

                vida = 0
                game_over = True

    # ----------------------
    # COLISIÓN BALAS
    # ----------------------

    balas_a_borrar = []
    enemigos_a_borrar = []

    for bala in balas:

        bala_rect = pygame.Rect(
    bala["x"] - 15,
    bala["y"] - 15,
    30,
    30
)

        for enemigo in enemigos:

            enemigo_rect = pygame.Rect(
                enemigo["x"],
                enemigo["y"],
                50,
                50
            )

            if bala_rect.colliderect(enemigo_rect):

                balas_a_borrar.append(bala)

                if enemigo not in enemigos_a_borrar:
                    enemigos_a_borrar.append(enemigo)

    for bala in balas_a_borrar:

        if bala in balas:
            balas.remove(bala)

    for enemigo in enemigos_a_borrar:

        if enemigo in enemigos:

            enemigos.remove(enemigo)

        kills += 1

        if kills == 25 and boss is None:

            boss = {
                "x": ANCHO // 2,
                "y": 50,
                "vida": 50
            }

            print("👑 BOSS INVOCADO")


        # Colisión bala-boss

            if boss is not None:
                    
                        boss_rect = pygame.Rect(
                            boss["x"],
                            boss["y"],
                            180,
                            180
                        )

            for bala in balas[:]:
                            if boss is None:
                                break

            bala_rect = pygame.Rect(
                                bala["x"] - 15,
                                bala["y"] - 15,
                                30,
                                30
                            )

            if bala_rect.colliderect(boss_rect):
                    
                                if bala in balas:
                                    balas.remove(bala)

                                boss["vida"] -= 1

                                print(f"Boss HP: {boss['vida']}")

            if boss["vida"] <= 0:

                                print("👑 BOSS DERROTADO")

                                kills += 10

                                boss = None

                                break

    # ----------------------
    # DIBUJADO
    # ----------------------

    pantalla.fill((35, 35, 45))
    for x in range(0, ANCHO, 64):
        pygame.draw.line(
        pantalla,
        (55, 55, 65),
        (x, 0),
        (x, ALTO)
    )

    for y in range(0, ALTO, 64):
        pygame.draw.line(
            pantalla,
            (55, 55, 65),
            (0, y),
            (ANCHO, y)
        )
        for _ in range(30):

            x = random.randint(0, ANCHO)
            y = random.randint(0, ALTO)

        pygame.draw.circle(
            pantalla,
            (70, 60, 60),
            (x, y),
            random.randint(2, 8)
        )

    # Jugador
    
    pantalla.blit(
        player_img,
        (jugador_x, jugador_y)
)

    if boss is not None:

        pantalla.blit(
            boss_img,
            (
                int(boss["x"]),
                int(boss["y"])
            )
        )

    # Enemigos
    pantalla.blit(
    enemy_img,
    (
        enemigo["x"],
        enemigo["y"]
    )
)
    
    # Balas
    for bala in balas:

        flecha_rotada = pygame.transform.rotate(
        arrow_img,
        bala["angulo"]
    )

        rect = flecha_rotada.get_rect(
            center=(
                int(bala["x"]),
                int(bala["y"])
                    )
                )

        pantalla.blit(
            flecha_rotada,
            rect
                )

    # HUD
    texto_vida = fuente.render(
        f"VIDA: {int(vida)}",
        True,
        BLANCO
    )

    pantalla.blit(texto_vida, (20, 20))

    texto_enemigos = fuente.render(
        f"ENEMIGOS: {len(enemigos)}",
        True,
        AMARILLO
    )

    pantalla.blit(texto_enemigos, (20, 60))

    if boss is not None:

        pygame.draw.rect(
        pantalla,
        (60, 60, 60),
        (250, 20, 500, 25)
    )

        pygame.draw.rect(
        pantalla,
        (255, 0, 0),
        (
            250,
            20,
            int((boss["vida"] / 50) * 500),
            25
        )
    )


    texto_kills = fuente.render(
        f"KILLS: {kills}",
        True,
        VERDE
    )

    pantalla.blit(texto_kills, (20, 100))

    # Game Over
    if game_over:

        texto_go = fuente.render(
            "GAME OVER",
            True,
            ROJO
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