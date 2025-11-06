## GROUP 8 FINAL PRESENTATION CODE
## 18 NOVEMBER 2025
## CSC 362
## PAUL ANDERSON, EMILY FOREACRE, ETHAN LAMPONE

import sys
import heapq
from AStar_Alg import AStar
from Dijkstra_Alg import Dijkstra

# Ethan working on A*/Dijkstra's algorithm

def inputcleanup(line):    # Cleans up the input line by removing unnecessary text
    if "Delivery algorithm:" in line: #if the line contains "Delivery algorithm:", remove that part and return the algorithm name
        return line.replace("Delivery algorithm:", "").strip()
    elif "Start location:" in line: #if the line contains "Start location:", remove that part and return the start location
        return line.replace("Start location:", "").strip()
    elif "Delivery locations:" in line: #if the line contains "Delivery locations:", remove that part and return a list of delivery locations
        locations = line.replace("Delivery locations:", "").strip()
        return [loc.strip() for loc in locations.split(',')]
    else:
        raise ValueError("Invalid input line format")

def algorithm_select(algo, start_pos, delivery_loca):
    if algo == "A*":
        print("A* algorithm selected")
        a_star = AStar(start_pos, delivery_loca)
    elif algo == "Dijkstra":
        print("Dijkstra's algorithm selected")
        dijkstra = Dijkstra(start_pos, delivery_loca)
    else:
        print("Invalid algorithm selected")

# Reading the input of a file given 1 argument from the command prompt
# said arguement is going to be inputfile.txt
# When running the command for this file, it will be: python FindPath.py inputfile.txt
inputfile = sys.argv[1]

# Try-except block for file reading and error handling
try: 
    with open(inputfile, "r") as f:
        try: 
            # Reading the files to get the algorithm, start location, and delivery locations
            # additionally, calling the function inputcleanup to clean the input lines into necessary formats
            algorithm = inputcleanup(f.readline())
            start_location = inputcleanup(f.readline())
            delivery_locations = inputcleanup(f.readline())

            # for now, simply call the algorithm_select function and print the algorithm selected)
            print(algorithm_select(algorithm, start_location, delivery_locations))

        except Exception as e:
            print(f"An error occurred while reading the file: {e}")

except FileNotFoundError:
    print("File not found. Please ensure the file exists.")

## READING IN THE MAP WE CREATED

map_file_path = "49x49gridmazematrix.txt"

try:
    with open(map_file_path, 'r', encoding='utf-8') as file:
        content = file.read()
except FileNotFoundError:
    print(f"Error: The map '{map_file_path}' was not found.")
except Exception as e:
    print(f"An error has occured: {e}")

def path_finding():
    pass

class FindPath:
    def __init(self, start, maze):
        self.start = start
        self.maze = maze

        self.rows = len(maze)
        self.cols = len(maze[0])

        


