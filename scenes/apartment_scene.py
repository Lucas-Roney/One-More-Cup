import pygame

import settings
from core import save_system
from entities.player import Player
from scenes.base_scene import Scene
from ui.hud import draw_hud
from ui.text import draw_text


class ApartmentScene(Scene):
    def on_enter(self, **data):
        self.player = Player(450, 300)

    def handle_event(self, event):
        if event.type != pygame.KEYDOWN:
            return
        if event.key == pygame.K_RETURN and not self.game.state.clock.is_closing_time:
            self.game.scenes.change("diner")
        elif event.key == pygame.K_z:
            self.game.state.next_day()
            save_system.save(self.game.state)
        elif event.key == pygame.K_ESCAPE:
            self.game.scenes.change("menu")

    def update(self, dt):
        self.player.update(dt, pygame.key.get_pressed())

    def draw(self, surface):
        surface.fill(settings.COLOR_BG)
        draw_hud(surface, self.game.state)
        draw_text(surface, "Apartment   ENTER: work   Z: sleep and save", (30, 500))
        self.player.draw(surface)
