import pygame


class Player:
    def __init__(self, width, height):
        self.rect = pygame.Rect(400, 510, 50, 50)

        self.screen_width = width
        self.screen_height = height

        self.speed = 5

        self.lives = 3
        self.alive = True

        # física
        self.vel_y = 0
        self.gravity = 0.5
        self.jump_power = -15
        self.on_ground = False

    def handle_input(self, platforms):
        keys = pygame.key.get_pressed()

        if not self.alive:
            return

        dx = 0

        if keys[pygame.K_a]:
            dx -= self.speed
        if keys[pygame.K_d]:
            dx += self.speed

        # pulo
        if keys[pygame.K_SPACE] and self.on_ground:
            self.vel_y = self.jump_power
            self.on_ground = False

        # aplica movimento horizontal
        self.rect.x += dx
        self.collide(platforms, "x")

        # gravidade
        self.vel_y += self.gravity
        self.rect.y += self.vel_y

        self.on_ground = False
        self.collide(platforms, "y")

        # bordas da tela (Laterais)
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > self.screen_width:
            self.rect.right = self.screen_width

        # OBSERVAÇÃO: A trava do rect.bottom foi removida daqui.
        # Agora quem segura o player na base do mundo é a plataforma do chão.

    def collide(self, platforms, direction):
        for p in platforms:
            if self.rect.colliderect(p.rect):

                if direction == "x":
                    if self.rect.centerx > p.rect.centerx:
                        self.rect.left = p.rect.right
                    else:
                        self.rect.right = p.rect.left

                if direction == "y":
                    if self.vel_y > 0:
                        self.rect.bottom = p.rect.top
                        self.on_ground = True
                        self.vel_y = 0
                    elif self.vel_y < 0:
                        self.rect.top = p.rect.bottom
                        self.vel_y = 0

    def draw(self, screen):
        pygame.draw.rect(screen, (0, 255, 0), self.rect)

    def enemy_collision(self, enemies):
        for e in enemies:
            if e.alive and self.rect.colliderect(e.rect):

                # caiu em cima do inimigo
                if self.vel_y > 0 and self.rect.bottom - self.vel_y <= e.rect.top:
                    e.alive = False
                    self.vel_y = self.jump_power
                else:
                    self.take_damage()

    def take_damage(self):
        self.lives -= 1
        print("Vida:", self.lives)

        if self.lives <= 0:
            self.alive = False
            print("GAME OVER")