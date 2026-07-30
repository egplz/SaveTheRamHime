import sys
import pygame
import random

# --------------------
# 초기화
# --------------------
pygame.init()

WIDTH = 1280
HEIGHT = 720
FPS = 60

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("충치 디펜스")

clock = pygame.time.Clock()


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

    enemy = {
        "rect": pygame.Rect(
            random.randint(0, WIDTH - size),
            -size,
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

    for enemy in enemies:
        enemy["rect"].y += enemy_speed

    # ----------------
    # 이벤트 처리
    # ----------------
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()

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
    pygame.draw.rect(screen, (0, 120, 255), player)

    # 플레이어 -> 마우스 선
    pygame.draw.line(
        screen,
        (255, 0, 0),
        player.center,
        mouse_pos,
        3
    )

    pygame.display.flip()

pygame.quit()
sys.exit()