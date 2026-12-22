import pygame, fruit, snake, sys, settings, gui
from pygame.math import Vector2

class MAIN:
	def __init__(self):
		self.snake = snake.SNAKE()
		self.fruit = fruit.FRUIT()

	def update(self):
		self.snake.move_snake()
		self.check_collision()
		self.check_fail()

	def draw_elements(self):
		self.draw_grass()
		self.fruit.draw_fruit()
		self.snake.draw_snake()
		self.draw_score()

	def check_collision(self):
		if self.fruit.pos == self.snake.body[0]:
			self.fruit.randomize()
			self.snake.add_block()
			self.snake.play_crunch_sound()

		for block in self.snake.body[1:]:
			if block == self.fruit.pos:
				self.fruit.randomize()

	def check_fail(self):
		global cause_of_death
		if not 0 <= self.snake.body[0].x < settings.cell_number or not 0 <= self.snake.body[0].y < settings.cell_number:
			self.game_over()
			cause_of_death = "wall"			

		for block in self.snake.body[1:]:
			if block == self.snake.body[0]:
				self.game_over()
				cause_of_death = "self"
		
	def game_over(self):
		self.snake.reset()
		settings.playing_game = False
		settings.game_over = True

	def draw_grass(self):
		grass_color = (167,209,61)
		for row in range(settings.cell_number):
			if row % 2 == 0: 
				for col in range(settings.cell_number):
					if col % 2 == 0:
						grass_rect = pygame.Rect(col * settings.cell_size,row * settings.cell_size,settings.cell_size,settings.cell_size)
						pygame.draw.rect(settings.screen,grass_color,grass_rect)
			else:
				for col in range(settings.cell_number):
					if col % 2 != 0:
						grass_rect = pygame.Rect(col * settings.cell_size,row * settings.cell_size,settings.cell_size,settings.cell_size)
						pygame.draw.rect(settings.screen,grass_color,grass_rect)			

	def draw_score(self):
		score_text = str(len(self.snake.body) - 3)
		score_surface = settings.game_font.render(score_text,True,(56,74,12))
		score_x = int(settings.cell_size * settings.cell_number - 60)
		score_y = int(settings.cell_size * settings.cell_number - 40)
		score_rect = score_surface.get_rect(center = (score_x,score_y))
		apple_rect = settings.apple.get_rect(midright = (score_rect.left,score_rect.centery))
		bg_rect = pygame.Rect(apple_rect.left,apple_rect.top,apple_rect.width + score_rect.width + 6,apple_rect.height)

		pygame.draw.rect(settings.screen,(167,209,61),bg_rect)
		settings.screen.blit(score_surface,score_rect)
		settings.screen.blit(settings.apple,apple_rect)
		pygame.draw.rect(settings.screen,(56,74,12),bg_rect,2)

pygame.mixer.pre_init(44100,-16,2,512)
pygame.init()
clock = pygame.time.Clock()

SCREEN_UPDATE = pygame.USEREVENT
pygame.time.set_timer(SCREEN_UPDATE,150)

main_game = MAIN()
user_interface = gui.Gui()

cause_of_death = ""

while True:

	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			pygame.quit()
			sys.exit()

		if settings.playing_game:
			if event.type == SCREEN_UPDATE:
				main_game.update()
			if event.type == pygame.KEYDOWN:
				if event.key == pygame.K_UP:
					if main_game.snake.direction.y != 1:
						main_game.snake.direction = Vector2(0,-1)
				if event.key == pygame.K_RIGHT:
					if main_game.snake.direction.x != -1:
						main_game.snake.direction = Vector2(1,0)
				if event.key == pygame.K_DOWN:
					if main_game.snake.direction.y != -1:
						main_game.snake.direction = Vector2(0,1)
				if main_game.snake.direction != Vector2(0,0):
					if event.key == pygame.K_LEFT:
						if main_game.snake.direction.x != 1:
							main_game.snake.direction = Vector2(-1,0)

	if settings.playing_game:
		settings.screen.fill((175,215,70))
		main_game.draw_elements()

	elif settings.main_menu:
		settings.screen.fill("#011c2e")
		user_interface.main_menu()
		user_interface.draw()

	elif settings.game_over:
		settings.screen.fill("#011c2e")
		user_interface.game_over(cause_of_death)
		user_interface.draw()

	pygame.display.update()
	clock.tick(60)