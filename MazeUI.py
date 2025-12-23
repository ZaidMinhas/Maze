
class MazeUI:
	def __init__(self, maze, sym = "##"):
		self.maze = maze

		self.rows = maze.rows
		self.cols = maze.cols
		self.board = [[NodeUI(maze.board[row][col]) for col in range(self.cols)] for row in range(self.rows)]

		self.sym = sym

	def draw(self):
		output = ""
		output += "#"*((self.cols)*2 + 1) + "\n"

		for row in range(self.rows):
			for i in range(2):
				line = "#"
				for col in range(self.cols):
					line += self.board[row][col].cell[i]
				output += line + "\n"

		output = output.replace("#", self.sym)
		output = output.replace(" ", " "*len(self.sym))
		print(output)

class NodeUI:
    def __init__(self, node):
        self.node = node

        self.cell = [" #", "##"]

        if self.node.neighbors[(0,1)] is not None:
            self.cell[0] = "  "

        if self.node.neighbors[(1,0)] is not None:
            self.cell[1] = " #"
