# This game code is generated completely using ChatGPT

import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Game Constants
WIDTH, HEIGHT = 400, 600
FPS = 60
GRAVITY = 0.5
FLAP_STRENGTH = -10
PIPE_WIDTH = 70
PIPE_GAP = 150
PIPE_SPEED = 3

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 155, 255)
GREEN = (0, 200, 0)
RED = (255, 0, 0)

# Setup window
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 40)

# Bird
class Bird:
    def __init__(self):
        self.x = 100
        self.y = HEIGHT // 2
        self.velocity = 0
        self.radius = 20

    def flap(self):
        self.velocity = FLAP_STRENGTH

    def move(self):
        self.velocity += GRAVITY
        self.y += self.velocity

    def draw(self, surface):
        pygame.draw.circle(surface, RED, (int(self.x), int(self.y)), self.radius)

    def get_rect(self):
        return pygame.Rect(self.x - self.radius, self.y - self.radius, self.radius*2, self.radius*2)

# Pipe
class Pipe:
    def __init__(self):
        self.x = WIDTH
        self.height = random.randint(50, HEIGHT - PIPE_GAP - 50)
        self.passed = False

    def move(self):
        self.x -= PIPE_SPEED

    def draw(self, surface):
        top_rect = pygame.Rect(self.x, 0, PIPE_WIDTH, self.height)
        bottom_rect = pygame.Rect(self.x, self.height + PIPE_GAP, PIPE_WIDTH, HEIGHT - (self.height + PIPE_GAP))
        pygame.draw.rect(surface, GREEN, top_rect)
        pygame.draw.rect(surface, GREEN, bottom_rect)

    def collide(self, bird):
        bird_rect = bird.get_rect()
        top_rect = pygame.Rect(self.x, 0, PIPE_WIDTH, self.height)
        bottom_rect = pygame.Rect(self.x, self.height + PIPE_GAP, PIPE_WIDTH, HEIGHT - (self.height + PIPE_GAP))
        return bird_rect.colliderect(top_rect) or bird_rect.colliderect(bottom_rect)

# Game function
def draw_window(surface, bird, pipes, score):
    surface.fill(BLUE)
    for pipe in pipes:
        pipe.draw(surface)
    bird.draw(surface)
    score_text = font.render(f"Score: {score}", True, WHITE)
    surface.blit(score_text, (10, 10))
    pygame.display.update()

def main():
    bird = Bird()
    pipes = [Pipe()]
    score = 0
    run = True

    while run:
        clock.tick(FPS)
        bird.move()

        # Events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                bird.flap()

        # Move pipes
        for pipe in pipes:
            pipe.move()
            if pipe.collide(bird):
                run = False
            if not pipe.passed and pipe.x + PIPE_WIDTH < bird.x:
                pipe.passed = True
                score += 1
            if pipe.x + PIPE_WIDTH < 0:
                pipes.remove(pipe)

        # Add new pipes
        if pipes[-1].x < WIDTH - 200:
            pipes.append(Pipe())

        # Check ground or ceiling collision
        if bird.y - bird.radius < 0 or bird.y + bird.radius > HEIGHT:
            run = False

        draw_window(screen, bird, pipes, score)

    # Game Over
    game_over_text = font.render("Game Over!", True, WHITE)
    screen.blit(game_over_text, (WIDTH // 2 - 80, HEIGHT // 2 - 20))
    pygame.display.update()
    pygame.time.wait(2000)
    main()

# Start Game
if __name__ == "__main__":
    main()
