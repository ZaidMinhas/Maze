from Directions import *

class Maze:
	def __init__(self, rows, cols):
		self.rows = rows
		self.cols = cols

		self.board = [[Node(row,col) for col in range(self.cols)] for row in range(self.rows)]

	def Generate(self):
		node = self.GetNode(0,0)
		stack = [node]
		node.visited = True
		

		while (len(stack) != 0):
			node = stack[-1]
			foundNeighbor = False
			for dir in GetRandomDirections():
				pos = ShiftPos(node.pos, dir)
				if (self.checkBoundaries(pos)):
					neighborNode = self.GetNode(pos[0], pos[1])
					if (not neighborNode.visited):
						# print("Neighbor found for " + str(node.pos) + " at " + str(pos) + " moving " + str(dir))
						neighborNode.visited = True
						node.neighbors[dir] = neighborNode
						neighborNode.neighbors[InvertDir(dir)] = node
						stack.append(neighborNode)
						foundNeighbor = True
						break

			if (not foundNeighbor):
				# print("No neighbor found for " + str(node.pos))
				stack.pop()

	def GetNode(self, row, col):
		return self.board[row][col]


	def checkBoundaries(self, pos):
		return pos[0] >= 0 and pos[0] < self.rows and pos[1] >= 0 and pos[1] < self.cols

	

class Node:
	def __init__(self, row, col):
		self.pos = (row, col)
		self.visited = False
		self.neighbors = {
			( 1, 0) : None, 
			( -1,0) : None, 
			( 0, 1) : None, 
			( 0,-1) : None
		}

