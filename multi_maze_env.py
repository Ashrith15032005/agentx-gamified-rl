import random

class MultiMazeEnv:
    def __init__(self, mazes):
        self.mazes = mazes
        self.current_maze = None
        self.agent_pos = None
        self.goal = None

    def reset(self):
        self.current_maze = random.choice(self.mazes)
        self.agent_pos = [0, 0]

        # Goal is bottom-right
        self.goal = [
            self.current_maze.shape[0] - 1,
            self.current_maze.shape[1] - 1
        ]

        return self.agent_pos.copy(), self.current_maze, self.goal

    def step(self, action):
        x, y = self.agent_pos

        if action == 0: x -= 1
        elif action == 1: x += 1
        elif action == 2: y -= 1
        elif action == 3: y += 1

        if (0 <= x < self.current_maze.shape[0] and
            0 <= y < self.current_maze.shape[1] and
            self.current_maze[x, y] == 0):
            self.agent_pos = [x, y]

        done = (self.agent_pos == self.goal)
        reward = 1 if done else -0.01

        return self.agent_pos.copy(), reward, done
