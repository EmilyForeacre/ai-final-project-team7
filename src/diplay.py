### Attempting to my a proper GUI for the project

import tkinter as tk

class Cell:
    def __init__(self, x, y, is_wall=False):
        self.x = x
        self.y = y
        self.is_wall = is_wall
        self.g = float("inf")
        self.h = 0
        self.f = float("inf")
        self.parent = None


    def __lt__(self, other): 
        return self.f < other.f

class maze: 
    def __init__(self, master, maze_file):
        self.root = root
        self.maze = maze_file
        
        self.rows = len(maze_file)
        self.cols = len(maze_file[0])

        self.cell_size = 30
        self.canvas = tk.Canvas(root, width=self.cols * self.cell_size, height=self.rows * self.cell_size, bg='white')
        self.canvas.pack()

        self.draw_maze()
    
    def draw_maze(self): 
        for x in range(self.rows): 
            for y in range(self.cols): 
                color = 'maroon' if self.maze[x][y] == 1 else 'white'
                self.canvas.create_rectangle(y * self.cell_size, x * self.cell_size, (y + 1) * self.cell_size, (x + 1) * self.cell_size, fill=color)
                if not self.cells[x][y].is_wall:
                    text = f'g={self.cells[x][y].g}\nh={self.cells[x][y].h}'
                    self.canvas.create_text((y + 0.5) * self.cell_size, (x + 0.5) * self.cell_size, font=("Purisa", 12), text=text)

    def reconstruct_path(self, came_from, current):
        while current in came_from:
            current = came_from[current]
            x, y = current
            self.canvas.create_rectangle(y * self.cell_size, x * self.cell_size, (y + 1) * self.cell_size, (x + 1) * self.cell_size, fill='yellow')
            self.canvas.update()
            self.canvas.after(50)


maze_data = "49x49gridmazematrix.txt"

root = tk.Tk()
root.title("Maze Visualization")

app = maze(root, maze_data)

root.mainloop()