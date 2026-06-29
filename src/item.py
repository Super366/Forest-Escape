import pygame

class Key:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 30, 30)
        self.collected = False

    def draw(self, screen):
        if not self.collected:
            pygame.draw.rect(screen, (255, 255, 0), self.rect)