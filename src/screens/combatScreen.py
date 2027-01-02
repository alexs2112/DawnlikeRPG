import pygame
from src.main.constants import *
from src.screens.zoneScreen import ZoneScreen
from src.creatures.turnQueue import TurnQueue
from src.creatures.creature import Stat, Alignment
from src.creatures.actions.next_creature import NextCreature
from src.creatures.actions.action_handler import get_action_handler

class CombatScreen(ZoneScreen):
    def __init__(self, canvas, player, zone):
        super().__init__(canvas, player, zone)
        self.to_attack = None   # Creature to attack at the end of movement
        self.mouse_tile = (-1,-1)
        self.path = []          # Path to the current mouse_tile

        self.action_handler = get_action_handler()

        creatures = self.arrange_creatures()
        self.turn_queue = TurnQueue(creatures)
        self.turn_queue.next()

        # TODO: Select this skill through UI, puts you into "Casting Skill" mode, rather than walking/attacking mode
        self.selected_skill = None

    def get_current(self):
        return self.turn_queue.get()

    def update(self):
        # Update all actions
        self.action_handler.update(self.zone, self.get_current())

        # Update creatures that have died
        for c in self.zone.get_creatures():
            if c.hp <= 0:
                self.zone.remove_creature(c)
                self.turn_queue.remove(c)

        self.update_movements()
        self.update_to_attack()

        # TODO: Need a way to end combat here if valid

        # Update mouse
        self.mouse_tile = self.camera.get_mouse_tile(*pygame.mouse.get_pos())
        if self.input_allowed():
            if self.get_current().ai:
                keep_going = self.get_current().next_turn(self.zone)
                if not keep_going:
                    self.action_handler.add_action(NextCreature(FRAMERATE / 2, self.turn_queue))
            else:
                self.path = self.pathfind_to_tile(self.get_current(), self.mouse_tile)[1:]

    def handle(self, events):
        if not self.input_allowed():
            return self

        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:    # Temp
                    return None

                # Temp
                elif event.key in [pygame.K_1, pygame.K_2] and self.get_current() == self.player:
                    if self.get_current() == self.player:
                        skill = self.player.skills[[pygame.K_1, pygame.K_2].index(event.key)]
                        if skill.can_select(self.get_current()) and skill.can_use(self.get_current(), self.mouse_tile, self.zone):
                            skill.use(self.get_current(), self.mouse_tile, self.zone)

                elif event.key == pygame.K_RETURN:
                    self.turn_queue.next()
                    self.get_current().start_turn(self.zone)

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    path = self.path[:self.get_current().get_max_path_length()]
                    target = self.zone.creature_at_tile(self.mouse_tile)
                    if path:
                        self.get_current().move_tiles = path
                        self.get_current().ap, self.get_current().movement_left = self.get_current().remaining_after_path(path)
                        if target:
                            # Queue the target to attack once movement is done
                            # TODO: Account for higher range than 1
                            self.to_attack = target
                    elif target:
                        # Attack if in range
                        if self.get_current().can_attack(target, self.zone):
                            self.get_current().queue_attack(target)

        if self.combat_finished():
            from src.screens.exploreScreen import ExploreScreen
            return ExploreScreen(self.canvas, self.player, self.zone)

        return self

    def display(self):
        super().display()
        self.update_camera(self.get_current())

        self.draw_actions()

        self.draw_paths()
        self.draw_attack_indicator()
        self.draw_healthbars()

        # Left Side:
        x = 2 * TILE_SCALE
        y = max(0, SCREEN_HEIGHT / 2 - (self.max_displayed_queue() / 2) * 20 * TILE_SCALE) # Try to center it
        self.draw_turn_queue(x,y)

        # Right Side:
        x = SCREEN_WIDTH - (5 * TILE_SIZE * TILE_SCALE)
        y = 0
        self.draw_current_stats(x,y)

    def arrange_creatures(self):
        # Place each creature from their current absolute position onto the tile they are nearest to
        creatures = self.zone.get_creatures()
        for c in creatures:
            t = c.tile_at_center()
            c.move_pos = self.move_creature_to_tile(c, t)
        return creatures

    def input_allowed(self):
        # Make sure there is no queued movements or attacks
        if not self.action_handler.empty():
            return False
        if self.to_attack:
            return False
        for c in self.zone.get_creatures():
            if c.move_pos or c.move_tiles:
                return False
        return True

    def combat_finished(self):
        for c in self.zone.get_creatures():
            if c.alignment == Alignment.ENEMY:
                return False
        return True

    def draw_current_stats(self, x, y):
        if self.input_allowed():
            path = self.path[:self.get_current().get_max_path_length()]
            rem_ap, rem_move = self.get_current().remaining_after_path(path)
            box = self.get_creature_box(self.get_current(), 5 * TILE_SIZE * TILE_SCALE, 6 * TILE_SIZE * TILE_SCALE, ap=rem_ap, movement=rem_move)
        else:
            box = self.get_creature_box(self.get_current(), 5 * TILE_SIZE * TILE_SCALE, 6 * TILE_SIZE * TILE_SCALE)
        self.canvas.blit(box, (x,y))

    def draw_queue(self, x, y):
        fontSize = 48
        self.write("Turn Order:", fontSize, (x,y))
        y += fontSize
        self.write(self.get_current().name, fontSize, (x,y), GREEN)

        for c in self.turn_queue.queue:
            y += fontSize
            self.write(c.name, fontSize, (x,y), LIGHTGRAY)
        return x, y + fontSize

    def update_movements(self):
        creatures = self.zone.get_creatures()
        for c in creatures:
            if c.move_pos:
                c.x, c.y = c.move_pos.pop(0)
            if not c.move_pos and c.move_tiles:
                c.move_pos = self.move_creature_to_tile(c, c.move_tiles.pop(0))

    def update_to_attack(self):
        if self.to_attack and not (self.get_current().move_pos or self.get_current().move_tiles):
            if self.get_current().can_attack(self.to_attack, self.zone):
                self.get_current().queue_attack(self.to_attack)
            self.to_attack = None

    def draw_paths(self):
        # If no queued movements, follow the mouse
        if self.input_allowed():
            max_len = self.get_current().get_max_path_length()
            self.draw_movement_path(self.path, max_len)

        # Otherwise, show movements
        else:
            for c in self.zone.get_creatures():
                if c.move_tiles:
                    self.draw_movement_path(c.move_tiles)

    def draw_attack_indicator(self):
        target = self.zone.creature_at_tile(self.mouse_tile)
        if not target or self.get_current() == target:
            return

        path = self.path[:self.get_current().get_max_path_length()]
        rem_ap, _ = self.get_current().remaining_after_path(path)

        if rem_ap >= 1:
            self.camera.highlight_mouse_creature(self.canvas, RED)

    def draw_healthbars(self):
        for c in self.zone.get_creatures():
            x,y = self.camera.get_pos(c.x, c.y)
            y += (TILE_SIZE - 3) * TILE_SCALE   # Healthbar is 4px tall
            self.draw("gui.png", (32,0,16,4), (x,y), (16*TILE_SCALE, 4*TILE_SCALE))
            x += TILE_SCALE     # 1px border
            y += TILE_SCALE
            max_x = 14 * TILE_SCALE
            ratio = c.hp / c.get(Stat.MAX_HP)
            length = max_x * ratio
            pygame.draw.rect(self.canvas, RED, (x, y, length, 2 * TILE_SCALE))

    def max_displayed_queue(self):
        return int(SCREEN_HEIGHT / (20 * TILE_SCALE))

    def draw_turn_queue(self, x, y):
        list = [self.get_current()] + self.turn_queue.queue[:self.max_displayed_queue() - 1]
        for i in range(len(list)):
            c = list[i]
            if i == 0:
                sprite = (48,0,20,20)     # Gold: Current
            elif c.alignment == Alignment.PLAYER:
                sprite = (68,0,20,20)     # Green: Player
            elif c.alignment == Alignment.ENEMY:
                sprite = (108,0,20,20)    # Red: Enemy
            else:
                sprite = (88,0,20,20)     # Blue: Neutral/Friend
            self.draw("gui.png", sprite, (x,y), (20*TILE_SCALE, 20*TILE_SCALE))
            scaled = pygame.transform.scale(c.get_sprite(), (TILE_SIZE * TILE_SCALE, TILE_SIZE * TILE_SCALE))
            self.canvas.blit(scaled, (x + 2 * TILE_SCALE, y + 2 * TILE_SCALE))
            y += 20 * TILE_SCALE
        return x,y

    def draw_actions(self):
        for a in self.action_handler.actions:
            sprite, pos = a.get_sprite()
            if sprite:
                self.canvas.blit(sprite.get_scaled(), self.camera.get_pos(*pos))
