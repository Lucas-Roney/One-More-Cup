# Run with python -m entities.character

'''         Begin Step 1            '''
### Imports ###
from dataclasses import dataclass
from enum import Enum


### Helper Classes ###
class Mood(Enum):
    GOOD = "good"
    MID = "mid"
    BAD = "bad"
    
class FoodType(Enum):
    FOOD = "food"
    DRINK = "drink"


### Character dataclass ###
@dataclass
class Character:
    id: str
    
    # Character design
    name: str
    appearance: list[str]                               # ex. [jeans, back_hat, white_t]
    dialogue: dict[Mood, list[str]]                     # ex. {"good":["How's your day?", "What's new?"], "mid":["Sup", "How's the weather?"], "bad":["...", "Rough day."]}
    
    # Food Interest
    possible_orders: list[tuple[str, FoodType]]         # ex. [burger, hotdog]
    likes: list[str]                                    # ex. [cheese, ketchup]
    dislikes: list[str]                                 # ex. [onions, sour_cream]
    
    # Time of day
    times: list[int] # Military Time                    # ex. [8, 9, 10, 14, 15, 16]

### Character State dataclass ###
@dataclass
class CharacterState:
    character_id: str
    
    # Rapport
    mood: Mood          # Enum list in helper classes
    satisfaction: int   # How satisfied with their order
    level: int          # For tips and "stars". Goes up or down based on satisfaction and mood
    

'''          End Step 1             '''

# -------------------------------------------------------------------------------------------------------------------- #

'''         Begin Step 2            '''
### Imports ###
from core.data_loader import load_json


def loadCharacters():
    data = load_json("characters.json")
    result = {}
    
    for entry in data["characters"]:
        dialogue = {}
        possible_orders = []
        
        for key, value in entry["dialogue"].items():
            dialogue[Mood(key)] = value
            
        for food_name, food_type in entry["possible_orders"]:
            possible_orders.append((food_name, FoodType(food_type)))
        
        character = Character(
            id=entry["id"],
            name=entry["name"],
            appearance=entry["appearance"],
            dialogue=dialogue,
            possible_orders=possible_orders,
            likes=entry["likes"],
            dislikes=entry["dislikes"],
            times=entry["times"]
        )
        
        result[entry["id"]] = character # Add character to result      
    return result

''' Testing '''
if __name__ == "__main__":
    for character in loadCharacters().values():
        print(character)