import numpy as np
import pygame
from pygame import gfxdraw

from game.dots import Dot, Dots
from gui.constants import (
    COLOR_BLUE,
    COLOR_BORDER,
    COLOR_ORANGE,
    COLOR_SANDBOX,
    DOT_RADIUS,
    SANDBOX_SIZE, CELL_WIDTH, CELL_HEIGHT,
)


class Sandbox:
    def __init__(self, x: int, y: int) -> None:
        self.surface = pygame.Surface(SANDBOX_SIZE)
        self.rect = self.surface.get_rect(topleft=(x, y))

    def handle_event(self, event, dots: Dots) -> None:
        if event.type != pygame.MOUSEBUTTONDOWN or not self.rect.collidepoint(event.pos):
            return

        if event.button == pygame.BUTTON_LEFT:
            color = COLOR_ORANGE
        elif event.button == pygame.BUTTON_RIGHT:
            color = COLOR_BLUE
        else:
            return

        x, y = event.pos
        dots.add(Dot(x - self.rect.x, y - self.rect.y, color))

    def draw(self, screen: pygame.Surface, dots: Dots, prediction: np.ndarray) -> None:
        self.surface.fill(COLOR_SANDBOX)

        num_cols = SANDBOX_SIZE[0] // CELL_WIDTH
        for i, val in enumerate(prediction):
            p = float(val[0])
            color = tuple(int(blue * (1 - p) + orange * p) for blue, orange in zip(COLOR_BLUE, COLOR_ORANGE))
            row_idx = i // num_cols
            col_idx = i % num_cols
            x = col_idx * CELL_WIDTH
            y = row_idx * CELL_HEIGHT
            pygame.draw.rect(self.surface, color, [x, y, CELL_WIDTH, CELL_HEIGHT])

        for dot in dots.dots:
            gfxdraw.filled_circle(self.surface, dot.x, dot.y, DOT_RADIUS, dot.color)
            gfxdraw.aacircle(self.surface, dot.x, dot.y, DOT_RADIUS, COLOR_BORDER)
        screen.blit(self.surface, self.rect)