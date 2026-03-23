import pygame

orientation = "EAST" 
blue = (50, 50, 255)

class Karel:
	def __init__(self, x, y, size):
		self.x = x
		self.y = y
		self.orientation = orientation
		self.beepers_amount = 0
		self.color = blue
		self.size = size

	def move(self, max_x, max_y):
		match self.orientation:
			case "EAST":
				self.x += 1
			case "WEST":
				self.x -= 1
			case "NORTH":
				self.y -= 1
			case "SOUTH":
				self.y += 1

		# World limits
		self.x = max(0, min(self.x, max_x))
		self.y = max(0, min(self.y, max_y))

	def turn_left(self):
		match self.orientation:
			case "EAST":
				self.orientation = "NORTH"
			case "WEST":
				self.orientation = "SOUTH"
			case "NORTH":
				self.orientation = "WEST"
			case "SOUTH":
				self.orientation = "EAST"

	def pick_beeper(self):
		self.beepers_amount += 1

	def drop_beeper(self):
		self.beepers_amount -= 1
	
	def print(self):
		print(f"Karel Coordinates [{self.orientation}][{self.x},{self.y}]. Beeper Backpack [{self.beepers_amount}]")

	def draw(self, screen):
		points = []
		match self.orientation:
			case "EAST":
				points = [(0,0), (0,40), (40,20)]
			case "WEST":
				points = [(0,20), (40,0), (40,40)]
			case "NORTH":
				points = [(20,0), (0,40), (40,40)]
			case "SOUTH":
				points = [(0,0), (40,0), (20,40)]
		moved_points = [(px + self.x * self.size, py + self.y * self.size) for px, py in points]
		pygame.draw.polygon(screen, self.color, moved_points)