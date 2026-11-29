# Simple Stick RPG-style walking.

import pygame

import settings


class Player:
    SIZE = 28

    def __init__(self, x, y):
        self.pos = pygame.Vector2(x, y)

    def update(self, dt, keys):
        move = pygame.Vector2(
            (keys[pygame.K_d] or keys[pygame.K_RIGHT]) - (keys[pygame.K_a] or keys[pygame.K_LEFT]),
            (keys[pygame.K_s] or keys[pygame.K_DOWN]) - (keys[pygame.K_w] or keys[pygame.K_UP]),
        )
        if move.length_squared() > 0:
            self.pos += move.normalize() * settings.PLAYER_SPEED * dt
        self.pos.x = max(0, min(self.pos.x, settings.WIDTH - self.SIZE))
        self.pos.y = max(0, min(self.pos.y, settings.HEIGHT - self.SIZE))

    def draw(self, surface):
        pygame.draw.rect(surface, settings.COLOR_TEXT, (*self.pos, self.SIZE, self.SIZE))
