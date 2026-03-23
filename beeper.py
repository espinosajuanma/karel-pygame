import pygame

red = (255, 0, 0)
black = (0, 0, 0)

class Beeper:
	def __init__(self, x, y, size=40):
		self.x = x
		self.y = y
		self.size = size
		self.color = red
		
	def draw(self, screen, count=1, font=None):
		half = self.size / 2
		full = self.size
		points = [(half, 0), (full, half), (half, full), (0, half)]
		moved_points = [
			(px + self.x * self.size, py + self.y * self.size) 
			for px, py in points
		]
		pygame.draw.polygon(screen, self.color, moved_points)

		if count > 1 and font:
			text = font.render(str(count), True, black)
			text_rect = text.get_rect(center=(
				self.x * self.size + half, 
				self.y * self.size + half
			))
			screen.blit(text, text_rect)