import pickle
from env.env import GridWorld
from agents.qlearn import q_learning

WALLS = {(1,1),(1,2),(1,3),(4,4),(5,1),(5,2),(5,3)}

personalities = ["safe", "greedy", "speed", "balanced"]

for p in personalities:
    print(f"\nTraining {p.upper()} AgentX...\n")

    env = GridWorld(
        height=8,
        width=8,
        start=(7,0),
        goal=(0,7),
        walls=WALLS,
        treasure=True,
        personality=p
    )

    Q, _ = q_learning(
        env,
        episodes=8000,        # longer training
        alpha=0.1,
        gamma=0.98,
        eps_start=1.0,
        eps_end=0.1,
        eps_decay=0.999       # slower decay
    )

    with open(f"{p}_policy.pkl","wb") as f:
        pickle.dump(Q, f)

    print(f"✔ Saved → {p}_policy.pkl")
