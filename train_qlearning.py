import numpy as np
import pickle
from env.multi_maze_env import MultiMazeEnv
from env.mazes import MAZES

ACTIONS = 4
ALPHA = 0.1
GAMMA = 0.95
EPSILON = 0.2
EPISODES = 500

env = MultiMazeEnv(MAZES)
q_table = {}

def get_q(state):
    return q_table.setdefault(tuple(state), np.zeros(ACTIONS))

for ep in range(EPISODES):
    state, maze, goal = env.reset()
    done = False

    while not done:
        if np.random.rand() < EPSILON:
            action = np.random.randint(0, ACTIONS)
        else:
            action = np.argmax(get_q(state))

        next_state, reward, done = env.step(action)

        best_next = np.max(get_q(next_state))
        get_q(state)[action] += ALPHA * (
            reward + GAMMA * best_next - get_q(state)[action]
        )

        state = next_state

print("Training done")

with open("trained_q_policy.pkl", "wb") as f:
    pickle.dump(q_table, f)

print("Saved trained_q_policy.pkl")
