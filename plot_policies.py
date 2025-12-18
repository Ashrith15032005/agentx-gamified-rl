import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from env.env import GridWorld
from agents.qlearn import q_learning
from agents.visualize import plot_policy



# --------------------------------
# MAZE CONFIGURATION
# --------------------------------
WALLS = {
    (1, 1), (1, 2), (2, 2), (3, 2),
    (4, 2), (5, 2), (5, 3), (5, 4)
}

COINS = {(2, 5), (3, 6), (6, 6)}
TRAPS = {(4, 5), (6, 2)}

START = (7, 0)
GOAL = (0, 7)


# ============================
# BASIC MAZE (NO TREASURE)
# ============================
print("\n🔹 Training on BASIC MAZE")

env_basic = GridWorld(
    height=8,
    width=8,
    start=START,
    goal=GOAL,
    walls=WALLS,
    treasure=False
)

Q_basic, _ = q_learning(env_basic, episodes=1500)

plot_policy(
    Q_basic,
    env_basic,
    title="Policy Map – Basic Maze"
)


# ============================
# TREASURE MAZE
# ============================
print("\n🔹 Training on TREASURE MAZE")

env_treasure = GridWorld(
    height=8,
    width=8,
    start=START,
    goal=GOAL,
    walls=WALLS,
    coins=COINS,
    traps=TRAPS,
    treasure=True
)

Q_treasure, _ = q_learning(env_treasure, episodes=2000)

plot_policy(
    Q_treasure,
    env_treasure,
    title="Policy Map – Treasure Maze"
)
