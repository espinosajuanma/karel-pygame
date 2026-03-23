import pygame

white = (255, 255, 255)
gray = (200, 200, 200)

class World:
	def __init__(self, row, col, cell_size):
		self.row = row
		self.col = col
		self.cell_size = cell_size
		self.color = white
		self.line_color = gray

	def draw(self, screen):
		screen.fill(self.color)
		width = self.col * self.cell_size
		height = self.row * self.cell_size
		for c in range(self.col + 1):
			x = c * self.cell_size
			pygame.draw.line(screen, self.line_color, (x, 0), (x, height))
		for r in range(self.row + 1):
			y = r * self.cell_size
			pygame.draw.line(screen, self.line_color, (0, y), (width, y))