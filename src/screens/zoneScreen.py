import pygame
import math
import numpy as np
from src.main.constants import *
from src.main.camera import Camera
from src.screens.screen import Screen
from src.creatures.creature import Stat
from src.creatures.pathfinding import find_path
from src.main.messages import get_messages

class ZoneScreen(Screen):
    def __init__(self, canvas, player, zone):
        super().__init__(canvas)
        self.player = player
        self.zone = zone
        self.camera = Camera(zone, SCREEN_WIDTH, SCREEN_HEIGHT)
        self.messages = get_messages()

    def display(self):
        super().display()

    def move_creature_to_tile(self, c, t):
        tx, ty = t
        dx = tx * TILE_SIZE
        dy = ty * TILE_SIZE

        # Absolute distance between creature and target tile
        dist = math.dist((c.x, c.y), (dx, dy))
        num_points = math.ceil(dist / MOVEMENT_SPEED)
        x_points = map(int, np.linspace(c.x, dx, num_points))
        y_points = map(int, np.linspace(c.y, dy, num_points))
        points = list(zip(x_points, y_points))

        # Make sure this path exists and does not path into a wall
        move_success = c.move_tile(t, self.zone)
        if move_success and points:
            return points
        else:
            return []

    def update_camera(self, creature):
        self.camera.set_center((creature.x, creature.y))
        self.camera.update()
        view = self.camera.get_scaled()
        self.canvas.blit(view, (0,0))

        self.write_recent_messages(2 * TILE_SIZE * TILE_SCALE, SCREEN_HEIGHT-48)

    def pathfind_to_tile(self, creature, tile):
        # Slightly nicer wrapper
        return find_path(self.zone, creature.tile, tile)

    def draw_movement_path(self, path, max=-1):
        for i in range(len(path)):
            tile = path[i]
            px, py = self.camera.get_tile_pos(*tile)
            if max > -1:
                if i >= max:
                    sprite = (16+10,0,5,5)  # RED
                elif i == len(path) - 1:
                    sprite = (16+5,0,5,5)   # GREEN
                else:
                    sprite = (16,0,5,5)     # BLUE
            else:
                sprite = (16,0,5,5)         # BLUE
                if i == len(path) - 1:
                    sprite = (16+5,0,5,5)   # GREEN

            sprite_size = TILE_SIZE*TILE_SCALE*0.3
            offset = TILE_SIZE * TILE_SCALE / 2 - sprite_size / 2
            self.draw("gui.png", sprite, (px+offset,py+offset), (sprite_size, sprite_size))

    def write_recent_messages(self, x, y):
        for msg in self.messages.get_recent():
            self.write(msg, 38, (x,y), WHITE)
            y -= 38

    # TODO: Refactor this entire ugly-ass function into a class
    def get_creature_box(self, creature, full_width, full_height, **params):
        # width and height are scaled values, we need to edit on a smaller scale first
        width = int(full_width / TILE_SCALE)
        height = int(full_height / TILE_SCALE)
        surface = pygame.Surface((width, height), pygame.SRCALPHA)

        # Fill the box
        # TODO: Currently hardcoded dawnlike colour
        surface.fill((34,32,52))

        # Draw the border
        # TODO: This is janky as hell
        border_size = 14
        for i in range(math.ceil(width / border_size)):
            self.draw("gui.png", (52,32,border_size,16), (i*border_size, 0), (border_size,16), surface)
            self.draw("gui.png", (52,48,border_size,16), (i*border_size, height - 16), (border_size,16), surface)
        for i in range(math.ceil(height / border_size)):
            self.draw("gui.png", (48,36,16,border_size), (0, i*border_size), (16,border_size), surface)
            self.draw("gui.png", (64,36,16,border_size), (width - 16, i*border_size), (16,border_size), surface)

        # Draw the four corners and erase the corner pixels
        self.draw("gui.png", (48,32,16,16), (0,0), (16,16), surface)
        self.draw("gui.png", (64,32,16,16), (width-16,0), (16,16), surface)
        self.draw("gui.png", (48,48,16,16), (0,height-16), (16,16), surface)
        self.draw("gui.png", (64,48,16,16), (width-16,height-16), (16,16), surface)
        surface.set_at((0,0), (0,0,0,0))
        surface.set_at((width-1,0), (0,0,0,0))
        surface.set_at((0,height-1), (0,0,0,0))
        surface.set_at((width-1,height-1), (0,0,0,0))

        # Draw the creature sprite box
        surface.blit(creature.get_sprite(), (5,5))
        self.draw("gui.png", (80,30,18,18), (4,4), (18,18), surface)
        details_x = TILE_SCALE * 28
        details_y = TILE_SCALE * 6
        # Draw some basic stats
        self.draw("gui.png", (16,8,8,8), (6,24), (8,8), surface)
        hp_x = TILE_SCALE * 16
        hp_y = TILE_SCALE * 26
        self.draw("gui.png", (24,8,8,8), (width / 2, 24), (8,8), surface)
        ap_x = TILE_SCALE * (width / 2 + 10)
        ap_y = TILE_SCALE * 26

        # Skill Boxes
        x = 4
        y = 36
        skill_data = []
        skill_surface = pygame.Surface((width - 8, 10), pygame.SRCALPHA)
        for i in range(len(creature.skills)):
            for i in range(math.ceil((width - 8) / 16)):
                self.draw("gui.png", (96,48,16,10), (i * 16, 0), (16,10), skill_surface)    
            self.draw("gui.png", (80,48,16,10), (0,0), (16,10), skill_surface)
            self.draw("gui.png", (112,48,16,10), (width-8-16,0), (16,10), skill_surface)
            surface.blit(skill_surface, (x,y))
            skill_data.append((x+3,y+2))
            y += 11

        # Scale before adding text
        surface = pygame.transform.scale(surface, (full_width, full_height))

        # Render a whole bunch of text
        self.write(creature.name, 48, (details_x,details_y), WHITE, surface)
        details_y += 48
        self.write("Lv. 1 Creature", 32, (details_x,details_y), WHITE, surface)

        self.write(f"{creature.hp}/{creature.get(Stat.MAX_HP)}", 32, (hp_x,hp_y), WHITE, surface)

        ap_colour = WHITE
        movement_colour = WHITE
        if "ap" in params:
            ap = params["ap"]
            if ap < creature.ap:
                ap_colour = RED
        else:
            ap = creature.ap
        if "movement" in params:
            movement = params["movement"]
            if movement < creature.movement_left:
                movement_colour = RED
        else:
            movement = creature.movement_left

        w, _ = self.write(f"{ap}", 32, (ap_x, ap_y), ap_colour, surface)
        ap_x += w
        w, _ = self.write(f"/{creature.get(Stat.MAX_AP)}", 32, (ap_x,ap_y), WHITE, surface)
        ap_x += w
        self.write(f" ({movement})", 32, (ap_x,ap_y), movement_colour, surface)

        for i in range(len(creature.skills)):
            s = creature.skills[i]
            x,y = skill_data[i]
            if s.turns_left > 0:
                string = f"{i+1}  {s.name} ({s.turns_left})"
                colour = GRAY
            else:
                string = f"{i+1}  {s.name} ({s.cost} AP, {s.cooldown} CD)"
                colour = WHITE

            self.write(string, 32, (x*TILE_SCALE,y*TILE_SCALE), colour, surface)

        # Scale the box
        return surface
