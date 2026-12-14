import pygame
from src.main.constants import *
from src.screens.exploreScreen import ExploreScreen
from src.world.zone import Zone
from src.creatures.creature import Creature
from src.sprites.spriteHandler import get_sprite_handler

CLOCK = pygame.time.Clock()

class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Hello World")
        self.canvas = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

        self.new_game()

        self.screen = ExploreScreen(self.canvas, self.player, self.zone)

    def new_game(self):
        # Load temp sprite
        spriteHandler = get_sprite_handler()
        sprite = spriteHandler.load_sprite("character.png", 16, 16, 0, 2)
        self.player = Creature("Player", sprite)
        self.player.x = 6 * TILE_SIZE
        self.player.y = 4 * TILE_SIZE

        # Load temp area
        self.zone = Zone(13, 8)
        self.zone.generate_zone()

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
