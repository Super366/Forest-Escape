import os
import random
import pygame
from player import Player
from game_platform import Platform
from enemy import Enemy
from item import Key
from door import Door

pygame.init()
pygame.mixer.init()  # Inicializa o sistema de som

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# ======================
# GLOBAL VARIABLES PRE-DEFINITION
# ======================
player = None
platforms = []
enemies = []
key = None
door = None
camera_y = 0

# Assets variables
background_img = None
chao_img = None
menu_bg_img = None
personagem_img = None
key_img = None
enemy_img = None

USANDO_FUNDO = False
USANDO_CHAO = False
USANDO_MENU_BG = False
USANDO_SPRITES = False

# ======================
# LOAD ASSETS
# ======================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.abspath(os.path.join(BASE_DIR, '..', 'assets'))

# Imagens de Cenário
try:
    background_img = pygame.image.load(os.path.join(ASSETS_DIR, 'background.png')).convert()
    background_img = pygame.transform.scale(background_img, (WIDTH, HEIGHT))
    USANDO_FUNDO = True
except pygame.error as e:
    print(f"Aviso: Background nao carregado: {e}")

try:
    chao_img = pygame.image.load(os.path.join(ASSETS_DIR, 'chao.png')).convert_alpha()
    chao_img = pygame.transform.scale(chao_img, (800, 40))
    USANDO_CHAO = True
except pygame.error as e:
    print(f"Aviso: Chao nao carregado: {e}")

try:
    menu_bg_img = pygame.image.load(os.path.join(ASSETS_DIR, 'menu.png')).convert()
    menu_bg_img = pygame.transform.scale(menu_bg_img, (WIDTH, HEIGHT))
    USANDO_MENU_BG = True
except pygame.error as e:
    print(f"Aviso: Menu background nao carregado: {e}")

# Sprites do Jogo
try:
    personagem_img = pygame.image.load(os.path.join(ASSETS_DIR, 'personagem.png')).convert_alpha()
    key_img = pygame.image.load(os.path.join(ASSETS_DIR, 'key.png')).convert_alpha()
    enemy_img = pygame.image.load(os.path.join(ASSETS_DIR, 'enemy.png')).convert_alpha()
    USANDO_SPRITES = True
except pygame.error as e:
    print(f"Aviso: Sprites do jogo nao carregados: {e}. Usando blocos coloridos.")


# Sons (Carregados usando o mixer.music para loops de fundo longos)
def tocar_musica_menu():
    try:
        pygame.mixer.music.load(os.path.join(ASSETS_DIR, 'menu.wav'))
        pygame.mixer.music.play(-1)  # -1 faz tocar em loop infinito
    except pygame.error as e:
        print(f"Aviso: Som do menu nao carregado: {e}")


def tocar_musica_gameplay():
    try:
        pygame.mixer.music.load(os.path.join(ASSETS_DIR, 'somgameplay.wav'))
        pygame.mixer.music.play(-1)
    except pygame.error as e:
        print(f"Aviso: Som da gameplay nao carregado: {e}")


