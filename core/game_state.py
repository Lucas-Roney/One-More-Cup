# All changing data. This is what gets saved.

from dataclasses import asdict, dataclass, field

import settings
from core.clock import GameClock


@dataclass
class GameState:
    day: int = 1
    money: int = settings.START_MONEY
    minutes: float = settings.DAY_START_HOUR * 60
    equipment: list = field(
        default_factory=lambda: ["used_coffee_machine", "waffle_maker", "counter"]
    )
    friendship: dict = field(default_factory=dict)  # character id -> value
    flags: list = field(default_factory=list)       # story, lore, hints

    def __post_init__(self):
        self.clock = GameClock(self.minutes)

    def set_flag(self, flag):
        if flag not in self.flags:
            self.flags.append(flag)

    def next_day(self):
        self.day += 1
        self.clock.reset()

    def to_dict(self):
        self.minutes = self.clock.minutes
        return asdict(self)
