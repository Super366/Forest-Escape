import pygame

class Door:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 50, 70)
        self.open = False

    def draw(self, screen):
        color = (0, 200, 255) if self.open else (100, 100, 100)
        pygame.draw.rect(screen, color, self.rect)