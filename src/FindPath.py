## GROUP 7 FINAL PRESENTATION CODE
## 18 NOVEMBER 2025
## CSC 362
## PAUL ANDERSON, EMILY FOREACRE, ETHAN LAMPONE

### -----------------------------------------------------
import sys
import heapq
from AStar_Alg import AStar # IMPORT A* TO USE FUNCTIONS WITHIN THE CLASS
from Dijkstra_Alg import Dijkstra # IMPORT DIJKSTRA TO USE FUNCTIONS WITHIN THE CLASS
from ward_coords import ward_coords # IMPORT VARIABLES
from diplay import maze_class # IMPORT MAZE DATA for GUI purposes
### -----------------------------------------------------

# Establishing ward priority dictionary, 5 being highest priority, 1 being lowest priority
ward_priority = {
    "ICU": 5,
    "ER": 5,
    "Oncology": 5,
    "Burn Ward": 5,
    "Surgical Ward": 4,
    "Maternity Ward": 4,
    "Hematology": 3,
    "Pediatric Ward": 3,
    "Medical Ward": 2,
    "General Ward": 2,
    "Admissions": 1,
    "Isolation Ward": 1
}
## -----------------------------------------------------
# FUNCTIONS USED IN MAIN ******
## -----------------------------------------------------

# LocaPriority function sorts delivery locations based on ward priority established by the ward_priority dictionary
def locaPriority(delivery_loca):
    # Sort delivery locations based on ward priority
    sorted_locations = sorted(delivery_loca, key=lambda loc: ward_priority.get(loc, 0), reverse=True)
    return sorted_locations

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

def algorithm_select(algo, start_pos, delivery_loca, coordinates, maze):
    start_coord, targets = get_coordinates(start_pos, delivery_loca,coordinates)
    current = start_coord

    maze_class.startposition = start_coord  # Set the agent's starting position for GUI

    # A* algorithm selection
    if algo == "A*": 
        print("A* algorithm has been selected!")
        algo_select = AStar(maze)
        # for each target in the delivery locations, find the path from current to target
        for target in targets:
            print(f"Finding a path from {current} to {target}")
            
            path = algo_select.find_path(current, target)

            
            ## start_coord, actual_coords = get_coordinates(start_pos, delivery_loca,coordinates)
            ## a_star = AStar(start_coord, actual_coords)

            print(f" A path had been found in ({len(path)}) steps")
            #change the current position for next target to current
            current = target

        # runs the maze GUI upon completetion of A* algorithm

        maze_class.run_maze()

    # Dijkstra's algorithm selection
    elif algo == "Dijkstra":
        print("Dijkstra's algorithm has been selected!")
        algo_select = Dijkstra(maze)
        # for each target in the delivery locations, find the path from current to target
        for target in targets:
            print(f"Finding a path from {current} to {target}")
            
            path = algo_select.find_path(current,target)
            ##start_coord, actual_coords = get_coordinates(start_pos, delivery_loca,coordinates)
            ##dijkstra = Dijkstra(start_coord, actual_coords)

            print(f" A path had been found in ({len(path)}) steps")
            #change the current position for next target to current
            current = target

        # runs the maze GUI upon completetion of Dijkstra's algorithm
        maze_class.route = algo_select.pathing
        maze_class.run_maze()
    
    else: 
        print("Invalid algorithm selected")
        return
    
                         

# Reading the input of a file given 1 argument from the command prompt
# said arguement is going to be inputfile.txt
# When running the command for this file, it will be: python FindPath.py inputfile.txt
# inputfile = sys.argv[1]

# Try-except block for file reading and error handling
def read_input_files(inputfile):
    try: 
        with open(inputfile, "r") as f:
            try: 
                # Reading the files to get the algorithm, start location, and delivery locations
                # additionally, calling the function inputcleanup to clean the input lines into necessary formats
                algorithm = inputcleanup(f.readline())
                start_location = inputcleanup(f.readline())
                delivery_locations = inputcleanup(f.readline())
                delivery_locations = locaPriority(delivery_locations)
                return algorithm, start_location, delivery_locations
                # for now, simply call the algorithm_select function and print the algorithm selected)
                ## algorithm_select(algorithm, start_location, delivery_locations, coordinates)

            except Exception as e:
                print(f"An error occurred while reading the file: {e}")

    except FileNotFoundError:
        print("File not found. Please ensure the file exists.")

## READING IN THE MAP WE CREATED

def read_maze_file(maze):
    try:
        maze_globals = {}
        with open(map_file_path, 'r', encoding='utf-8') as file:
            exec(file.read(), maze_globals)
        return maze_globals['maze'] # RETURN THE MAZE

    except FileNotFoundError:
        print(f"Error: The map '{map_file_path}' was not found.")
        sys.exit(1)
    except Exception as e:
        print(f"An error has occured: {e}")
        sys.exit(1)

    ## return maze # RETURN THE MAZE 
    
# get_ward_name fuction returns the name of the ward associated with the coord 11/10/2025
def get_ward_name(coord, coordinates):
    for name, c in coordinates.items():
        if c == coord:
            return name
        return str(coord)

def get_coordinates(start_location, d_locations, coordinates):
    actual_start = coordinates[start_location] if start_location in coordinates else "Error: Room not found."
    go_to_coordinates = []
    for location in d_locations:
        if location in coordinates:
            go_to_coordinates.append(coordinates[location])
    return actual_start, go_to_coordinates

## ---------------------------------------------------
# MAIN FUNCTION USED TO RUN ALGORITHM
## ---------------------------------------------------

def main():
    algorithm, start_location, delivery_locations = read_input_files(input_file)
    ## lines = read_input_files(input_file, ward_coords)
    maze = read_maze_file(map_file_path)
    algorithm_select(algorithm, start_location, delivery_locations, ward_coords, maze)

    print("testing")

## ---------------------------------------------------

if __name__ == "__main__":
    input_file = sys.argv[1] # INPUT FILE
    map_file_path = "49x49gridmazematrix.txt" # MAZE FILE
    ## coordinates = ward_coords # WARD COORDINATES FROM "ward_coords.py"
    # ward_priority = locaPriority(ward_priority) **** CHECK!!!!! ******
    main() # MAIN FUNCTION

