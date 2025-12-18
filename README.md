🧠 AgentX – Multi-Agent Reinforcement Learning System

AgentX is a multi-agent reinforcement learning framework designed to compare, visualize, and analyze different decision-making strategies under identical environmental conditions.
The project demonstrates learning-based, rule-based, and hybrid intelligence through real-time visualization and performance metrics.

📌 Problem Statement

Most reinforcement learning systems focus on training a single agent, making it difficult to compare how different decision strategies behave in the same environment.
AgentX addresses this by enabling a side-by-side comparison of multiple agents operating simultaneously in an identical GridWorld environment.

🎯 Project Objectives

Compare Q-Learning, Heuristic, and Hybrid agents fairly

Visualize agent behavior side-by-side in real time

Measure performance using steps, rewards, and finish order

Demonstrate multi-agent interaction and emergent behavior

Build an explainable reinforcement learning system

🏗️ System Architecture

AgentX consists of five core components:

1️⃣ Environment Layer

GridWorld environment with fixed maze, start, and goal

Identical obstacles for all agents

Generates states, rewards, and transitions

2️⃣ Agent Layer (Multi-Agent Core)

Q-Learning Agent – learns optimal actions using a Q-table

Heuristic Agent – follows predefined movement rules

Hybrid Agent – switches between learning and heuristics

3️⃣ Interaction Loop

Agents observe state

Select actions independently

Receive reward and next state

4️⃣ Metrics & Logger

Tracks steps taken

Accumulates rewards

Records finish order

5️⃣ Visualization Engine

Side-by-side agent movement

Live metrics display

Emergent behavior observation

⚙️ Algorithms Used
🔵 Q-Learning Agent

Uses a Q-table to store state-action values

Learns from reward feedback using Bellman updates

Applies ε-greedy policy for exploration and exploitation

🟡 Heuristic Agent

Rule-based decision making

Uses movement priority logic

Employs minimal memory to avoid oscillation

Does not learn from experience

🟣 Hybrid Agent

Combines Q-Learning and heuristics

Uses learned policy when confident

Falls back to heuristic rules when uncertain

🔄 Functional Flow (Compact)

Environment initializes the state

Agents independently select actions

Environment updates state and reward

Metrics are logged per agent

Visualization renders updated positions

Process repeats until all agents reach the goal

📊 Results & Observations

Q-Learning Agent reaches the goal fastest after training

Heuristic Agent is stable but inefficient

Hybrid Agent balances adaptability and reliability

Different behaviors emerge despite identical environments

🧪 Proof of Concept

Side-by-side visualization of agents

Real-time step and reward counters

Clear demonstration of emergent behavior

Suitable for academic and research evaluation

▶️ How to Run the Project
python main.py


Ensure Python 3.x is installed along with required libraries such as numpy and matplotlib.

📂 Project Structure
agentx_gamified_rl/
│
├── env/
│   └── env.py              # GridWorld environment
│
├── agents/
│   └── qlearn.py           # Q-Learning agent
│
├── renderer/
│   └── side_by_side_renderer.py
│
├── main.py                 # Main execution script
└── README.md

🚀 Future Enhancements

Deep Q-Networks (DQN)

Larger and dynamic environments

Cooperative or competitive agents

Real-world simulations

🎓 Key Learning Outcomes

Understanding reinforcement learning fundamentals

Multi-agent system design

Explainable AI through visualization

Performance evaluation of decision strategies

🏁 Conclusion

AgentX demonstrates how learning-based, rule-based, and hybrid agents behave differently in the same environment.
The project highlights the importance of interpretability, adaptability, and comparative analysis in intelligent systems# agentx-gamified-rl
