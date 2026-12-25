import pygame

from game.dots import Dots
from gui.constants import METRICS_SIZE, WINDOW_SIZE
from gui.metrics import Metrics
from gui.sandbox import Sandbox


def main():
    pygame.init()
    try:
        pygame.display.set_caption("AI Playground")
        screen = pygame.display.set_mode(WINDOW_SIZE)
        clock = pygame.time.Clock()
        dots = Dots()
        metrics = Metrics()
        sandbox = Sandbox(METRICS_SIZE[0], 0)

        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    break
                metrics.handle_event(event, dots)
                sandbox.handle_event(event, dots)

            if not running:
                break

            metrics.draw(screen, dots)
            sandbox.draw(screen, dots)
            pygame.display.flip()
            clock.tick(60)
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
