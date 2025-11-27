import pygame


class RechtShape(pygame.sprite.Sprite):
    """A simple rectangle shape

    Args:
        x (float): The x-coordinate of the top-left corner of the rectangle.
        y (float): The y-coordinate of the top-left corner of the rectangle.
        color (pygame.Color): The color of the rectangle.

    Attributes:
        width (int): The width of the rectangle.
        height (int): The height of the rectangle.
        image (pygame.Surface): The surface representing the rectangle.
        rect (pygame.Rect): The rectangle representing the position and size of the rectangle.
    """

    def __init__(self, x: float, y: float, color: pygame.Color):
        super().__init__()

        # default size (can be overridden by subclasses)
        self.width = 10
        self.height = 10

        # store color and create an image surface for easy drawing
        self.color = color
        self.image = pygame.Surface((self.width, self.height), flags=pygame.SRCALPHA)
        self.image.fill(self.color)

        # position as a vector so movement logic can update it
        self.position = pygame.Vector2(x, y)

        # rect used for collision and blitting; keep in sync with position
        self.rect = self.image.get_rect(topleft=(int(x), int(y)))

        # convenience property
        self.area = self.width * self.height

    def update(self, dt: float):
        """
        Updates the rectangle shape.

        Args:
            dt (float): The time elapsed since the last update.
        """
        # Keep rect in sync with the position vector. Subclasses that move
        # the shape should update `self.position` and this will ensure the
        # rect reflects that change for collisions/rendering.
        self.rect.topleft = (int(self.position.x), int(self.position.y))

    def draw(self, screen: pygame.Surface):
        """
        Draws the rectangle shape on the screen.

        Args:
            screen (pygame.Surface): The surface to draw the rectangle shape on.
        """
        # Blit the prepared image at the current rect position.
        screen.blit(self.image, self.rect)
