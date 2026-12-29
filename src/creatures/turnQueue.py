from src.creatures.creature import *

class TurnQueue:
    def __init__(self, creatures):
        self.timer = 1  # Prevent 0 % x = 0
        self.creatures = creatures
        self.current = None
        self.queue = []
        self.refresh_queue()

    def refresh_queue(self):
        steps = 100     # Don't know if it will ever be necessary to change this hardcoded number of steps
        for i in range(steps):
            for c in self.creatures:
                if (self.timer + i) % c.get(Stat.SPEED) == 0:
                    self.queue.append(c)
        self.timer += steps

    def get(self):
        return self.current

    def next(self):
        # Pop the next creature, refresh the queue if necessary
        self.current = self.queue.pop(0)
        if len(self.queue) < 10:
            self.refresh_queue()
        return self.current

    def remove(self, c):
        self.queue = [x for x in self.queue if x != c]
        self.creatures.remove(c)
        if len(self.queue) < 10:
            self.refresh_queue()
