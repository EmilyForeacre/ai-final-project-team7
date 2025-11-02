### Code here soon lol
# This should contain the A* or Dijkstra's algorithm implementation for pathfinding.
#imports
import sys


# Ethan working on A*/Dijkstra's algorithm

def algorithm_select(algo):
    if algo == "A*":
        print("A* algorithm selected")
    elif algo == "Dijkstra":
        print("Dijkstra's algorithm selected")
    else:
        print("Invalid algorithm selected")

inputfile = sys.argv[1]

try: 

    with open(inputfile, "r") as f:
        aglorithm = f.readline().strip()
        start_location = f.readline().strip()
        delivery_locations = f.readline().strip().split(',')

        print(algorithm_select(aglorithm))

except FileNotFoundError:
    print("File not found. Please ensure the file exists.")



