## THIS PYTHON FILE WILL BE WHERE WE CREATE THE A* ALGORITHM. WE WILL IMPORT
## IT INTO THE MAIN FILE AT THE VERY BEGINNING

import heapq

class AStar:
    def __init__(self):
        pass

    def heuristic(self, pos):
        return (abs(pos[0] - self.goal_pos[0]) + abs(pos[1] - self.goal_pos[1]))