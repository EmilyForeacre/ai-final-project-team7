### Code here soon lol
# This should contain the A* or Dijkstra's algorithm implementation for pathfinding.
#imports
import sys


# Ethan working on A*/Dijkstra's algorithm


# Paul working on file importing and reading


inputfile = sys.argv[1]

try: 
    with open(inputfile, "r") as f:
        for line in f:
            # Process each line of the file
            print(line.strip())
except FileNotFoundError:
    print("File not found. Please ensure the file exists.")