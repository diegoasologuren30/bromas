import pygame
import random
import sys

pygame.init()

# Configuración
ANCHO = 800
ALTO = 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Atrapa el Cuadrado 😏")

fuente = pygame.font.SysFont(None, 40)

# Cuadrado
tam = 80
x = random.randint(0, ANCHO - tam)
y = random.randint(0, ALTO - tam)

puntos = 0
reloj = pygame.time.Clock()

def mover_cuadrado():
    global x, y
    x = random.randint(0, ANCHO - tam)
    y = random.randint(0, ALTO - tam)

corriendo = True
while corriendo:
    pantalla.fill((30, 30, 30))

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False

        if evento.type == pygame.MOUSEMOTION:
            mx, my = pygame.mouse.get_pos()
            if x-50 < mx < x+tam+50 and y-50 < my < y+tam+50:
                mover_cuadrado()

        if evento.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()
            if x < mx < x+tam and y < my < y+tam:
                puntos += 1
                mover_cuadrado()

                # TROLAZO: nunca ganas
                if puntos >= 5:
                    puntos = 0

    pygame.draw.rect(pantalla, (0, 255, 0), (x, y, tam, tam))

    texto = fuente.render(f"Puntos: {puntos} / 5", True, (255, 255, 255))
    pantalla.blit(texto, (20, 20))

    pygame.display.flip()
    reloj.tick(60)

pygame.quit()
sys.exit()

