import pygame
from enum import Enum
from random import randint
from src.creatures.actions.bump_attack import BumpAttack
from src.main.constants import *
from src.main.messages import get_messages
from src.creatures.actions.action_handler import add_action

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

    STR = "str"
    DEX = "dex"
    INT = "int"

class Creature:
    def __init__(self, name, sprite):
        # General Values
        self.name = name

        # Position Values
        self.x = 0
        self.y = 0
        self.tile = (-1, -1)    # Coordinates of the tile this creature occupies during combat
        self.mov_pos = []       # Queued frame-by-frame moves between tiles
        self.move_tiles = []    # Queued tiles for a pathfinding

        # Sprite Values
        self.sprite = sprite
        self.state = State.IDLE
        self.facing = 0         # 0: Left, 1: Right

        # AI Values
        self.ai = None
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

            Stat.STR: 5,
            Stat.DEX: 5,
            Stat.INT: 5,
        }
        self.movement_left = 0  # How many spaces it has left after choosing to move on its turn
        self.skills = []

        # If you can speak to this character
        self.dialogue_file = None

    def get(self, value):
        if value in self.stat:
            return self.stat[value]
        raise KeyError(f"{self.name} - InvalidKey: .get({value})")

    def set(self, key, value):
        if key in self.stat:
            self.stat[key] = value
            if key == Stat.MAX_HP:
                self.hp = value
            elif key == Stat.MAX_AP:
                self.ap = value
            return
        raise KeyError(f"{self.name} - InvalidKey: .set({key}, {value})")

    def get_sprite(self):
        if self.facing:
            return pygame.transform.flip(self.sprite.get(), True, False)
        else:
            return self.sprite.get()

    def add_skill(self, skill):
        self.skills.append(skill)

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

    def get_max_path_length(self):
        return self.ap * self.get(Stat.MOVEMENT) + self.movement_left

    def remaining_after_path(self, path):
        remaining = self.get_max_path_length() - len(path)
        ap_left = int(remaining / self.get(Stat.MOVEMENT))
        movement_left = int(remaining % self.get(Stat.MOVEMENT))
        return ap_left, movement_left

    def queue_movement(self, path):
        if path:
            self.move_tiles = path
            self.ap, self.movement_left = self.remaining_after_path(path)

    def tile_at_center(self):
        cx = self.x + TILE_SIZE / 2 - 1
        cy = self.y + TILE_SIZE / 2 - 1
        return int(cx / TILE_SIZE), int(cy / TILE_SIZE)

    def start_turn(self, zone):
        self.movement_left = 0
        self.ap = self.get(Stat.MAX_AP)
        for s in self.skills:
            s.update()
        if self.ai:
            self.ai.start_turn(self, zone)

    def next_turn(self, zone):
        return self.ai.next_turn(self, zone)

    def can_attack(self, target, zone):
        distance = zone.tile_distance(self.tile, target.tile)
        if target and distance <= self.get(Stat.RANGE) and self.ap >= 1:
            return True
        return False

    def queue_attack(self, target):
        add_action(BumpAttack(self, target))

    def attack(self, target):
        damage = randint(self.get(Stat.DAMAGE)[0], self.get(Stat.DAMAGE)[1])
        self.ap -= 1
        get_messages().new_combat(f"{self.name} attacks {target.name}.")
        target.take_damage(damage)

    def take_damage(self, value):
        self.hp -= value
        get_messages().new_combat(f"{self.name} takes {value} damage.")
        if self.hp <= 0:
            get_messages().new_combat(f"{self.name} dies.")


