import sys
import os
import numpy as np
import time

# ---------------- PATH FIX ----------------
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from env.env import GridWorld
from agents.qlearn import QLearningAgent
from renderer.side_by_side_renderer import SideBySideRenderer

# ---------------- SLIGHTLY HARDER MAZE ----------------
WALLS = {
    (1, 2), (2, 2), (3, 2),
    (4, 3)
}

def make_env():
    return GridWorld(
        height=6,
        width=6,
        start=(5, 0),
        goal=(0, 5),
        walls=WALLS
    )

# ---------------- HEURISTIC ----------------
def heuristic_policy(env):
    r, c = env.pos
    gr, gc = env.goal

    if r > gr:
        return 0  # UP
    if c < gc:
        return 3  # RIGHT
    return np.random.randint(4)

# ---------------- HYBRID ----------------
def hybrid_policy(agent, env, alpha=0.6):
    if np.random.rand() < alpha:
        return agent.choose_action(env.state_id())
    return heuristic_policy(env)

# ---------------- TRAIN Q-LEARNING ----------------
train_env = make_env()
q_agent = QLearningAgent(n_actions=4)

for _ in range(1500):
    s = train_env.reset()
    done = False
    while not done:
        a = q_agent.choose_action(s)
        ns, r, done = train_env.step(a)
        q_agent.update(s, a, r, ns)
        s = ns

q_agent.epsilon = 0.0

# ---------------- ENVIRONMENTS ----------------
envs = [
    make_env(),   # Heuristic
    make_env(),   # Q-learning
    make_env()    # Hybrid
]
# --- ADAPT ENV ATTRS FOR RENDERER (FIX) ---
for env in envs:
    env.W = env.width
    env.H = env.height
    env.traps = set()


titles = ["Heuristic", "Q-Learning", "Hybrid"]

steps = [0, 0, 0]
rewards = [0.0, 0.0, 0.0]
finished = [False, False, False]

# ---------------- RENDERER ----------------
renderer = SideBySideRenderer(envs, titles)

# ---------------- RUN ----------------
while not all(finished):
    for i, (name, env) in enumerate(zip(titles, envs)):

        if finished[i]:
            continue

        state = env.state_id()

        if name == "Heuristic":
            action = heuristic_policy(env)
        elif name == "Q-Learning":
            action = q_agent.choose_action(state)
        else:
            action = hybrid_policy(q_agent, env)

        _, reward, done = env.step(action)

        steps[i] += 1
        rewards[i] += reward
        finished[i] = done

    renderer.draw(steps, rewards, finished)
    time.sleep(0.2)

# ---------------- RESULTS ----------------
print("\n📊 FINAL COMPARISON")
for i, name in enumerate(titles):
    print(f"{name:12s} | Steps: {steps[i]:3d} | Reward: {rewards[i]:6.1f}")