# ======================
# GAME INITIALIZATION
# ======================
def reiniciar_jogo():
    global player, platforms, enemies, key, door, camera_y
    player = Player(WIDTH, HEIGHT)
    platforms = [Platform(0, 560, 800, 40)]
    enemies = []

    current_y = 400
    num_platforms = 8
    for _ in range(num_platforms):
        p_width = 200
        p_x = random.randint(50, WIDTH - p_width - 50)
        platforms.append(Platform(p_x, current_y, p_width, 20))
        enemies.append(Enemy(p_x + (p_width // 2) - 15, current_y - 40))
        current_y -= 200

    key_platform_index = random.randint(2, num_platforms - 1)
    key_p = platforms[key_platform_index]
    key = Key(key_p.rect.x + 30, key_p.rect.y - 40)

    last_p = platforms[-1]
    door = Door(last_p.rect.x + (200 // 2) - 20, last_p.rect.y - 50)
    camera_y = 0


reiniciar_jogo()

pygame.font.init()
fonte_titulo = pygame.font.SysFont(None, 64)
fonte_opcoes = pygame.font.SysFont(None, 36)

estado_do_jogo = "MENU"
tocar_musica_menu()  # Inicia o jogo tocando a música do menu


# ======================
# HELPER TO DRAW TEXT SCREENS
# ======================
def draw_text_screen(bg_img_to_use, fallback_color, title_text, title_color, opt1_text, opt1_color, opt2_text,
                     opt2_color):
    if bg_img_to_use is not None:
        screen.blit(bg_img_to_use, (0, 0))
    else:
        screen.fill(fallback_color)

    t_surf = fonte_titulo.render(title_text, True, title_color)
    o1_surf = fonte_opcoes.render(opt1_text, True, opt1_color)
    o2_surf = fonte_opcoes.render(opt2_text, True, opt2_color)

    screen.blit(t_surf, (WIDTH // 2 - t_surf.get_width() // 2, 150))
    screen.blit(o1_surf, (WIDTH // 2 - o1_surf.get_width() // 2, 300))
    screen.blit(o2_surf, (WIDTH // 2 - o2_surf.get_width() // 2, 380))


# ======================
# MAIN LOOP
# ======================
running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # ======================
    # STATE MACHINE
    # ======================
    if estado_do_jogo == "MENU":
        draw_text_screen(menu_bg_img if USANDO_MENU_BG else None, (200, 200, 200), "Forest Escape", (0, 0, 0),
                         "Pressione ESPAÇO para Jogar", (0, 0, 0), "Pressione ESC para Sair", (50, 50, 50))

        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_SPACE]:
            reiniciar_jogo()
            tocar_musica_gameplay()  # Troca o som para a música de gameplay
            estado_do_jogo = "JOGANDO"
        if teclas[pygame.K_ESCAPE]:
            running = False

    elif estado_do_jogo == "JOGANDO" and player is not None and key is not None and door is not None:
        camera_y = player.rect.y - 300
        player.handle_input(platforms)

        for inimigo in enemies:
            if inimigo.alive and player.rect.colliderect(inimigo.rect):
                if player.rect.bottom <= inimigo.rect.centery:
                    pass
                else:
                    pygame.mixer.music.stop()  # Para o som do jogo imediatamente
                    estado_do_jogo = "GAME_OVER"

        player.enemy_collision(enemies)

        if not key.collected and player.rect.colliderect(key.rect):
            key.collected = True

        if key.collected:
            door.open = True

        if door.open and player.rect.colliderect(door.rect):
            print("YOU WIN")
            running = False

        # RENDERING GAMEPLAY
        if USANDO_FUNDO and background_img is not None:
            bg_offset = -(camera_y % HEIGHT)
            screen.blit(background_img, (0, bg_offset))
            screen.blit(background_img, (0, bg_offset - HEIGHT))
            screen.blit(background_img, (0, bg_offset + HEIGHT))
        else:
            screen.fill((0, 0, 0))

        # Plataformas e Chão
        for indice, p in enumerate(platforms):
            if indice == 0 and USANDO_CHAO and chao_img is not None:
                screen.blit(chao_img, p.rect.move(0, -camera_y))
            else:
                pygame.draw.rect(screen, (150, 75, 0), p.rect.move(0, -camera_y))

        # Inimigos
        for inimigo in enemies:
            if inimigo.alive:
                if USANDO_SPRITES and enemy_img is not None:
                    scaled_enemy = pygame.transform.scale(enemy_img, (inimigo.rect.width, inimigo.rect.height))
                    screen.blit(scaled_enemy, inimigo.rect.move(0, -camera_y))
                else:
                    pygame.draw.rect(screen, (255, 0, 0), inimigo.rect.move(0, -camera_y))

        # Chave
        if not key.collected:
            if USANDO_SPRITES and key_img is not None:
                scaled_key = pygame.transform.scale(key_img, (key.rect.width, key.rect.height))
                screen.blit(scaled_key, key.rect.move(0, -camera_y))
            else:
                pygame.draw.rect(screen, (255, 255, 0), key.rect.move(0, -camera_y))

        # Porta
        color = (0, 200, 255) if door.open else (100, 100, 100)
        pygame.draw.rect(screen, color, door.rect.move(0, -camera_y))

        # Player
        if USANDO_SPRITES and personagem_img is not None:
            scaled_player = pygame.transform.scale(personagem_img, (player.rect.width, player.rect.height))
            screen.blit(scaled_player, player.rect.move(0, -camera_y))
        else:
            pygame.draw.rect(screen, (0, 255, 0), player.rect.move(0, -camera_y))

    elif estado_do_jogo == "GAME_OVER":
        draw_text_screen(None, (220, 220, 220), "GAME OVER", (255, 0, 0), "Pressione ESPAÇO para Tentar Novamente",
                         (0, 0, 0), "Pressione ESC para Sair", (50, 50, 50))

        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_SPACE]:
            reiniciar_jogo()
            tocar_musica_gameplay()
            estado_do_jogo = "JOGANDO"
        if teclas[pygame.K_ESCAPE]:
            running = False

    pygame.display.flip()

pygame.quit()