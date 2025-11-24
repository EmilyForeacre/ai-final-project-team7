## GROUP 7 FINAL PRESENTATION CODE
## 18 NOVEMBER 2025
## CSC 362
## PAUL ANDERSON, EMILY FOREACRE, ETHAN LAMPONE

## ALL IMPORTS NEEDED FOR THE MAIN FILE *******
### -----------------------------------------------------
import sys # FOR FILE INPUT READING
import heapq # TO STORE LOCATION OF BOTH ALGORITHMS
from AStar_Alg import AStar # IMPORT A* TO USE FUNCTIONS WITHIN THE CLASS
from Dijkstra_Alg import Dijkstra # IMPORT DIJKSTRA TO USE FUNCTIONS WITHIN THE CLASS
from ward_coords import ward_coords # IMPORT VARIABLES
from display import maze_class # IMPORT MAZE DATA for GUI purposes
import time 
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
def locaPriority(delivery_loca, start_location):
    # Sort delivery locations based on ward priority
    
    # Store current priority of start location
    currprio = 0
    ward = ""

    for loc in delivery_loca:
        if loc == start_location:
            currprio = ward_priority.get(loc, 0)
            ward = loc
            ward_priority[loc] = 6  # Highest priority for start location

    sorted_locations = sorted(delivery_loca, key=lambda loc: ward_priority.get(loc, 0), reverse=True)

    ward_priority[ward] = currprio  # Restore original priority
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

    gui = True
    start_coord, targets = get_coordinates(start_pos, delivery_loca, coordinates)
    current = start_coord
    maze_class.startposition = start_coord  # Set the agent's starting position for GUI
    completed = []
    failed = []

    # IF THERE IS AN UNKNOWN DELIVERY LOCATION, REMOVE PRIOR TO FINDING PATHS.
    for i in delivery_loca:
        if i not in coordinates:
            print(f"Unknown delivery location {i}. Removing ...")
            time.sleep(1.05)
            failed.append(i)

    if algo != "A*" and algo != "Dijkstra": # CONDITION FOR MISSING ALGORITHM 
        print("WARNING: Algorithm is not valid. Please set a valid algorithm (A* or Dijkstra)")
        sys.exit(1)

    if not start_pos: # CONDITION FOR MISSING STARTING LOCATION
        print("WARNING: No starting position detected. Please set a valid starting position.")
        sys.exit(1)

    if start_pos not in ward_priority: # CONDITION FOR UNVALID STARTING LOCATION
        print("WARNING: Starting position does not exist. Set a valid starting position.")
        print("Suggestions: Admissions, ER, etc.")
        sys.exit(1)

    def name(c): 
        return coord_to_name(c, coordinates)
    
    # A* algorithm selection
    if algo == "A*": 
        print("A* algorithm has been selected!")
        algo_select = AStar(maze)

        # CHECKS FOR ANY DUPLICATES --> REMOVES IF THERE IS ANY
        duplicate_check(delivery_loca, start_pos, coordinates, targets)
        # for each target in the delivery locations, find the path from current to target

        for target in targets:

             # FOR EACH TARGET IN DELIVERY LOCATIONS, FIND PATH FROM CURRENT --> TARGET
            print(f"Finding a path from {name(current)} to {name(target)}")
            time.sleep(2.5)
            path = algo_select.find_path(current, target)

            # IF THERE IS NO PATH TO A CERTAIN LOCATION, STATE IN CONSOLE
            if not path:
                print(f"FAILURE: Was unable to reach {name(target)}.")
                failed.append(target)
                continue

            print(f"A path has been found in {len(path)} steps!")
            time.sleep(1)
            # change the current position for next target to current
            current = target
            completed.append(target)

        # IF FAILED PATHS == TARGETS --> GUI IS FALSE AND WONT SHOW AT ALL.
        if targets == failed:
                gui = False

        if gui:
            maze_class.route = []

            for target in completed:
                wardName = name(target)
                maze_class.route.append((algo_select.pathing.pop(0), wardName))
            
            maze_class.run_maze() # RUNS THE MAZE GUI UPON COMPLETION OF A* ALGORITHM

    # Dijkstra's algorithm selection
    elif algo == "Dijkstra":

        print("Dijkstra's algorithm has been selected!")
        algo_select = Dijkstra(maze)
        time.sleep(1.05)

        duplicate_check(delivery_loca, start_pos, coordinates, targets)

        # for each target in the delivery locations, find the path from current to target
        for target in targets:

            print(f"Finding a path from {name(current)} to {name(target)}")
            time.sleep(2.0)
            path = algo_select.find_path(current,target)
            
            if not path:
                print(f"FAILURE: Was unable to reach {name(target)}.")
                failed.append(target)
                time.sleep(0.55)
                continue

            print(f"A path has been found in {len(path)} steps!")
            time.sleep(1.15)
            #change the current position for next target to current
            current = target
            completed.append(target)

        if targets == failed:
                gui = False
 
        if gui:
            maze_class.route = []
        
            for target in completed:
                wardName = name(target)
                maze_class.route.append((algo_select.pathing.pop(0), wardName))
            
            maze_class.run_maze() # RUNS THE MAZE GUI UPON COMPLETION OF DIJKSTRA ALGORITHM

    if not completed:
        print("TOTAL FAILURE: Robot could not complete ANY deliveries.\n")
        print("Unreachable wards:")
        for f in failed:
            print(" -", name(f))
        sys.exit(1)

    if failed:
        print("WARNING: Some wards were unreachable and/or unknown:")
        for f in failed:
            print(" -", name(f))
    else:
        print("SUCCESS: All deliveries completed.")
       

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
                delivery_locations = locaPriority(delivery_locations, start_location)
                return algorithm, start_location, delivery_locations
                # for now, simply call the algorithm_select function and print the algorithm selected)
                ## algorithm_select(algorithm, start_location, delivery_locations, coordinates)

            except Exception as e:
                print(f"An error occurred while reading the file: {e}")
                sys.exit(1)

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

def duplicate_check(delivery_loc, start_pos, coordinates, targets):
    for i in delivery_loc:
        if start_pos == i:
            same_loc = coordinates.get(start_pos)
            print(f"{start_pos} in list of delivery locations. Delivering and removing ...")
            time.sleep(1.05)
        if coordinates[start_pos] in targets:
            targets.remove(same_loc)
            time.sleep(1.05)

# get_ward_name fuction returns the name of the ward associated with the coord 11/10/2025
def get_ward_name(coord, coordinates):
    for name, c in coordinates.items():
        if c == coord:
            return name
        return str(coord)
    
def coord_to_name(coord, coordinates):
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
    maze_class.maze_data = maze
    algorithm_select(algorithm, start_location, delivery_locations, ward_coords, maze)

## ---------------------------------------------------

if __name__ == "__main__":
    input_file = sys.argv[1] # INPUT FILE
    map_file_path = sys.argv[2] # MAZE FILE
    ## coordinates = ward_coords # WARD COORDINATES FROM "ward_coords.py"
    # ward_priority = locaPriority(ward_priority) **** CHECK!!!!! ******
    main() # MAIN FUNCTION

