import pygame
import os

BASE_DIR = os.path.dirname(__file__)

REGULAR_FONT = os.path.join(
    BASE_DIR,
    "fonts",
    "에이투지체-4Regular.otf"
)

BOLD_FONT = os.path.join(
    BASE_DIR,
    "fonts",
    "에이투지체-7Bold.otf"
)

class Story:

    def __init__(self, lines):

        self.lines = lines
        self.index = 0
        self.active = True

        self.font = pygame.font.Font(REGULAR_FONT, 35)
        self.name_font = pygame.font.Font(BOLD_FONT, 45)


    def next(self):

        self.index += 1

        if self.index >= len(self.lines):
            self.active = False


    def draw(self, screen):

        if not self.active:
            return


        # 대화창
        box = pygame.Rect(
            50,
            580,
            700,
            170
        )


        pygame.draw.rect(
            screen,
            (255,255,255),
            box
        )

        pygame.draw.rect(
            screen,
            (0,0,0),
            box,
            3
        )


        name, text = self.lines[self.index]


        # 이름
        name_surface = self.name_font.render(
            name,
            True,
            (150,50,150)
        )

        screen.blit(
            name_surface,
            (80,610)
        )


        # 대사
        text_surface = self.font.render(
            text,
            True,
            (0,0,0)
        )

        screen.blit(
            text_surface,
            (80,660)
        )