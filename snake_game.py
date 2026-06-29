import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
GRID_SIZE = 20

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)

# Directions
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

class Snake:
    def __init__(self):
        self.body = [(SCREEN_WIDTH // 2 // GRID_SIZE, SCREEN_HEIGHT // 2 // GRID_SIZE)]
        self.direction = RIGHT
        self.grow_pending = False

    def move(self):
        head_x, head_y = self.body[0]
        dir_x, dir_y = self.direction
        new_head = (head_x + dir_x, head_y + dir_y)

        # Check wall collision
        if (new_head[0] < 0 or new_head[0] >= SCREEN_WIDTH // GRID_SIZE or
            new_head[1] < 0 or new_head[1] >= SCREEN_HEIGHT // GRID_SIZE):
            return False

        # Check self collision
        if new_head in self.body:
            return False

        self.body.insert(0, new_head)
        if not self.grow_pending:
            self.body.pop()
        else:
            self.grow_pending = False

        return True

    def grow(self):
        self.grow_pending = True

    def set_direction(self, new_direction):
        # Prevent reversing into itself
        if (new_direction[0] * -1, new_direction[1] * -1) != self.direction:
            self.direction = new_direction

    def draw(self, screen):
        for segment in self.body:
            x = segment[0] * GRID_SIZE
            y = segment[1] * GRID_SIZE
            pygame.draw.rect(screen, GREEN, (x, y, GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(screen, WHITE, (x, y, GRID_SIZE, GRID_SIZE), 1)

class Food:
    def __init__(self):
        self.position = self.generate_position()

    def generate_position(self):
        return (random.randint(0, SCREEN_WIDTH // GRID_SIZE - 1),
                random.randint(0, SCREEN_HEIGHT // GRID_SIZE - 1))

    def draw(self, screen):
        x = self.position[0] * GRID_SIZE
        y = self.position[1] * GRID_SIZE
        pygame.draw.rect(screen, RED, (x, y, GRID_SIZE, GRID_SIZE))
        pygame.draw.circle(screen, YELLOW, (x + GRID_SIZE // 2, y + GRID_SIZE // 2), GRID_SIZE // 3)

class SnakeGame:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Snake Game - Fasih's Python Project")
        self.clock = pygame.time.Clock()
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.font = pygame.font.Font(None, 36)
        self.running = True
        self.game_over = False

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.snake.set_direction(UP)
                elif event.key == pygame.K_DOWN:
                    self.snake.set_direction(DOWN)
                elif event.key == pygame.K_LEFT:
                    self.snake.set_direction(LEFT)
                elif event.key == pygame.K_RIGHT:
                    self.snake.set_direction(RIGHT)
                elif event.key == pygame.K_SPACE and self.game_over:
                    self.reset_game()
                elif event.key == pygame.K_ESCAPE:
                    self.running = False

    def update(self):
        if not self.game_over:
            if not self.snake.move():
                self.game_over = True
                return

            # Check food collision
            if self.snake.body[0] == self.food.position:
                self.snake.grow()
                self.food.position = self.food.generate_position()
                self.score += 10

    def draw(self):
        self.screen.fill(BLACK)

        self.snake.draw(self.screen)
        self.food.draw(self.screen)

        # Draw score
        score_text = self.font.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (10, 10))

        if self.game_over:
            game_over_text = self.font.render("GAME OVER!", True, RED)
            restart_text = pygame.font.Font(None, 24).render("Press SPACE to restart or ESC to quit", True, WHITE)
            
            text_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30))
            self.screen.blit(game_over_text, text_rect)
            
            restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 30))
            self.screen.blit(restart_text, restart_rect)

        pygame.display.flip()

    def reset_game(self):
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.game_over = False

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(10)  # 10 FPS for snake speed

        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = SnakeGame()
    game.run()
