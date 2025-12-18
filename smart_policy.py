import random

# Actions: 0=up, 1=down, 2=left, 3=right
MOVES = {0: (-1, 0), 1: (1, 0), 2: (0, -1), 3: (0, 1)}

def smart_action(state, goal, maze, prev_state=None):
    x, y = state
    gx, gy = goal

    # 1. Get all physically valid moves (inside maze, not a wall)
    valid_actions = []
    for a, (dx, dy) in MOVES.items():
        nx, ny = x + dx, y + dy
        if (0 <= nx < maze.shape[0] and 
            0 <= ny < maze.shape[1] and 
            maze[nx, ny] == 0):
            valid_actions.append(a)

    if not valid_actions:
        return random.randint(0, 3)

    # 2. Sort valid moves by Manhattan distance to goal
    #     valid_actions.sort(key=lambda a: abs((x + MOVES[a][0]) - gx) + abs((y + MOVES[a][1]) - gy))

    # 3. ANTI-OSCILLATION: Try the best move that isn't where we just came from
    for a in valid_actions:
        nx, ny = x + MOVES[a][0], y + MOVES[a][1]
        if (nx, ny) != prev_state:
            return a

    # 4. Fallback: If only the previous square is available, backtrack
    return valid_actions[0]