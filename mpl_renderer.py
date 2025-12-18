import matplotlib.pyplot as plt
import time

class MatplotlibRenderer:
    def __init__(self, env):
        self.env = env
        self.fig, self.ax = plt.subplots(figsize=(5, 5))
        plt.ion()
        self.draw_static()

    def draw_static(self):
        self.ax.clear()
        self.ax.set_xlim(0, self.env.width)
        self.ax.set_ylim(0, self.env.height)
        self.ax.set_xticks(range(self.env.width + 1))
        self.ax.set_yticks(range(self.env.height + 1))
        self.ax.grid(True)
        self.ax.invert_yaxis()

        # Walls
        for (r, c) in self.env.walls:
            self.ax.add_patch(
                plt.Rectangle((c, r), 1, 1, color="black")
            )

        # Goal
        gr, gc = self.env.goal
        self.ax.add_patch(
            plt.Rectangle((gc, gr), 1, 1, color="green")
        )

    def render(self):
        self.draw_static()

        # Agent
        r, c = self.env.pos
        self.ax.add_patch(
            plt.Circle((c + 0.5, r + 0.5), 0.3, color="blue")
        )

        plt.pause(0.3)
