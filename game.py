import pygame

import settings
from core.game_state import GameState
from core.state_manager import StateManager
from scenes.apartment_scene import ApartmentScene
from scenes.dialogue_scene import DialogueScene
from scenes.diner_scene import DinerScene
from scenes.menu_scene import MenuScene


class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption(settings.TITLE)
        self.screen = pygame.display.set_mode(
            (settings.WIDTH, settings.HEIGHT),
            pygame.SCALED | pygame.FULLSCREEN,
        )
        self.clock = pygame.time.Clock()
        self.running = True

        # Everything that must survive a scene change lives here.
        self.state = GameState()

        self.scenes = StateManager()
        self.scenes.register("menu", MenuScene(self))
        self.scenes.register("apartment", ApartmentScene(self))
        self.scenes.register("diner", DinerScene(self))
        self.scenes.register("dialogue", DialogueScene(self))
        self.scenes.change("menu")

    def quit(self):
        self.running = False

    def run(self):
        while self.running:
            dt = self.clock.tick(settings.FPS) / 1000.0
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.quit()
                else:
                    self.scenes.handle_event(event)
            self.scenes.update(dt)
            self.scenes.draw(self.screen)
            pygame.display.flip()
        pygame.quit()
