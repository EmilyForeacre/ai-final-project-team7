## THIS PYTHON FILE WILL BE WHERE WE CREATE THE A* ALGORITHM. WE WILL IMPORT
## IT INTO THE MAIN FILE AT THE VERY BEGINNING

import heapq

class AStar:
    def __init__(self, start_coord, coords, grid=None):
        self.start_coord = start_coord
        self.coords = coords

    def heuristic(self, pos):
        return (abs(pos[0] - self.goal_pos[0]) + abs(pos[1] - self.goal_pos[1]))
    
    def get_neighbors(self, node):
        directions = [(0,1), (1,0), (-1,0), (0,-1)] # ONLY HORIZONTAL MOVEMENTS