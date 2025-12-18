import numpy as np

class GridWorld:
    def __init__(
        self,
        height,
        width,
        start,
        goal,
        walls=set(),
        bomb_tiles=set(),
        bonus_tiles=set(),
        personality="neutral"
    ):
        self.height = height
        self.width = width
        self.start = start
        self.goal = goal
        self.walls = walls
        self.bomb_tiles = bomb_tiles
        self.bonus_tiles = bonus_tiles
        self.personality = personality

        self.reset()

    def reset(self):
        self.pos = self.start
        self.steps = 0
        self.collected_bonus = set()
        self.hit_bombs = set()
        return self._state()

    def _state(self):
        return self.pos[0] * self.width + self.pos[1]

    def step(self, action):
        r, c = self.pos
        self.steps += 1

        moves = {
            0: (-1, 0),  # UP
            1: (1, 0),   # DOWN
            2: (0, -1),  # LEFT
            3: (0, 1),   # RIGHT
        }

        dr, dc = moves[action]
        nr, nc = r + dr, c + dc

        # wall / boundary
        if (
            nr < 0 or nr >= self.height or
            nc < 0 or nc >= self.width or
            (nr, nc) in self.walls
        ):
            return self._state(), -1.0, False

        self.pos = (nr, nc)
        reward = -0.1  # step cost

        # bonus
        if self.pos in self.bonus_tiles and self.pos not in self.collected_bonus:
            reward += 5.0
            self.collected_bonus.add(self.pos)

        # bomb
        if self.pos in self.bomb_tiles and self.pos not in self.hit_bombs:
            reward -= 5.0
            self.hit_bombs.add(self.pos)

        done = self.pos == self.goal
        if done:
            reward += 10.0

        return self._state(), reward, done
