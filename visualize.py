import matplotlib.pyplot as plt
import numpy as np


def plot_policy(Q, env, title="Policy Map"):
    action_symbols = {
        0: "↑",
        1: "↓",
        2: "←",
        3: "→"
    }

    plt.figure(figsize=(6, 6))

    for r in range(env.H):
        for c in range(env.W):

            if (r, c) in env.walls:
                symbol = "⬛"
            elif (r, c) == env.goal:
                symbol = "🏁"
            elif hasattr(env, "coins") and (r, c) in env.coins:
                symbol = "💰"
            elif hasattr(env, "traps") and (r, c) in env.traps:
                symbol = "☠️"
            else:
                symbol = action_symbols[np.argmax(Q[(r, c)])]

            plt.text(c, r, symbol, ha="center", va="center", fontsize=14)

    plt.xticks(range(env.W))
    plt.yticks(range(env.H))
    plt.grid(True)
    plt.gca().invert_yaxis()
    plt.title(title)
    plt.show()
