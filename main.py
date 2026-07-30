import sys
import pygame
import random

# --------------------
# 초기화
# --------------------
pygame.init()

WIDTH = 800
HEIGHT = 800
FPS = 60

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("RAM 공주를 구해라!")

clock = pygame.time.Clock()

pygame.mouse.set_visible(False)

# --------------------
# 이미지 불러오기
# --------------------
hit_effect_image = pygame.image.load("images/hit_effect.png").convert_alpha()
princess_image = pygame.image.load("images/ramhime1.png").convert_alpha()
cursor_image = pygame.image.load("images/star_red1.png").convert_alpha()

princess_image = pygame.transform.scale(
    princess_image,
    (100, 100)
)

hit_effect_image = pygame.transform.scale(
    hit_effect_image,
    (50, 50)
)

cursor_image = pygame.transform.scale(cursor_image, (70, 70))

effects = []
# --------------------
# 플레이어
# --------------------
player_size = 50

player = pygame.Rect(
    WIDTH // 2 - player_size // 2,
    HEIGHT // 2 - player_size // 2,
    player_size,
    player_size
)

player_speed = 6

# --------------------
# 적 몹 
# --------------------

enemies = []

def spawn_enemy():
    size = 50

    side = random.randint(0,3)
            
    if side == 0:      # 위
        x = random.randint(0, WIDTH)
        y = -size

    elif side == 1:    # 아래
        x = random.randint(0, WIDTH)
        y = HEIGHT

    elif side == 2:    # 왼쪽
        x = -size
        y = random.randint(0, HEIGHT)
            
    else:              # 오른쪽
        x = WIDTH
        y = random.randint(0, HEIGHT)

    enemy = {
        "rect": pygame.Rect(
            x,
            y,
            size,
            size
        ),
        "hp": 3
    }

    enemies.append(enemy)

enemy_speed = 3

spawn_enemy()

# --------------------
# 게임 루프
# --------------------
running = True

while running:

    dt = clock.tick(FPS) / 1000

    for effect in effects:
        effect["timer"] -= dt

    effects = [effect for effect in effects if effect["timer"] > 0]

    for enemy in enemies:
        dx = player.centerx - enemy["rect"].centerx
        dy = player.centery - enemy["rect"].centery

        distance = (dx*dx + dy*dy) ** 0.5

        enemy["rect"].x += enemy_speed * dx / distance
        enemy["rect"].y += enemy_speed * dy / distance

    # ----------------
    # 이벤트 처리
    # ----------------
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            effects.append({
                "image": hit_effect_image,
                "pos": mouse_pos,
                "timer": 0.2      # 0.2초 동안 표시
            })

            for enemy in enemies:
                if enemy["rect"].collidepoint(mouse_pos):
                    enemy["hp"] -= 1
                    print(enemy["hp"])
                    enemies = [enemy for enemy in enemies if enemy["hp"] > 0]

    # ----------------
    # 입력 처리
    # ----------------
    keys = pygame.key.get_pressed()

    if keys[pygame.K_w]:
        player.y -= player_speed

    if keys[pygame.K_s]:
        player.y += player_speed

    if keys[pygame.K_a]:
        player.x -= player_speed

    if keys[pygame.K_d]:
        player.x += player_speed

    # 화면 밖 못 나가게
    player.clamp_ip(screen.get_rect())

    # 마우스 좌표
    mouse_pos = pygame.mouse.get_pos()

    # ----------------
    # 그리기
    # ----------------
    screen.fill((230, 230, 230))

    for enemy in enemies:
        pygame.draw.rect(screen, (255, 0, 0), enemy["rect"])

    # 플레이어
    screen.blit(princess_image, player)

    for effect in effects:
        rect = effect["image"].get_rect(center=effect["pos"])
        screen.blit(effect["image"], rect)
    
    mouse_pos = pygame.mouse.get_pos()
    screen.blit(cursor_image, mouse_pos)
    pygame.display.flip()

pygame.quit()
sys.exit()