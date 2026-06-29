import pygame

class Platform:
    def __init__(self, x, y, height, width):
        self.rect = pygame.Rect(x, y, height, width)

    def draw(self, screen):
        pygame.draw.rect(screen, (150, 75, 0), self.rect)