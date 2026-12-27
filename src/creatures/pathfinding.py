import heapq

DIRECTIONS = [
    (0, -1),   # North
    (1, 0),    # East
    (0, 1),    # South
    (-1, 0),   # West
    (1, -1),   # North East
    (1, 1),    # South East
    (-1, 1),   # South West
    (-1, -1),  # North West
]

def heuristic(start, goal):
    dx = abs(start[0] - goal[0])
    dy = abs(start[1] - goal[1])

    return max(dx, dy)

def get_neighbors(zone, tile, goal):
    x, y = tile

    for dx, dy in DIRECTIONS:
        tx = x + dx
        ty = y + dy

        # Check destination tile
        if (tx,ty) != goal and not zone.can_walk_tile(tx, ty):
            # If destination is impassable, still make a valid path and move to the tile prior to it
            continue

        # Prevent diagonal corner cutting
        if dx != 0 and dy != 0:
            if not zone.can_walk_tile(x + dx, y):
                continue
            if not zone.can_walk_tile(x, y + dy):
                continue

        yield tx, ty

def reconstruct_path(came_from, current):
    path = [current]

    while current in came_from:
        current = came_from[current]
        path.append(current)

    path.reverse()

    return path

# Using A*
def find_path(zone, start, goal):
    if not (0 <= goal[0] < zone.width and
            0 <= goal[1] < zone.height):
        return []

    open_set = []
    heapq.heappush(open_set, (0, 0, start))

    came_from = {}
    g_score = {start: 0}

    while open_set:
        _, _, current = heapq.heappop(open_set)

        if current == goal:
            path = reconstruct_path(came_from, current)
            if not zone.can_walk_tile(*goal):
                path = path[:-1]
            return path

        for neighbor in get_neighbors(zone, current, goal):
            tentative_g = g_score[current] + 1

            if tentative_g < g_score.get(neighbor, float("inf")):
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g

                f_score = tentative_g + heuristic(neighbor, goal)

                # Prefer a more direct route when F scores are equal
                dx = neighbor[0] - goal[0]
                dy = neighbor[1] - goal[1]
                tie_breaker = dx * dx + dy * dy

                heapq.heappush(
                    open_set,
                    (f_score, tie_breaker, neighbor)
                )

    return []
