import logging
import random
from typing import List

import pygame

from constants import COLOR_BLACK, GAME_TITLE, SCREEN_HEIGHT, SCREEN_WIDTH
from food import Food
from snake import Snake

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


def spawn_food(grid: int = 10, size: int = 10, value: int = 1) -> Food:
    """
        Create a Food instance aligned to the given grid.

        Args:
            grid: snapping grid in pixels (align spawn to avoid half pixels)
            size: size of the food (square side length)
            value: how much the snake grows when eating this food

    pygame.init()
    pygame.display.set_caption(GAME_TITLE)
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
        Returns:
            Food: new Food object at random location inside the screen
    """
    x = random.randrange(0, SCREEN_WIDTH // grid) * grid
    y = random.randrange(0, SCREEN_HEIGHT // grid) * grid
    return (
        Food(x, y, size, size) if hasattr(Food, "__init__") else Food(x, y, size, value)
    )


def main():
    pygame.init()
    pygame.display.set_caption(GAME_TITLE)
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    # Game state
    running = True
    snake = Snake(100, 50)

    foods: List[Food] = []

    initial_food = 12
    grid = 10
    food_size = 10
    for _ in range(initial_food):
        foods.append(spawn_food(grid=grid, size=food_size))

    # Timed spawning configuration
    spawn_interval = 3.0  # seconds between spawns
    spawn_timer = 0.0

    # Optionally, increase spawn rate over time
    min_spawn_interval = 0.5
    spawn_decay = (
        0.0  # seconds removed from interval per spawn; set >0 to speed up spawning
    )

    logger.info("Starting game loop")

    while running:
        dt = clock.tick(60) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        spawn_timer += dt
        if spawn_timer >= spawn_interval:
            foods.append(spawn_food(grid=grid, size=food_size))
            spawn_timer = 0.0
            # Optionally decay the interval to increase spawn frequency (bounded)
            if spawn_decay > 0 and spawn_interval > min_spawn_interval:
                spawn_interval = max(min_spawn_interval, spawn_interval - spawn_decay)

        # Update objects
        snake.update(dt)
        for f in foods:
            f.update(dt)

        snake_rect = pygame.Rect(
            int(snake.position.x), int(snake.position.y), snake.width, snake.height
        )

        for food in foods[:]:
            food_rect = pygame.Rect(
                int(food.position.x), int(food.position.y), food.width, food.height
            )
            if snake_rect.colliderect(food_rect):
                # Grow the snake by the food's value and remove the food
                try:
                    snake.eat(food)
                except Exception:
                    # If snake.eat expects some other signature, just increment length if available
                    if hasattr(snake, "length"):
                        try:
                            snake.length += getattr(food, "value", 1)
                        except Exception:
                            pass
                foods.remove(food)

        # fill the screen with a color to wipe away anything from last frame
        screen.fill(COLOR_BLACK)

        for food in foods:
            food.draw(screen)

        snake.draw(screen)

        # flip() the display to put your work on screen
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
