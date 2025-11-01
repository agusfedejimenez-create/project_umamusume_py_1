import pygame, sys

pygame.init()
WIDTH, HEIGHT = 1280, 720
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("PROYECTO UMAMUSUME")

font = pygame.font.SysFont("arial", 36)
clock = pygame.time.Clock()

def draw_text(text, pos):
    label = font.render(text, True, (255, 255, 255))
    screen.blit(label, pos)

state = "menu"
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.fill((0, 0, 0))
    if state == "menu":
        draw_text("Presiona ESPACIO para comenzar", (350, 350))
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            state = "loading"
    elif state == "loading":
        draw_text("Cargando...", (550, 350))
        pygame.time.wait(2000)
        state = "seleccion"
    elif state == "seleccion":
        draw_text("Selecciona tu caballo (demo)", (400, 350))

    pygame.display.flip()
    clock.tick(60)
