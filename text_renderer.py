import os
import time

def clear():
    os.system("clear")

def render_env(env, delay=0.3):
    clear()
    env.render()
    time.sleep(delay)
