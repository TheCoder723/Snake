import pygame

cell_size = 40
cell_number = 20
screen_size = cell_number * cell_size

screen = pygame.display.set_mode((screen_size, screen_size))
apple = pygame.image.load('Graphics/apple.png').convert_alpha()


pygame.font.init()

game_font = pygame.font.Font('Font/PoetsenOne-Regular.ttf', 25)
title_font = pygame.font.Font('Font/PoetsenOne-Regular.ttf', 50)

playing_game = False
main_menu = True
game_over = False