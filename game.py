import pygame
from src.main.constants import *
from src.screens.exploreScreen import ExploreScreen

CLOCK = pygame.time.Clock()

class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Hello World")
        self.canvas = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.screen = ExploreScreen(self.canvas)

    def main_loop(self):
        while True:
            CLOCK.tick(FRAMERATE)
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    return

            self.screen = self.screen.handle(events)
            if not self.screen:
                return

            self.screen.display()
            pygame.display.update()


if __name__ == "__main__":
    game = Game()
    game.main_loop()
