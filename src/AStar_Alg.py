## THIS PYTHON FILE WILL BE WHERE WE CREATE THE A* ALGORITHM. WE WILL IMPORT
## IT INTO THE MAIN FILE AT THE VERY BEGINNING

import heapq

class AStar:

    pathing = [] # LIST TO STORE PATH FOR GUI PURPOSES

    def __init__(self, maze): # MAZE W/ ROWS AND COLUMNS
        self.maze = maze
        self.rows = len(maze)
        self.cols = len(maze[0])

    def heuristic(self, start, goal): # HEURISTIC FUNCTION (MANHATTAN)
        
        return (abs(start[0] - goal[0]) + abs(start[1] - goal[1]))
    
    def get_neighbors(self, node):

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)] # ONLY HORIZONTAL DIRECTIONS
        neighbors = [] # EMPTY NEIGHBOR LIST
        for dx, dy in directions: # ITERATE THROUGH EACH DIRECTION
            neighbor = (node[0] + dx, node[1] + dy)
            if self.maze:
                # CHECKING GRID BOUNDARIES
                if (0 <= neighbor[0] < len(self.maze) and # NOT GOING OUT OF BOUNDS IN ROWS
                    0 <= neighbor[1] < len(self.maze[0]) and # NOT GOING OUT OF BOUNDS IN COLUMNS
                    self.maze[neighbor[0]][neighbor[1]] != 1): # NOT GOING TO HIT A WALL
                    neighbors.append(neighbor) # APPEND THE NEW NEIGHBOR
            else:
                neighbors.append(neighbor)

        return neighbors

    def find_path(self, start, goal): # FIND PATH FUNCTION (MAIN FUNCTION)

        open_set = []
        heapq.heappush(open_set, (0,start))

        visited = {}
        g_score = {start:0}
        f_score = {start: self.heuristic(start,goal)}
        closed_set = set()

        while open_set:
            _, current = heapq.heappop(open_set)

            if current in closed_set:
                continue
            closed_set.add(current)

            if current == goal:
                AStar.pathing.append(self.reconstruct_path(visited, current))
                return self.reconstruct_path(visited, current)
            
            for neighbor in self.get_neighbors(current):

                new_g = g_score[current] + 1

                if new_g < g_score.get(neighbor, float('inf')):
                    visited[neighbor] = current
                    g_score[neighbor] = new_g
                    f_score[neighbor] = new_g + self.heuristic(neighbor, goal)
                    heapq.heappush(open_set, (f_score[neighbor], neighbor))

        return None # IF NO PATH IS FOUND, RETURN NONE
    
    def reconstruct_path(self, came_from, current): # PATH TO RECONSTRUCT THE PATH FROM GOAL --> START
        """Reconstructs path from goal to start."""
        path = [current]
        while current in came_from:
            current = came_from[current]
            path.append(current)
        path.reverse()
        return path

              


