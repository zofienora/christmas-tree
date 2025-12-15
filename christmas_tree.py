import os
import time
import random

RESET = "\033[0m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
BLUE = "\033[94m"

colors = [RED, YELLOW, BLUE]

tree = [
    "        *",
    "       ***",
    "      **o**",
    "     **o*o**",
    "    **o***o**",
    "        |"
]

def clear():
    os.system("cls" if os.name == "nt" else "clear")

while True:
    clear()

    for line in tree:
        colored_line = ""
        for char in line:
            if char == "o":
                colored_line += random.choice(colors) + "o" + RESET
            elif char == "*":
                colored_line += GREEN + "*" + RESET
            else:
                colored_line += char

        print(colored_line)

    time.sleep(0.5)