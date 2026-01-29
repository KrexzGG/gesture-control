import time


class FPSCounter:
    def __init__(self):
        self.last_time = time.time()

    def tick(self):
        now = time.time()
        fps = 1 / (now - self.last_time)
        self.last_time = now
        return int(fps)
