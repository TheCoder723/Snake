import random, pygame, settings
from pygame.math import Vector2

class FRUIT:
	def __init__(self):
		self.randomize()

	def draw_fruit(self):
		fruit_rect = pygame.Rect(int(self.pos.x * settings.cell_size),int(self.pos.y * settings.cell_size),settings.cell_size,settings.cell_size)
		settings.screen.blit(settings.apple,fruit_rect)
		#pygame.draw.rect(screen,(126,166,114),fruit_rect)

	def randomize(self):
		self.x = random.randint(0,settings.cell_number - 1)
		self.y = random.randint(0,settings.cell_number - 1)
		self.pos = Vector2(self.x,self.y)