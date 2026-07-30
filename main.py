import sys
import pygame
import random
import os
from story import Story
from fonts import get_font, get_bold_font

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

font = get_bold_font(60)
small_font = get_font(20)

# --------------------
# 이미지 불러오기
# --------------------

BASE_DIR = os.path.dirname(__file__)


computer_lord_image = pygame.image.load(
    os.path.join(BASE_DIR, "images", "computerlord.png")
).convert_alpha()


attack_effect_image = pygame.image.load(
    os.path.join(BASE_DIR, "images", "attack_effect1.png")
).convert_alpha()


hit_effect_image = pygame.image.load(
    os.path.join(BASE_DIR, "images", "hit_effect.png")
).convert_alpha()


princess_original = pygame.image.load(
    os.path.join(BASE_DIR, "images", "ramhime1.png")
).convert_alpha()


princess_original = pygame.transform.scale(
    princess_original,
    (100, 100)
)

princess_original_rect = princess_original.get_rect(
    center=(WIDTH // 2, HEIGHT // 2)
)


cursor_image = pygame.image.load(
    os.path.join(BASE_DIR, "images", "star_red1.png")
).convert_alpha()


princess_image = pygame.transform.scale(
    princess_original,
    (500, 500)
)


princess_image = pygame.transform.flip(
    princess_image,
    True,
    False
)


princess_rect = princess_image.get_rect(
    center=(200, 400)
)


attack_effect_image = pygame.transform.scale(
    attack_effect_image,
    (70, 70)
)


hit_effect_image = pygame.transform.scale(
    hit_effect_image,
    (40, 40)
)


cursor_image = pygame.transform.scale(
    cursor_image,
    (70, 70)
)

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

    enemy_names = [
            "Discord 화면공유",
            "Chrome 탭 37개",
            "4K 영상 재생",
            "Blender 렌더링",
            "Windows Update",
            "AI 모델 학습",
        ]

    enemy = {
        "rect": pygame.Rect(
            x,
            y,
            size,
            size
        ),
        "name": random.choice(enemy_names),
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
kill_count = 0
kill_goal = 30

# --------------------
# 대사
# --------------------

dialogue = Story(
    [
        ("RAM 공주", "당신은... 빛의 용사?",princess_image,),
        ("CP 마왕", "뭐야 이 변태 같은 놈은. 가소롭군."),
        ("RAM 공주", "저 사악한 마왕이 저를 데려가려고 해요!",princess_image,),
        ("RAM 공주", "마우스로 적을 공격해서 저를 지켜주세요!",princess_image,),
        ("RAM 공주", "부탁드릴게요!",princess_image,)
    ]
)

ending = Story(
    [
        ("CP 마왕", "젠장.. 내 부하들을 모두 해치우다니..."),
        ("CP 마왕", "ㅇ..오 오지마라! 그딴 팬티를 입고 다가오지 말란 말이다!!"),
        ("CP 마왕", "끄아아악!!"),
        ("RAM 공주", "감사합니다 용사님!"),
        ("RAM 공주", "덕분에 이 지긋지긋한 mainboard에서 해방될 수 있었어요"),
        ("RAM 공주", "앞으로 부탁드릴게요!"),
        ("Happyday0923", "그렇게 RAM 공주와 빛의 용사는 오래오래 행복하게 살았답니다~")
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
                    dialogue.start()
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
        else: #ending

            if event.type == pygame.MOUSEBUTTONDOWN:
                if ending.active:
            
                    ending.next()
            
                    if ending.active == False:
                        print("")
                        #대충 엔딩화면
                    
    # 화면 밖 못 나가게
    princess_rect.clamp_ip(screen.get_rect())

    # --------------------
    # 메뉴 화면
    # --------------------
    if game_state == "menu":

        title = font.render("Save The Ram Hime!", True, (0,0,0))
        start = small_font.render("Press SPACE", True, (80,80,80))

        screen.blit(title, title.get_rect(center=(WIDTH//2, HEIGHT//2-50)))
        screen.blit(start, start.get_rect(center=(WIDTH//2, HEIGHT//2+40)))
    # --------------------
    # 튜토 화면
    # --------------------
    elif game_state == "tutorial":

        screen.blit(
            princess_image,
            princess_rect
        )

        dialogue.draw(screen)

    # --------------------
    # 인게임 화면
    # --------------------
    elif game_state == "ending":

        screen.blit(princess_original, princess_original_rect)
        dead_enemies = [
            enemy for enemy in enemies
            if enemy["hp"] <= 0
        ]

        kill_count += len(dead_enemies)

        enemies = [enemy for enemy in enemies if enemy["hp"] > 0]

        for enemy in enemies:
            dx = princess_original_rect.centerx - enemy["rect"].centerx
            dy = princess_original_rect.centerx - enemy["rect"].centery
        
            distance = (dx*dx + dy*dy) ** 0.5
            enemy["attack_timer"] -= dt

            if distance > attack_range:
                enemy["rect"].x += enemy_speed * dx / distance * dt
                enemy["rect"].y += enemy_speed * dy / distance * dt
            
            else:

                if enemy["attack_timer"] <= 0:
                    princess_hp -= 1
                    enemy["attack_timer"] = attack_delay

            text = small_font.render(
                enemy["name"],
                True,
                (0,0,0)
            )

            screen.blit(
                text,
                text.get_rect(center=enemy["rect"].center)
            )

            draw_hp_bar(
                screen,
                enemy["rect"].centerx -25 ,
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

        if kill_count >= kill_goal:

            ending.start()
            game_state = "ending"
    else:

        ending.draw(screen)
        
        mouse_x, mouse_y = pygame.mouse.get_pos()
        screen.blit(cursor_image, (mouse_x, mouse_y))
    pygame.display.flip()

pygame.quit()
sys.exit()
