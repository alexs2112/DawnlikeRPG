from src.creatures.creature import *
from src.creatures.skills.skill import Skill
from src.creatures.actions.action_handler import add_action
from src.sprites.spriteHandler import get_sprite_handler
import src.creatures.actions

_skill_factory = None
def get_skill_factory():
    global _skill_factory
    if not _skill_factory:
        _skill_factory = SkillFactory()
    return _skill_factory

# Some reusable functions
# can_use_func(caster, target_list, zone)
def has_valid_target(caster, target_list, zone):
    occupied_tiles = [c.tile for c in zone.get_creatures()]
    for t in target_list:
        if t in occupied_tiles:
            return True
    return False

class SkillFactory:
    def __init__(self):
        self.sprite_handler = get_sprite_handler()

    def combust(self):
        s = Skill("Combust", 1, 3, 2)
        s.can_use_func = has_valid_target
        def spawn_action_func(caster, target_list, zone):
            if not target_list:
                return None
            c = zone.creature_at_tile(target_list[0])
            damage = (1 + caster.get(Stat.INT), 3 + caster.get(Stat.INT))
            return src.creatures.actions.fire_explosion.FireExplosion(caster, c, damage)
        s.spawn_action_func = spawn_action_func
        return s
