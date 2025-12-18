import numpy as np
import random

# Simple safe policy: tries random actions until one works
def choose_action(state):
    return random.randint(0, 3)
