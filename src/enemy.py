import pygame

class Enemy:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 40, 40)
        self.alive = True

    def draw(self, screen):
        if self.alive:
            pygame.draw.rect(screen, (255, 0, 0), self.rect)