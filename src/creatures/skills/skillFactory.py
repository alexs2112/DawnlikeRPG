from src.creatures.creature import *
from src.creatures.skills.targetArea import *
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
        s = Skill("Combust", cost=1, range=3, cooldown=1)
        s.can_use_func = has_valid_target
        def spawn_action_func(caster, target_tile, target_list, zone):
            damage = (1 + caster.get(Stat.INT), 3 + caster.get(Stat.INT))
            return src.creatures.actions.fire_explosion.FireExplosion(caster, target_tile, target_list, damage)
        s.spawn_action_func = spawn_action_func
        return s

    def fireball(self):
        s = Skill("Fireball", cost=2, range=6, cooldown=3)
        s.target_area = Circle(2)
        def spawn_action_func(caster, target_tile, target_list, zone):
            def projectile_end(zone, creature):
                if not target_list:
                    return None

                for tile in target_list:
                    if zone.is_wall(*tile):
                        continue
                    damage = (1 + caster.get(Stat.INT), 3 + caster.get(Stat.INT))
                    add_action(src.creatures.actions.fire_explosion.FireExplosion(caster, tile, damage))

            sprite = get_sprite_handler().load_sprite(0, 0, frame_ms=100, filename="effects.png")
            proj = src.creatures.actions.projectile.Projectile(caster, sprite, caster.tile, target_tile)
            proj.set_func(projectile_end)
            return proj
        s.spawn_action_func = spawn_action_func
        return s
