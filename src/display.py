### Attempting to my a proper GUI for the project

import tkinter as tk
import numpy as np
import time
import random

WARD_COLORS = {

    "ICU":"#F2B446",
    "ER": "#EFF246",
    "Oncology": "#128C1D",
    "Burn Ward": "#A254DE",
    "Surgical Ward": "#EC63E1",
    "Maternity Ward": "#5A95B0",
    "Hematology": "#E37C40",
    "Pediatric Ward": "#98F527",
    "Medical Ward": "#94BE1D",
    "General Ward": "#C93322",
    "Admissions": "#A69897",
    "Isolation Ward": "#B2CDD9"
}

# Cell 
class Cell:
    # simple definition of a cell in the maze, including x,y, and if it is a wall.
    def __init__(self, x, y, is_wall=False):
        self.x = x
        self.y = y
        self.is_wall = is_wall

    # comparison function
    def __lt__(self, other): 
        return self.f < other.f

class maze_class: 
    # 49x49 maze from 49x49gridmazematrix.txt
# Importing from a file did not work reliably, so hardcoding the maze data here.
# 0 = path, 1 = wall
    maze_data = []

    startposition = (0,0) # place holder position to be passed through when FindPath calls the maze_class
    route = [] # place holder for the route to be passed through when FindPath calls the maze_class

    def __init__(self, root, maze_file):
        # saving variables to the self
        self.root = root
        self.maze = maze_file
        
        # getting rows and columns
        self.rows = len(maze_file)
        self.cols = len(maze_file[0])

        ## agent starting position
        self.agent_pos = maze_class.startposition 

        # creating cell grid
        self.cells = [[Cell(x, y, maze_file[x][y] == 1) for y in range(self.cols)] for x in range(self.rows)]

        # setting up the canvase
        self.cell_size = 17 # the size of each square
        self.canvas = tk.Canvas(root, width=self.cols * self.cell_size, height=self.rows * self.cell_size, bg='white')
        self.canvas.pack()

        self.draw_maze()
    
    # drawing the maze, adding colors for walls.
    def draw_maze(self): 
        for x in range(self.rows): 
            for y in range(self.cols): 
                color = 'maroon' if self.maze[x][y] == 1 else 'white'
                self.canvas.create_rectangle(y * self.cell_size, x * self.cell_size,
                            (y + 1) * self.cell_size, (x + 1) * self.cell_size, fill=color)
                
    def close_gui(self, event=None):
        self.root.destroy()

    def move_agent(self, event=None):
        for path, wardName in maze_class.route:

            color = WARD_COLORS.get(wardName, "black")  # default fallback

            for position in path:
                self.canvas.create_rectangle(
                    position[1] * self.cell_size,
                    position[0] * self.cell_size,
                    (position[1] + 1) * self.cell_size,
                    (position[0] + 1) * self.cell_size,
                    fill=color,
                    tags= ("agent","path")
                )
                time.sleep(0.1)
                self.root.update()

            time.sleep(2.25)

            self.canvas.delete("path")
            self.root.update()

    def run_maze():
        # setting the root and title
        root = tk.Tk()
        root.title("Maze Visualization")

        # running the maze
        app = maze_class(root, maze_class.maze_data)
        root.bind("<KeyPress>", app.move_agent)
        root.bind("q", app.close_gui)

        root.mainloop()


