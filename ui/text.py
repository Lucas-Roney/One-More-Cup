import pygame

import settings

_fonts = {}


def draw_text(surface, text, pos, size=32, color=settings.COLOR_TEXT):
    if size not in _fonts:
        _fonts[size] = pygame.font.Font(None, size)
    surface.blit(_fonts[size].render(text, True, color), pos)
