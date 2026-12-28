import pygame
from enum import Enum
from random import randint
from src.main.constants import *
from src.main.messages import get_messages

class State(Enum):
    IDLE = 0

class Alignment(Enum):
    ENEMY = 0       # Will harm you
    NEUTRAL = 1     # Will not harm nor help you
    FRIEND = 2      # Will help you
    PLAYER = -1     # Is controlled by you

class Stat(Enum):
    SPEED = "speed"
    MOVEMENT = "movement"
    MAX_HP = "max_hp"
    MAX_AP = "max_ap"
    DAMAGE = "damage"
    RANGE = "range"

class Creature:
    def __init__(self, name, sprite):
        # General Values
        self.name = name

        # Position Values
        self.x = 0
        self.y = 0
        self.tile = (-1, -1)    # Coordinates of the tile this creature occupies during combat

        # Sprite Values
        self.sprite = sprite
        self.state = State.IDLE
        self.facing = 0         # 0: Left, 1: Right

        # AI Values
        self.alignment = Alignment.ENEMY

        # Combat Values
        self.hp = 1
        self.ap = 2
        self.stat = {
            Stat.SPEED: 10,
            Stat.MOVEMENT: 3,
            Stat.MAX_HP: 1,
            Stat.MAX_AP: 2,
            Stat.DAMAGE: (0,1),
            Stat.RANGE: 1,
        }
        self.movement_left = 0  # How many spaces it has left after choosing to move on its turn

    def get(self, value):
        if value in self.stat:
            return self.stat[value]
        raise KeyError(f"{self.name} - InvalidKey: .get({value})")

    def set(self, key, value):
        if key in self.stat:
            self.stat[key] = value
            return True
        raise KeyError(f"{self.name} - InvalidKey: .set({key}, {value})")

    def get_sprite(self):
        if self.facing:
            return pygame.transform.flip(self.sprite.get(), True, False)
        else:
            return self.sprite.get()

    def move(self, dx, dy, zone):
        # Get coordinates for all four corners of the sprite
        # Only the two relevant coordinates need to be checked
        # C1__C2
        #  |  |
        # C3__C4
        cx1, cy1 = self.x + dx, self.y + dy
        cx2, cy2 = self.x + dx + TILE_SIZE - 1, self.y + dy
        cx3, cy3 = self.x + dx, self.y + dy + TILE_SIZE - 1
        cx4, cy4 = self.x + dx + TILE_SIZE - 1, self.y + dy + TILE_SIZE - 1

        if dx < 0:
            self.facing = 0
            if not (zone.can_walk_pos(cx1, cy1) and zone.can_walk_pos(cx3, cy3)):
                return False
        elif dx > 0:
            self.facing = 1
            if not (zone.can_walk_pos(cx2, cy2) and zone.can_walk_pos(cx4, cy4)):
                return False
        elif dy < 0:
            if not (zone.can_walk_pos(cx1, cy1) and zone.can_walk_pos(cx2, cy2)):
                return False
        elif dy > 0:
            if not (zone.can_walk_pos(cx3, cy3) and zone.can_walk_pos(cx4, cy4)):
                return False
        self.x += dx
        self.y += dy
        return True

    def move_tile(self, tile, zone):
        if tile[0] > self.tile[0]:
            self.facing = 1
        elif tile[0] < self.tile[0]:
            self.facing = 0

        if zone.can_walk_tile(tile[0], tile[1]):
            self.tile = tile
            return True
        else:
            return False

    def tile_at_center(self):
        cx = self.x + TILE_SIZE / 2 - 1
        cy = self.y + TILE_SIZE / 2 - 1
        return int(cx / TILE_SIZE), int(cy / TILE_SIZE)

    def attack(self, other):
        damage = randint(self.get(Stat.DAMAGE)[0], self.get(Stat.DAMAGE)[1] + 1)
        other.hp -= damage
        get_messages().new_combat(f"{self.name} attacks {other.name} for {damage} damage.")
        if other.hp <= 0:
            get_messages().new_combat(f"{other.name} dies.")
