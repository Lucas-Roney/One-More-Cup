'''         Begin Step 1            '''
### Imports ###
import random
from dataclasses import dataclass, field
from enum import Enum

import pygame  # type: ignore

from entities.character import Character, FoodType


### Helper Classes ###
class CustomerState(Enum):
    ARRIVING = "arriving"
    ORDERING = "ordering"
    WAITING = "waiting"
    EATING = "eating"
    LEAVING = "leaving"
    

### Customer dataclass ###
@dataclass
class Customer:
    char: Character
    state: CustomerState = field(init=False) # Enum in Helper Classes
    unserved_items: list[str] = field(init=False)
    pos: pygame.Vector2 = field(default_factory=lambda: pygame.Vector2(200, 60))
    line: str = ""

    ### createOrder Method ###
    def createOrder(self):
        foods = []
        drinks = []

        for item_name, item_type in self.char.possible_orders:
            if item_type == FoodType.FOOD:
                foods.append(item_name)
                
            elif item_type == FoodType.DRINK:
                drinks.append(item_name)
        
        order = []
        
        if foods and random.random() <= 0.75:
            order.append(random.choice(foods))
            
        if drinks and random.random() <= 0.75:
            order.append(random.choice(drinks)) 
            
        if not order:
            all_items = foods + drinks
            order.append(random.choice(all_items))
            
        return order
    
    
    def __post_init__(self):
        self.state = CustomerState.ARRIVING
        self.unserved_items = self.createOrder()
    
    def receive(self, item_id):
        if item_id in self.unserved_items:
            self.unserved_items.remove(item_id)
            if not self.unserved_items:
                self.state = CustomerState.EATING
            return True
        return False
    
''' Testing '''
if __name__ == "__main__":
    from entities.character import loadCharacters

    person = loadCharacters()["example_regular"]
    customer = Customer(person)
    print(customer.unserved_items, customer.state)

    for item in list(customer.unserved_items):
        print(item, customer.receive(item), customer.state)