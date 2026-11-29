# A stack of scenes. Only the top one runs.
# change() replaces everything. push() opens a scene on top (like dialogue),
# and pop() returns to the one underneath WITHOUT resetting it.


class StateManager:
    def __init__(self):
        self.scenes = {}
        self.stack = []

    @property
    def current(self):
        return self.stack[-1] if self.stack else None

    def register(self, name, scene):
        self.scenes[name] = scene

    def change(self, name, **data):
        while self.stack:
            self.stack.pop().on_exit()
        self.push(name, **data)

    def push(self, name, **data):
        scene = self.scenes[name]
        self.stack.append(scene)
        scene.on_enter(**data)

    def pop(self):
        self.stack.pop().on_exit()
        if self.current:
            self.current.on_resume()

    def handle_event(self, event):
        if self.current:
            self.current.handle_event(event)

    def update(self, dt):
        if self.current:
            self.current.update(dt)

    def draw(self, surface):
        if self.current:
            self.current.draw(surface)
