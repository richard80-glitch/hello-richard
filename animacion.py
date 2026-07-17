import sys
import pygame


def main() -> None:
    """Animación sencilla de un círculo rebotando en la ventana."""
    # Inicializar Pygame
    pygame.init()

    # Dimensiones de la ventana
    WIDTH, HEIGHT = 600, 400
    window = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Animación sencilla")

    # Propiedades del círculo
    x, y = 100, 100
    radius = 20
    speed_x, speed_y = 3, 3

    clock = pygame.time.Clock()

    # Bucle principal
    running = True
    while running:
        # Gestión de eventos
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Mover el círculo
        x += speed_x
        y += speed_y

        # Rebotar en las paredes
        if x - radius <= 0 or x + radius >= WIDTH:
            speed_x *= -1
        if y - radius <= 0 or y + radius >= HEIGHT:
            speed_y *= -1

        # Dibujar
        window.fill((0, 0, 0))  # Fondo negro
        pygame.draw.circle(window, (255, 0, 0), (x, y), radius)  # Círculo rojo
        pygame.display.flip()

        # Limitar a 60 FPS
        clock.tick(60)

    # Salir limpiamente
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
