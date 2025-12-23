from Maze import Maze
from MazeUI import MazeUI

if __name__ == "__main__":
	maze = Maze(5,10)
	maze.Generate()

	mazeUI = MazeUI(maze)
	mazeUI.draw()