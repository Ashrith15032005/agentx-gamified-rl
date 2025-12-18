import time
import numpy as np

from env.env import GridWorld
from agents.qlearn import QLearningAgent
from renderer.side_by_side_renderer import SideBySideRenderer

# --------------------------------
# MAZE CONFIG
# --------------------------------
HEIGHT, WIDTH = 8, 8
START = (7, 0)
GOAL = (0, 7)

WALLS = {
    (0, 1), (1, 4), (3, 4),
    (5, 1), (5, 7)
}

BOMBS = {
    (4, 3),
    (6, 2)
}

BONUSES = {
    (2, 2),
    (6, 6)
}

N_ACTIONS = 4

# --------------------------------
# ENV FACTORY
# --------------------------------
def make_env():
    env = GridWorld(
        height=HEIGHT,
        width=WIDTH,
        start=START,
        goal=GOAL,
        walls=WALLS,
        bomb_tiles=BOMBS,
        bonus_tiles=BONUSES,
        personality="neutral"
    )

    # Renderer compatibility
    env.W = WIDTH
    env.H = HEIGHT
    env.traps = BOMBS

    return env

# --------------------------------
# TRAIN Q-LEARNING AGENT
# --------------------------------
def train_q_agent(episodes=4000):
    env = make_env()
    agent = QLearningAgent(
        n_actions=N_ACTIONS,
        alpha=0.1,
        gamma=0.95,
        epsilon=0.3
    )

    for _ in range(episodes):
        state = env.reset()
        done = False

        while not done:
            action = agent.choose_action(state)
            next_state, reward, done = env.step(action)
            agent.update(state, action, reward, next_state)
            state = next_state

        if agent.epsilon > 0.05:
            agent.epsilon *= 0.995

    agent.epsilon = 0.0
    return agent

# --------------------------------
# HEURISTIC POLICY
# --------------------------------
def heuristic_action(env):
    r, c = env.pos
    gr, gc = GOAL

    if abs(gr - r) > abs(gc - c):
        return 0 if gr < r else 1
    else:
        return 3 if gc > c else 2

# --------------------------------
# HYBRID POLICY (AgentX-style)
# --------------------------------
def hybrid_action(env, q_agent):
    s = env._state()
    q_vals = q_agent.Q[s]

    # If Q-policy is confident, trust it
    if np.max(q_vals) > 1.0:
        return np.argmax(q_vals)

    # Otherwise fall back to heuristic
    return heuristic_action(env)

# --------------------------------
# RUN & RENDER (3 MAZES)
# --------------------------------
def run():
    print("🔁 Training Q-Learning Agent...")
    q_agent = train_q_agent()
    print("✅ Training complete")

    # 3 environments
    envs = [
        make_env(),  # Heuristic
        make_env(),  # Q-learning
        make_env()   # Hybrid
    ]

    titles = [
        "Heuristic Agent",
        "Q-Learning Agent",
        "Hybrid Agent (AgentX)"
    ]

    renderer = SideBySideRenderer(envs, titles)

    steps = [0, 0, 0]
    rewards = [0.0, 0.0, 0.0]
    finished = [False, False, False]

    while not all(finished):
        # -------- Heuristic --------
        if not finished[0]:
            a0 = heuristic_action(envs[0])
            _, r0, d0 = envs[0].step(a0)
            steps[0] += 1
            rewards[0] += r0
            finished[0] = d0

        # -------- Q-learning --------
        if not finished[1]:
            s1 = envs[1]._state()
            a1 = np.argmax(q_agent.Q[s1])
            _, r1, d1 = envs[1].step(a1)
            steps[1] += 1
            rewards[1] += r1
            finished[1] = d1

        # -------- Hybrid --------
        if not finished[2]:
            a2 = hybrid_action(envs[2], q_agent)
            _, r2, d2 = envs[2].step(a2)
            steps[2] += 1
            rewards[2] += r2
            finished[2] = d2

        renderer.draw(
            steps=steps,
            rewards=rewards,
            finished=finished
        )

        time.sleep(0.25)

    print("\n🏁 FINAL RESULTS")
    print(f"Heuristic → Steps: {steps[0]}, Reward: {round(rewards[0], 2)}")
    print(f"Q-Learning → Steps: {steps[1]}, Reward: {round(rewards[1], 2)}")
    print(f"Hybrid → Steps: {steps[2]}, Reward: {round(rewards[2], 2)}")

# --------------------------------
# MAIN
# --------------------------------
if __name__ == "__main__":
    run()
