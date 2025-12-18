import matplotlib.pyplot as plt
import matplotlib.animation as animation


class SideBySideRaceRenderer:
    def __init__(self, num_envs=2):
        self.num_envs = num_envs
        self.frames = []

        self.fig, self.ax = plt.subplots(1, num_envs, figsize=(6 * num_envs, 6))

        if num_envs == 1:
            self.ax = [self.ax]

        for a in self.ax:
            a.set_xticks([])
            a.set_yticks([])
            a.set_aspect("equal")

        plt.ion()
        plt.show()

    # -------------------------------------------------------------
    # Draw Maze (Walls)
    # -------------------------------------------------------------
    def draw_maze(self, ax, maze):
        rows, cols = maze.shape
        for r in range(rows):
            for c in range(cols):
                if maze[r, c] == 1:  # WALL
                    ax.add_patch(
                        plt.Rectangle(
                            (c - 0.5, r - 0.5),
                            1,
                            1,
                            color="black"
                        )
                    )

        ax.set_xlim(-0.5, cols - 0.5)
        ax.set_ylim(rows - 0.5, -0.5)

    # -------------------------------------------------------------
    # Smooth Movement Function (Interpolation)
    # -------------------------------------------------------------
    def draw_smooth_transition(
        self, i, old_pos, new_pos, maze, goal, steps, winner, time_elapsed
    ):
        for alpha in [0.0, 0.25, 0.5, 0.75, 1.0]:

            x = old_pos[0] * (1 - alpha) + new_pos[0] * alpha
            y = old_pos[1] * (1 - alpha) + new_pos[1] * alpha

            ax = self.ax[i]
            ax.clear()
            ax.set_title(f"Maze {i + 1}")

            # Draw maze walls
            self.draw_maze(ax, maze)

            # Goal
            gx, gy = goal
            ax.scatter(gy, gx, s=200, c="green", zorder=3)

            # Agent
            ax.scatter(y, x, s=200, c="red", zorder=4)

            # Winner badge
            if winner:
                ax.text(
                    maze.shape[1] / 2,
                    -0.7,
                    "WINNER",
                    fontsize=16,
                    color="gold",
                    ha="center"
                )

            # Scoreboard
            ax.text(
                0,
                maze.shape[0] + 0.3,
                f"Steps: {steps}\nFinished: {winner}",
                fontsize=11,
                ha="left"
            )

            # Timer
            ax.text(
                maze.shape[1],
                maze.shape[0] + 0.3,
                f"Time: {time_elapsed:.2f}s",
                fontsize=11,
                color="blue",
                ha="right"
            )

            # Save frame (optional video export)
            self.frames.append(self.fig)

            plt.pause(0.03)

    # -------------------------------------------------------------
    # Final Render Call (End of Episode)
    # -------------------------------------------------------------
    def render(self, states, mazes, goals, steps, winners, times):
        for i in range(self.num_envs):

            ax = self.ax[i]
            ax.clear()
            ax.set_title(f"Maze {i + 1}")

            # Draw maze
            self.draw_maze(ax, mazes[i])

            # Goal
            gx, gy = goals[i]
            ax.scatter(gy, gx, s=200, c="green", zorder=3)

            # Agent
            x, y = states[i]
            ax.scatter(y, x, s=200, c="red", zorder=4)

            # Winner
            if winners[i]:
                ax.text(
                    mazes[i].shape[1] / 2,
                    -0.7,
                    "WINNER",
                    fontsize=16,
                    color="gold",
                    ha="center"
                )

            # Scoreboard
            ax.text(
                0,
                mazes[i].shape[0] + 0.3,
                f"Steps: {steps[i]}\nFinished: {winners[i]}",
                fontsize=11,
                ha="left"
            )

            # Timer
            ax.text(
                mazes[i].shape[1],
                mazes[i].shape[0] + 0.3,
                f"Time: {times[i]:.2f}s",
                fontsize=11,
                color="blue",
                ha="right"
            )

        self.frames.append(self.fig)
        plt.pause(0.1)
