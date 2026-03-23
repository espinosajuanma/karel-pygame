import pygame
import random
from karel import Karel
from world import World
from beeper import Beeper

CELL_SIZE = 40
GRID_SIZE = 10

# SETUP
pygame.init()
pygame.font.init()
beeper_font = pygame.font.SysFont(None, 24)
screen = pygame.display.set_mode((GRID_SIZE * CELL_SIZE, GRID_SIZE * CELL_SIZE))
clock = pygame.time.Clock()
running = True

karel = Karel(0, 0, CELL_SIZE)
world = World(GRID_SIZE, GRID_SIZE, CELL_SIZE)
beepers = [
	Beeper(random.randint(0, 9),random.randint(0, 9)),
	Beeper(random.randint(0, 9),random.randint(0, 9))
]

# UPDATE
while running:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			running = False

		# Handle Keyboard Events
		if event.type == pygame.KEYDOWN:
			match event.key:
				case pygame.K_m:
					karel.move(9, 9)
				case pygame.K_l:
					karel.turn_left()
				case pygame.K_p:
					for beeper in beepers:
						if beeper.x == karel.x and beeper.y == karel.y:
							karel.pick_beeper()
							beepers.remove(beeper)
							break
				case pygame.K_d:
					if karel.beepers_amount > 0:
						karel.drop_beeper()
						beepers.append(Beeper(karel.x,karel.y))
				case pygame.K_ESCAPE:
					running = False
	
	# Render
	world.draw(screen)
	beeper_counts = {}
	for beeper in beepers:
		pos = (beeper.x, beeper.y)
		beeper_counts[pos] = beeper_counts.get(pos, 0) + 1
		beeper.draw(screen, beeper_counts[pos], beeper_font)
	karel.draw(screen)
	
	# Update
	pygame.display.flip()
	clock.tick(60)

pygame.quit()