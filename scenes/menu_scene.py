import pygame

import settings
from core import save_system
from core.game_state import GameState
from scenes.base_scene import Scene
from ui.text import draw_text


class MenuScene(Scene):
    def handle_event(self, event):
        if event.type != pygame.KEYDOWN:
            return
        if event.key == pygame.K_n:
            self.game.state = GameState()
            self.game.scenes.change("apartment")
        elif event.key == pygame.K_c:
            self.game.state = save_system.load()
            self.game.scenes.change("apartment")
        elif event.key == pygame.K_ESCAPE:
            self.game.quit()

    def draw(self, surface):
        surface.fill(settings.COLOR_BG)
        draw_text(surface, settings.TITLE, (360, 170), 72, settings.COLOR_ACCENT)
        draw_text(surface, "N: new game    C: continue    ESC: quit", (285, 290))
