## THIS PYTHON FILE WILL BE WHERE WE CREATE THE DIJKSTRA ALGORITHM. WE WILL IMPORT
## IT INTO THE MAIN FILE AT THE VERY BEGINNING
import heapq

class Dijkstra:

    pathing = []  # List to store the path for GUI purposes

    def __init__(self, maze):
        self.maze = maze
        self.rows = len(maze)
        self.cols = len(maze[0])

    def find_path(self, start, goal):
        
        queue = []
        heapq.heappush(queue, (0,start))
        came_from = {}
        dist = {start: 0}

        while queue:
            cost, current = heapq.heappop(queue)
            
            if current == goal:
                Dijkstra.pathing.append(self.reconstruct_path(came_from,start,goal))  # Store the path for GUI purposes
                return self.reconstruct_path(came_from, start, goal)
                
            x,y = current
            for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)]:
                nx, ny = x+dx, y+dy
                if 0 <= nx < self.rows and 0 <= ny < self.cols and self.maze[nx][ny] != 1:
                    new_cost = cost + 1
                    if (nx, ny) not in dist or new_cost < dist[(nx,ny)]:
                        dist[(nx,ny)] = new_cost
                        heapq.heappush(queue, (new_cost, (nx,ny)))
                        came_from[(nx,ny)] = current
        return []

    def reconstruct_path(self,came_from,start,goal):
        path = []
        current = goal
        while current != start:
            path.append(current)
            current = came_from [current]
        path.append(start)
        path.reverse()
        return path

    def heuristic(self):
        pass
