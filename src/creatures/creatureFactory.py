from src.creatures.creature import *
from src.sprites.spriteHandler import get_sprite_handler
from src.creatures.creature import Creature

_creature_factory = None
def get_creature_factory():
    global _creature_factory
    if not _creature_factory:
        _creature_factory = CreatureFactory()
    return _creature_factory

class CreatureFactory:
    def __init__(self):
        self.spriteHandler = get_sprite_handler()

    def player(self):
        s = self.spriteHandler.load_sprite(sx=0, sy=0)
        c = Creature("Player", s)
        c.alignment = Alignment.PLAYER
        return c

    def enemy(self):
        s = self.spriteHandler.load_sprite(sx=0, sy=16)
        c = Creature("Enemy", s)
        return c
