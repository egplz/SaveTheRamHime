import pygame

# Pygame-CE 초기화
pygame.init()

# 윈도우 설정 및 프레임 매니저(Clock) 생성
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

running = True
while running:
    # 1. 이벤트 처리
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 2. 화면 초기화 (검은색)
    screen.fill((0, 0, 0))

    # (여기에 게임 캐릭터 이동 및 렌더링 로직 추가)

    # 3. 화면 갱신
    pygame.display.flip()

    # 초당 60프레임(FPS)으로 고정
    clock.tick(60)

pygame.quit()