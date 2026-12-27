import pygame

from game.dots import Dots
from gui.button import Button
from gui.constants import COLOR_BLUE, COLOR_METRICS, COLOR_ORANGE, METRICS_SIZE


class Metrics:
    def __init__(self) -> None:
        self.surface = pygame.Surface(METRICS_SIZE)
        self.font = pygame.font.SysFont("Arial", 24)
        self.clear_button = Button(20, METRICS_SIZE[1] - 50, 100, 30, "Clear", "#424242", "#383838")
        self.undo_button = Button(140, METRICS_SIZE[1] - 50, 100, 30, "Undo", "#424242", "#383838")

    def handle_event(self, event, dots: Dots) -> None:
        if self.clear_button.is_clicked(event):
            dots.clear()
        if self.undo_button.is_clicked(event):
            dots.pop()

    def draw_text(self, text: str, x: int, y: int) -> None:
        text_surface = self.font.render(text, True, (255, 255, 255))
        self.surface.blit(text_surface, (x, y))

    def draw(self, screen: pygame.Surface, dots: Dots, loss: float | None) -> None:
        self.surface.fill(COLOR_METRICS)
        self.draw_text("AI Playground", METRICS_SIZE[0] // 2 - 80, 20)
        self.draw_text(f"Dots: {dots.len()}", 20, 50)
        self.draw_text(f"Orange Dots: {dots.count_by_color(COLOR_ORANGE)}", 20, 80)
        self.draw_text(f"Blue Dots: {dots.count_by_color(COLOR_BLUE)}", 20, 110)

        self.draw_text(f"Loss: {f'{loss:.4f}' if loss is not None else 'None'}", 20, 150)

        self.clear_button.draw(self.surface)
        self.undo_button.draw(self.surface)
        screen.blit(self.surface, (0, 0))
