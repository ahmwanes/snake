import pygame

from constants import COLOR_RED
from rechtShape import RechtShape


class Food(RechtShape):
    def __init__(self, x, y, size: int = 10, value: int = 1):
        """
        Create a Food rectangle.

        Args:
            x (int): x position
            y (int): y position
            size (int, optional): width and height in pixels (square). Defaults to 10.
            value (int, optional): how much the snake grows when eating this food. Defaults to 1.
        """
        super().__init__(x, y, COLOR_RED)
        # override default size from RechtShape
        self.width = size
        self.height = size
        # how much length the snake gains when eating this food
        self.value = value

    def draw(self, screen: pygame.Surface):
        pygame.draw.rect(
            screen,
            COLOR_RED,
            pygame.Rect(self.position.x, self.position.y, self.width, self.height),
        )

    def update(self, dt: float):
        # Food is static for now; keep method for future behavior (e.g. animation)
        pass
