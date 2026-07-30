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


def get_font(size):
    return pygame.font.Font(
        REGULAR_FONT,
        size
    )


def get_bold_font(size):
    return pygame.font.Font(
        BOLD_FONT,
        size
    )