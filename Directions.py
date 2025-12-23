import random

def GetRandomDirections():
		dirs = [(1,0), (-1,0), (0,1), (0,-1)]
		random.shuffle(dirs)
		return dirs

def InvertDir(dir):
	return (-dir[0], -dir[1])

def ShiftPos(pos, dir):
	row = pos[0] + dir[0]
	col = pos[1] + dir[1]
	return (row, col)
