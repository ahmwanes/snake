import pygame

from constants import COLOR_WHITE
from rechtShape import RechtShape


class Snake(RechtShape):
    """Snake class

    Args:
        x (float): The x-coordinate of the snake's position.
        y (float): The y-coordinate of the snake's position.

    Attributes:
        length (int): The length of the snake.

    Methods:
        draw(screen): Draws the snake on the screen.
        update(dt): Updates the snake's position based on user input.
    """

    def __init__(self, x: float, y: float):
        super().__init__(x, y, COLOR_WHITE)

        self.speed = 15
        self.length = 1

    def draw(self, screen: pygame.Surface):
        """Draws the snake on the screen.

        Uses the cached `image` Surface so size changes are visible.
        """
        # ensure the image matches current size; recreate if necessary
        if (
            not hasattr(self, "image")
            or self.image.get_width() != self.width
            or self.image.get_height() != self.height
        ):
            self.image = pygame.Surface(
                (self.width, self.height), flags=pygame.SRCALPHA
            )
            self.image.fill(COLOR_WHITE)
            self.rect = self.image.get_rect(
                topleft=(int(self.position.x), int(self.position.y))
            )

        # update fill in case color changed
        self.image.fill(COLOR_WHITE)

        # Blit the image at the current rect position (rect kept in sync in update)
        screen.blit(self.image, self.rect)

    def update(self, dt: float):
        """Updates the snake's position based on user input.

        Args:
            dt (float): The time elapsed since the last update.
        """
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.position.y -= 300 * dt
        if keys[pygame.K_s]:
            self.position.y += 300 * dt
        if keys[pygame.K_a]:
            self.position.x -= 300 * dt
        if keys[pygame.K_d]:
            self.position.x += 300 * dt

        # Ensure the underlying rect is kept in sync with the position vector
        # (RechtShape.update performs this; call it so `rect` is correct for collisions/rendering)
        try:
            super().update(dt)
        except Exception:
            # if for any reason the parent update isn't available, keep rect manually in sync
            if hasattr(self, "rect"):
                self.rect.topleft = (int(self.position.x), int(self.position.y))

    def eat(self, food):
        """Increases the snake's length when it eats food and grows its visual size.

        Args:
            food (Food): The food object that the snake has eaten.
        """
        amount = getattr(food, "value", 1)
        # logical length
        self.length += amount

        # Visual growth: grow rectangle size by a fixed pixel amount per value unit.
        # This is a simple approach (increases width); for segmented snake you would
        # instead append body segments and draw them individually.
        grow_px = amount * 10
        self.width += grow_px

        # recreate image and rect to match new size and keep position consistent
        self.image = pygame.Surface((self.width, self.height), flags=pygame.SRCALPHA)
        self.image.fill(COLOR_WHITE)
        self.rect = self.image.get_rect(
            topleft=(int(self.position.x), int(self.position.y))
        )
