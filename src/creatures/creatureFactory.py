from src.creatures.creature import *
from src.creatures.ai.baseAI import BaseAI
from src.sprites.spriteHandler import get_sprite_handler
from src.creatures.skills.skillFactory import get_skill_factory

_creature_factory = None
def get_creature_factory():
    global _creature_factory
    if not _creature_factory:
        _creature_factory = CreatureFactory()
    return _creature_factory

class CreatureFactory:
    def __init__(self):
        self.spriteHandler = get_sprite_handler()

    def creature_by_name(self, name):
        if name == "skeleton": return self.skeleton()
        return None

    def player(self):
        s = self.spriteHandler.load_sprite(sx=0, sy=0)
        c = Creature("Player", s)
        c.set(Stat.MAX_HP, 20)
        c.set(Stat.DAMAGE, (3,6))
        c.alignment = Alignment.PLAYER
        c.add_skill(get_skill_factory().combust())
        c.add_skill(get_skill_factory().fireball())
        return c

    def skeleton(self):
        s = self.spriteHandler.load_sprite(sx=0, sy=16)
        c = Creature("Skeleton", s)
        c.set(Stat.SPEED, 15)
        c.set(Stat.MAX_HP, 10)
        c.set(Stat.DAMAGE, (2,3))
        c.ai = BaseAI()
        return c
