## THIS PYTHON FILE WILL BE WHERE WE CREATE THE A* ALGORITHM. WE WILL IMPORT
## IT INTO THE MAIN FILE AT THE VERY BEGINNING

import heapq

class AStar:
    def __init__(self, start_coord, coords, grid=None):
        self.start_coord = start_coord
        self.coords = list(coords)

    def heuristic(self, start, goal):
        return (abs(self.start[0] - self.goal[0]) + abs(self.start[1] - self.goal[1]))
    
    def get_neighbors(self, coord):
        x,y = coord
        directions = [(0,1), (1,0), (-1,0), (0,-1)] # ONLY HORIZONTAL MOVEMENTS
        neighbors = [] # EMPTY NEIGHBORS LIST
        for dx, dy in directions: 
            new_x, new_y = x + dx, y + dy
            neighbor = (new_x, new_y)

            if (0 <= neighbor[0] < len(self.grid) and
                    0 <= neighbor[1] < len(self.grid[0]) and
                    self.grid[neighbor[0]][neighbor[1]] != 1):  # 1 = obstacle
                    neighbors.append(neighbor)

            else:
                 neighbors.append(neighbor)
        return neighbors

    def find_path(self, maze): ## THIS FUNCTION RUNS THE A* ALGORITHM
         
         start_set = []
         heapq.heappush(start_set, (0,self.start))
         path = {}

         g_score = {self.start: 0}
         f_score = {self.start:0}

         while start_set:
              pass 
              ## add more later

