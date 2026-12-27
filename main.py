import pygame
import numpy as np

from ai.model import NeuralNetwork, prepare_data, normalize
from game.dots import Dots
from gui.constants import METRICS_SIZE, WINDOW_SIZE, SANDBOX_SIZE, CELL_WIDTH, CELL_HEIGHT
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

        neural_network = NeuralNetwork()
        rows = int(SANDBOX_SIZE[0] / CELL_WIDTH)
        cols = int(SANDBOX_SIZE[1] / CELL_HEIGHT)
        cell_net = np.zeros((rows * cols, 2))
        for x in range(rows):
            for y in range(cols):
                cell_idx = y * rows + x
                cell_net[cell_idx, 0] = normalize((CELL_WIDTH // 2) + (CELL_WIDTH * x), SANDBOX_SIZE[0])
                cell_net[cell_idx, 1] = normalize((CELL_HEIGHT // 2) + (CELL_HEIGHT * y), SANDBOX_SIZE[1])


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

            if dots.len() > 0:
                x, y = prepare_data(dots, SANDBOX_SIZE[0], SANDBOX_SIZE[1])
                loss = neural_network.train_step(x, y)
            else:
                loss = None

            prediction = neural_network.predict_proba(cell_net)


            metrics.draw(screen, dots, loss)
            sandbox.draw(screen, dots, prediction)
            pygame.display.flip()
            clock.tick(60)
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
