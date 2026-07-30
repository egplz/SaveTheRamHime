import sys
import pygame
import random
from story import Story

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

game_state = "menu"   # menu, game

font = pygame.font.SysFont(None, 80)
small_font = pygame.font.SysFont(None, 40)

# --------------------
# 이미지 불러오기
# --------------------

attack_effect_image = pygame.image.load(
    "images/attack_effect1.png"
).convert_alpha()

hit_effect_image = pygame.image.load(
    "images/hit_effect.png"
).convert_alpha()

princess_image = pygame.image.load("images/ramhime1.png").convert_alpha()
cursor_image = pygame.image.load("images/star_red1.png").convert_alpha()

princess_image = pygame.transform.scale(
    princess_image,
    (100, 100)
)
princess_rect = princess_image.get_rect(center=(WIDTH // 2, HEIGHT // 2))

attack_effect_image = pygame.transform.scale(
    attack_effect_image,
    (70,70)
)

hit_effect_image = pygame.transform.scale(
    hit_effect_image,
    (40,40)
)

cursor_image = pygame.transform.scale(cursor_image, (70, 70))

effects = []

# --------------------
# 체력바
# --------------------

def draw_hp_bar(surface, x, y, width, height, hp, max_hp):
    
    pygame.draw.rect(
        surface,
        (255, 0, 0),
        (x, y, width, height)
    )

    current_width = width * (hp / max_hp)

    pygame.draw.rect(
        surface,
        (0, 255, 0),
        (x, y, current_width, height)
    )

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
        "hp": 3,
        "max_hp": 3,
        "attack_timer": 1
    }

    enemies.append(enemy)

# --------------------
# 사용 변수
# --------------------

attack_range = 70
attack_delay = 1.0

enemy_speed = 200
spawn_enemy()
spawn_timer = 0

princess_hp = 16
princess_max_hp = 16

# --------------------
# 튜토
# --------------------

dialogue = Story(
    [
        ("RAM 공주", "저기... 당신은 누구인가요?"),
        ("RAM 공주", "제 왕국이 위험에 빠졌어요."),
        ("RAM 공주", "마우스로 적을 공격해서 저를 지켜주세요!"),
        ("RAM 공주", "부탁드릴게요!")
    ]
)

# --------------------
# 게임 루프
# --------------------
running = True

while running:

    # --------------------
    # 기본 작동
    # --------------------

    screen.fill((230, 230, 230))
    dt = clock.tick(FPS) / 1000

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if game_state == "menu":

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    game_state = "tutorial"

        elif game_state == "tutorial":

            if event.type == pygame.MOUSEBUTTONDOWN:
                if dialogue.active:
                    dialogue.next()

                    if dialogue.active == False:
                        game_state = "game"
        
        elif game_state == "game":

            if event.type == pygame.MOUSEBUTTONDOWN:
                
                mouse_x, mouse_y = pygame.mouse.get_pos()

                effect_pos = (mouse_x - 35, mouse_y - 35)
                hit_pos = (mouse_x - 25, mouse_y - 25)

                effects.append({
                    "image": attack_effect_image,
                    "pos": effect_pos,
                    "timer": 0.15
                    })
                

                for enemy in enemies:
                    if enemy["rect"].collidepoint(hit_pos):

                        enemy["hp"] -= 1

                        hit_effect_pos = (
                            enemy["rect"].centerx - 20,
                            enemy["rect"].centery - 20
                        )

                        effects.append({
                            "image": hit_effect_image,
                            "pos": hit_effect_pos,
                            "timer": 0.1
                        })
                    
    # 화면 밖 못 나가게
    princess_rect.clamp_ip(screen.get_rect())

    # --------------------
    # 메뉴 화면
    # --------------------
    if game_state == "menu":

        title = font.render("CAVITY DEFENSE", True, (0,0,0))
        start = small_font.render("Press SPACE", True, (80,80,80))

        screen.blit(title, title.get_rect(center=(WIDTH//2, HEIGHT//2-50)))
        screen.blit(start, start.get_rect(center=(WIDTH//2, HEIGHT//2+40)))
    # --------------------
    # 튜토 화면
    # --------------------
    elif game_state == "tutorial":

        dialogue.draw(screen)

    # --------------------
    # 인게임 화면
    # --------------------
    else:
        
        enemies = [enemy for enemy in enemies if enemy["hp"] > 0]

        for enemy in enemies:
            dx = princess_rect.centerx - enemy["rect"].centerx
            dy = princess_rect.centery - enemy["rect"].centery
        
            distance = (dx*dx + dy*dy) ** 0.5
            enemy["attack_timer"] -= dt

            if distance > attack_range:
                enemy["rect"].x += enemy_speed * dx / distance * dt
                enemy["rect"].y += enemy_speed * dy / distance * dt
            
            else:

                if enemy["attack_timer"] <= 0:
                    princess_hp -= 1
                    enemy["attack_timer"] = attack_delay

            pygame.draw.rect(screen, (255,0,0), enemy["rect"])
            draw_hp_bar(
                screen,
                enemy["rect"].x,
                enemy["rect"].y - 10,
                50,
                5,
                enemy["hp"],
                enemy["max_hp"]
            )

        spawn_timer += dt
        
        if spawn_timer >= 1:
            spawn_enemy()
            spawn_timer = 0

        for effect in effects:
            effect["timer"] -= dt
            screen.blit(effect["image"], effect["pos"])

        effects = [effect for effect in effects if effect["timer"] > 0]

        draw_hp_bar(
        screen,
            300,
            50,
            200,
            20,
            princess_hp,
            princess_max_hp
        )
        if princess_hp == 0:
            pygame.quit()
            sys.exit()
        
        screen.blit(princess_image, princess_rect)
        mouse_x, mouse_y = pygame.mouse.get_pos()
        screen.blit(cursor_image, (mouse_x, mouse_y))
    pygame.display.flip()

pygame.quit()
sys.exit()