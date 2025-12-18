import numpy as np

MAZE_1 = np.array([
    [0,0,0,1,0],
    [1,1,0,1,0],
    [0,0,0,0,0],
    [0,1,1,1,1],
    [0,0,0,0,0],
])

MAZE_2 = np.array([
    [0,1,0,0,0],
    [0,1,0,1,0],
    [0,1,0,1,0],
    [0,0,0,1,0],
    [1,1,0,0,0],
])

MAZE_3 = np.random.choice([0,1], size=(5,5), p=[0.8,0.2])  # random maze
MAZES = [MAZE_1, MAZE_2, MAZE_3]
