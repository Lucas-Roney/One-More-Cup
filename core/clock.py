# Time of day in game minutes. It only moves when you call advance().

import settings


class GameClock:
    def __init__(self, minutes=settings.DAY_START_HOUR * 60):
        self.minutes = minutes

    def advance(self, minutes):
        self.minutes += minutes

    def reset(self):
        self.minutes = settings.DAY_START_HOUR * 60

    @property
    def is_closing_time(self):
        return self.minutes >= settings.DAY_END_HOUR * 60

    def formatted(self):
        hour, minute = divmod(int(self.minutes), 60)
        suffix = "AM" if hour % 24 < 12 else "PM"
        return f"{hour % 12 or 12}:{minute:02d} {suffix}"
