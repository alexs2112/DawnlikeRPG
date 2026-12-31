from random import randint
from src.main.constants import TILE_SIZE, FRAMERATE
from src.creatures.actions.action import Action
from src.sprites.spriteHandler import get_sprite_handler

# Spawn an explosion on the target tile, dealing damage halfway through the animation
class FireExplosion(Action):
    def __init__(self, caster, tile, damage_range):
        super().__init__(FRAMERATE * 0.5)
        self.max_frames = FRAMERATE * 0.5

        self.caster = caster
        self.tile = tile
        self.damage_range = damage_range
        self.sprite = get_sprite_handler().load_sprite(0, 0, frame_ms=100, filename="effects.png")

        self.has_damaged = False

    def update(self, zone, creature):
        self.frames -= 1

        if not self.has_damaged and self.frames <= self.max_frames * 0.8:
            self.has_damaged = True
            c = zone.creature_at_tile(self.tile)
            if c:
                c.take_damage(randint(*self.damage_range))

    def get_sprite(self):
        x, y = self.tile[0] * TILE_SIZE, self.tile[1] * TILE_SIZE
        return self.sprite, (x,y)
