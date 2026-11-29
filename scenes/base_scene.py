class Scene:
    def __init__(self, game):
        self.game = game

    def on_enter(self, **data):
        """Scene was opened. Reset scene-only things here."""

    def on_resume(self):
        """The scene on top of this one was closed."""

    def on_exit(self):
        pass

    def handle_event(self, event):
        pass

    def update(self, dt):
        pass

    def draw(self, surface):
        pass
