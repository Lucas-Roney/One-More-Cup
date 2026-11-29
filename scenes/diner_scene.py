# PLACEHOLDER gameplay that shows how the pieces connect. Replace as you go. run with python -m main

import random

import pygame
import settings
from core.data_loader import load_json
from core.timers import StationTimer
from entities.character import Mood, loadCharacters
from entities.customer import Customer, CustomerState
from entities.player import Player
from ui.hud import draw_hud
from ui.text import draw_text

from scenes.base_scene import Scene


class DinerScene(Scene):
    def __init__(self, game):
        super().__init__(game)
        self.menu = {item["id"]: item for item in load_json("menu.json")["items"]}
        self.characters = loadCharacters()
        self.keys = {pygame.K_1: "coffee", pygame.K_2: "waffle", pygame.K_3: "sandwich"}

    # Helper methods
    def bubble_rect(self, customer):
        return pygame.Rect(customer.pos.x + 80, customer.pos.y - 70, 80, 50)
    
    def draw_speech_bubble(self, screen, x, y):
            # Main bubble
            pygame.draw.ellipse(
                screen,
                (255, 255, 255),
                (x, y, 80, 50)
            )
    
            # Outline
            pygame.draw.ellipse(
                screen,
                (0, 0, 0),
                (x, y, 80, 50),
                2
            )
    
            # Tail
            pygame.draw.polygon(
                screen,
                (255, 255, 255),
                [
                    (x + 20, y + 40),
                    (x + 10, y + 60),
                    (x + 35, y + 45)
                ]
            )
    
            pygame.draw.polygon(
                screen,
                (0, 0, 0),
                [
                    (x + 20, y + 40),
                    (x + 10, y + 60),
                    (x + 35, y + 45)
                ],
                2
            )
    
    # Functional methods
    def on_enter(self, **data):
        self.customers = []
        for person in self.characters.values():
            self.customer = Customer(person)   
            self.customer.state = CustomerState.ARRIVING
            self.customers.append(self.customer)
         
        self.player = Player(450, 300)
        self.timers = {}  # item id -> StationTimer

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for customer in self.customers:
                if self.bubble_rect(customer).collidepoint(event.pos):
                    self.take_order(customer)
        if event.type != pygame.KEYDOWN:
            return
        if event.key in self.keys:
            self.use_station(self.keys[event.key])
        elif event.key in (pygame.K_h, pygame.K_ESCAPE):
            self.game.scenes.change("apartment")

    def use_station(self, item_id):
        """Press once to start, press again when ready to serve."""
        state = self.game.state
        timer = self.timers.get(item_id)
        if timer is None:
            if not state.clock.is_closing_time:
                self.timers[item_id] = StationTimer(self.menu[item_id]["prep_seconds"])
        elif timer.done:
            del self.timers[item_id]
            pay = self.customer.receive(item_id)
            if pay:
                state.money += self.menu[item_id]["price"]
            state.clock.advance(self.menu[item_id]["game_minutes"])
    
    def take_order(self, customer):
        if customer.state == CustomerState.ORDERING:
            customer.state = CustomerState.WAITING
            customer.line = random.choice(customer.char.dialogue[Mood.MID])
            self.game.scenes.push("dialogue", speaker=customer.char.name, text=customer.line)
        

    def update(self, dt):
        self.player.update(dt, pygame.key.get_pressed())
        for timer in self.timers.values():
            timer.update(dt)

    def draw(self, surface):
        surface.fill(settings.COLOR_BG)
        draw_hud(surface, self.game.state)
        for row, (item_id, timer) in enumerate(self.timers.items()):
            y = 80 + row * 40
            draw_text(surface, self.menu[item_id]["name"], (30, y))
            pygame.draw.rect(surface, settings.COLOR_PANEL, (180, y, 200, 20))
            width = int(200 * timer.progress)
            pygame.draw.rect(surface, settings.COLOR_ACCENT, (180, y, width, 20))
            if timer.done:
                draw_text(surface, "ready!", (395, y))
        hint = "Diner   1: coffee   2: waffle   3: sandwich   H: home"
        if self.game.state.clock.is_closing_time:
            hint = "Closing time! Press H to head home."
        draw_text(surface, hint, (30, 500))
        
        # Customer drawing
        for customer in self.customers:
            if customer.state == CustomerState.ARRIVING:
                draw_text(surface, customer.char.name, (customer.pos.x, customer.pos.y))  # name
                if customer.pos.y <= 201:
                    customer.pos.y += 3
                else:
                    customer.state = CustomerState.ORDERING
                    
            if customer.state == CustomerState.ORDERING:
                draw_text(surface, customer.char.name, (customer.pos.x, customer.pos.y))  # name
                rect = self.bubble_rect(customer)
                self.draw_speech_bubble(surface, rect.x, rect.y)
            
            if customer.state == CustomerState.WAITING:
                order_text = ", ".join(customer.unserved_items)
                draw_text(surface, order_text, (600, 40)) # order
                draw_text(surface, customer.char.name, (customer.pos.x, customer.pos.y))  # name
        
        pygame.draw.rect(
            surface,
            (255, 0, 0),
            self.bubble_rect(customer),
            2
        )
        
        self.player.draw(surface)
