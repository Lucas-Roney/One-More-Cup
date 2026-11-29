# A real-time countdown for one station. Several can run at once.


class StationTimer:
    def __init__(self, seconds):
        self.duration = seconds
        self.elapsed = 0.0

    def update(self, dt):
        self.elapsed += dt

    @property
    def progress(self):
        return min(self.elapsed / self.duration, 1.0)

    @property
    def done(self):
        return self.elapsed >= self.duration
