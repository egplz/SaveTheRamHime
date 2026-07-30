import pygame
import os
from fonts import get_font, get_bold_font

class Story:

    def __init__(self, lines):

        self.lines = lines
        self.index = 0
        self.active = True

        self.font = get_font(35)
        self.name_font = get_bold_font(45)

    def start(self):

        self.index = 0
        self.active = True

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

        name, text, image, position = self.lines[self.index]

        # 이름
        name_surface = self.name_font.render(
            name,
            True,
            (150,100,150)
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


        #이미지
        screen.blit(
            image,
            image.get_rect(
                center=position
            )
)