import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

class SideBySideRenderer:
    def __init__(self, envs, titles):
        self.envs = envs
        self.titles = titles
        self.fig, self.axes = plt.subplots(
            1, len(envs), figsize=(6 * len(envs), 6)
        )
        plt.ion()

    def draw(self, steps, rewards, finished):
        for idx, (ax, env, title) in enumerate(
            zip(self.axes, self.envs, self.titles)
        ):
            ax.clear()
            ax.set_title(title, fontsize=14, fontweight="bold", color="white")

            ax.set_xlim(0, env.W)
            ax.set_ylim(0, env.H)
            ax.set_xticks([])
            ax.set_yticks([])
            ax.invert_yaxis()

            # 🎮 Dark background
            ax.set_facecolor("#1e1e1e")

            # 🧱 Walls
            for (r, c) in env.walls:
                ax.add_patch(
                    patches.Rectangle(
                        (c, r), 1, 1,
                        facecolor="#2c2c2c",
                        edgecolor="#2c2c2c"
                    )
                )

            # 🏁 Goal
            gr, gc = env.goal
            ax.add_patch(
                patches.Rectangle(
                    (gc, gr), 1, 1,
                    facecolor="#00ff99",
                    edgecolor="#00ff99"
                )
            )
            ax.text(gc + 0.5, gr + 0.6, "G",
                    ha="center", va="center",
                    fontsize=18, fontweight="bold", color="black")

            # ☠️ Traps
            for (tr, tc) in env.traps:
                ax.add_patch(
                    patches.Rectangle(
                        (tc, tr), 1, 1,
                        facecolor="#ff4444",
                        edgecolor="#ff4444"
                    )
                )

            # 🤖 Agent
            ar, ac = env.pos
            ax.add_patch(
                patches.Circle(
                    (ac + 0.5, ar + 0.5),
                    0.35,
                    facecolor="#4da6ff",
                    edgecolor="white",
                    linewidth=2
                )
            )

            # 📊 HUD
            ax.text(
                0.02, 0.98,
                f"Steps: {steps[idx]}\nScore: {int(rewards[idx])}",
                transform=ax.transAxes,
                fontsize=10,
                color="white",
                verticalalignment="top",
                bbox=dict(boxstyle="round", facecolor="#000000", alpha=0.6)
            )

            if finished[idx]:
                ax.text(
                    0.5, -0.08,
                    "✔ FINISHED",
                    transform=ax.transAxes,
                    ha="center",
                    fontsize=12,
                    color="#00ff99",
                    fontweight="bold"
                )

        plt.pause(0.15)
