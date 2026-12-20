import pygame, settings

class Gui:
    def __init__(self):
        pass
    def main_menu(self):
        self.nibbles_text = settings.game_font.render("Nibbles", True, "#9ab7cb")
        self.text_rect = self.nibbles_text.get_rect(center=(settings.screen_size-(settings.screen_size/2), (settings.screen_size/5)))
        settings.screen.blit(self.nibbles_text, self.text_rect)