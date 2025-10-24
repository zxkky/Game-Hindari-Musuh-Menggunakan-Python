import pygame
import sys
import random

# =============== INISIALISASI ===============
pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Hindari Tikus - Level Up Edition")

# WARNA
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
GRAY = (200, 200, 200)
GREEN = (0, 255, 0)

# FONT
font_big = pygame.font.Font(None, 74)
font_small = pygame.font.Font(None, 36)

# SUARA (opsional)
try:
    hit_sound = pygame.mixer.Sound("hit.wav")
    click_sound = pygame.mixer.Sound("click.wav")
    levelup_sound = pygame.mixer.Sound("levelup.wav")
except:
    hit_sound = click_sound = levelup_sound = None

# GAMBAR (pastikan file-nya ada)
background_img = pygame.image.load("background.png").convert()
player_img = pygame.image.load("player.png").convert_alpha()
enemy_img = pygame.image.load("enemy.png").convert_alpha()

# Ukuran sprite
player_img = pygame.transform.scale(player_img, (60, 60))
enemy_img = pygame.transform.scale(enemy_img, (50, 50))

# LATAR BERGERAK
# bg_y1 = 0
# bg_y2 = -HEIGHT
# bg_speed = 2

# def draw_background():
#     # global bg_y1, bg_y2
#     # bg_y1 += bg_speed
#     # bg_y2 += bg_speed

#     if bg_y1 >= HEIGHT:
#         bg_y1 = -HEIGHT
#     if bg_y2 >= HEIGHT:
#         bg_y2 = -HEIGHT

#     screen.blit(background_img, (0, bg_y1))
#     screen.blit(background_img, (0, bg_y2))

# PEMAIN
player_rect = player_img.get_rect(center=(WIDTH // 2, HEIGHT - 80))
player_speed = 7

# MUSUH
enemy_size = 50
enemy_speed = 6
num_enemies = 5

def create_enemies():
    enemies = []
    for _ in range(num_enemies):
        rect = enemy_img.get_rect(
            topleft=(random.randint(0, WIDTH - enemy_size),
                     random.randint(-600, 0))
        )
        enemies.append(rect)
    return enemies

# STATUS GAME
clock = pygame.time.Clock()
menu = True
game_over = False
score = 0
level = 1
show_level_up = 0
enemies = create_enemies()

def reset_game():
    global player_rect, enemies, score, level, enemy_speed, game_over
    player_rect = player_img.get_rect(center=(WIDTH // 2, HEIGHT - 80))
    enemies = create_enemies()
    score = 0
    level = 1
    enemy_speed = 6
    game_over = False

# DRAW TEXT
def draw_text(text, font, color, x, y, center=True):
    render = font.render(text, True, color)
    rect = render.get_rect(center=(x, y)) if center else render.get_rect(topleft=(x, y))
    screen.blit(render, rect)

# =============== LOOP UTAMA ===============
running = True
while running:
    screen.fill((0, 0, 0))
    # draw_background()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # =============== MENU UTAMA ===============
    if menu:
        draw_text("HINDARI HALANGAN", font_big, WHITE, WIDTH // 2, HEIGHT // 2 - 100)
        draw_text("Tekan ENTER untuk Mulai", font_small, YELLOW, WIDTH // 2, HEIGHT // 2 + 20)
        pygame.display.update()

        keys = pygame.key.get_pressed()
        if keys[pygame.K_RETURN]:
            if click_sound:
                click_sound.play()
            menu = False
            reset_game()
        continue

    # =============== GAME BERJALAN ===============
    if not game_over:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player_rect.left > 0:
            player_rect.x -= player_speed
        if keys[pygame.K_RIGHT] and player_rect.right < WIDTH:
            player_rect.x += player_speed
        if keys[pygame.K_UP] and player_rect.top > 0:
            player_rect.y -= player_speed
        if keys[pygame.K_DOWN] and player_rect.bottom < HEIGHT:
            player_rect.y += player_speed

        # GERAK MUSUH
        for enemy in enemies:
            enemy.y += enemy_speed
            if enemy.y > HEIGHT:
                enemy.y = random.randint(-200, -50)
                enemy.x = random.randint(0, WIDTH - enemy_size)
                score += 1

        # LEVEL UP
        if score > 0 and score % 10 == 0:
            level += 1
            enemy_speed += 1
            show_level_up = 60
            if levelup_sound:
                levelup_sound.play()
            score += 1  # biar ga double trigger

        # GAMBAR SEMUA OBJEK
        screen.blit(player_img, player_rect)
        for enemy in enemies:
            screen.blit(enemy_img, enemy)

        # TAMPILKAN SKOR DAN LEVEL
        draw_text(f"Skor: {score}", font_small, WHITE, 10, 10, center=False)
        draw_text(f"Level: {level}", font_small, YELLOW, WIDTH - 150, 10, center=False)

        # “LEVEL UP!”
        if show_level_up > 0:
            draw_text("LEVEL UP!", font_big, GREEN, WIDTH // 2, HEIGHT // 2)
            show_level_up -= 1

        # TABRAKAN
        for enemy in enemies:
            if player_rect.colliderect(enemy):
                game_over = True
                if hit_sound:
                    hit_sound.play()
                break

    # =============== GAME OVER ===============
    else:
        draw_text("GAME OVER", font_big, WHITE, WIDTH // 2, HEIGHT // 2 - 50)
        draw_text(f"Skor Akhir: {score}", font_small, YELLOW, WIDTH // 2, HEIGHT // 2 + 20)
        draw_text("Tekan R untuk Restart", font_small, GRAY, WIDTH // 2, HEIGHT // 2 + 80)
        draw_text("Tekan ESC untuk Keluar", font_small, GRAY, WIDTH // 2, HEIGHT // 2 + 120)

        keys = pygame.key.get_pressed()
        if keys[pygame.K_r]:
            if click_sound:
                click_sound.play()
            reset_game()
        elif keys[pygame.K_ESCAPE]:
            running = False

    pygame.display.flip()
    clock.tick(60)
