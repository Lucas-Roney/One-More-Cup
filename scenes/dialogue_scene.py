# Shows the first line of a dialogue file, drawn over the diner.

import pygame

import settings
from scenes.base_scene import Scene
from ui.text import draw_text


class DialogueScene(Scene):
    def on_enter(self, speaker, text, **data):
        self.node = {"speaker": speaker, "text": text}

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key in (pygame.K_RETURN, pygame.K_ESCAPE):
            self.game.scenes.pop()

    def draw(self, surface):
        pygame.draw.rect(surface, settings.COLOR_PANEL, (40, 360, 880, 160))
        draw_text(surface, self.node["speaker"], (60, 380), color=settings.COLOR_ACCENT)
        draw_text(surface, self.node["text"], (60, 420))
        draw_text(surface, "ENTER to close", (60, 480), color=settings.COLOR_DIM)
