import pygame, settings, time

class Gui:
    def __init__(self):
        self.text_elements = []
        self.button_elements = []
        self.clicking = False

    def main_menu(self):
        self.add_text("Nibbles", settings.title_font, "#9ab7cb", (settings.screen_size-(settings.screen_size/2), (settings.screen_size/5)))
        self.add_button(((settings.screen_size/2), (settings.screen_size/2)-(settings.screen_size/10)), "1 Player", settings.game_font, "#59e419", "#4981a7", (50, 10), "one_player")

    def game_over(self, type_of_death = ""):
        time.sleep(1.5) # To observe death
        if type_of_death == "wall": # The diffrent ways of dieing
            death_mesage = "You hit the wall to hard."
        elif type_of_death == "self":
            death_mesage = "You ate yourself."
        else:
            death_mesage = "You died... But how?"

        # To display the message
        self.add_text(death_mesage, settings.title_font, "#9ab7cb", (settings.screen_size-(settings.screen_size/2), (settings.screen_size/5)))
        
        if type_of_death == "self": # A little joke :)
            self.add_text("Fun fact:  Snakes are poisonous and venomous.", settings.game_font, "#9ab7cb", (settings.screen_size-(settings.screen_size/2), (settings.screen_size/5)+50))

        # Buttons for what to do next
        self.add_button(((settings.screen_size/2), (settings.screen_size/2)-(settings.screen_size/10)), "1 Player", settings.game_font, "#59e419", "#4981a7", (50, 10), "One player")
        self.add_button(((settings.screen_size/2), (settings.screen_size/2)-(settings.screen_size/10)-60), "Main menu", settings.game_font, "#59e419", "#4981a7", (50, 10), "Main")

    def add_text(self, text, font, colour, center_pos):
        surface = font.render(text, True, colour)
        rect = surface.get_rect(center=center_pos)

        self.text_elements.append((surface, rect))

    def add_button(self, center: tuple, text: str, font: pygame.font, colour: str | tuple, text_colour: str | tuple, padding: tuple, page_id: str, mouse_button: int = 0):
        text_surface = font.render(text, True, text_colour)
        text_rect = text_surface.get_rect(center=center)

        # Padding: (x, y)
        width_x, width_y = font.size(text)
        width_x, width_y = width_x + padding[0], width_y + padding[1]
        button_rect = pygame.Rect(center[0]-(width_x/2), center[1]-(width_y/2), width_x, width_y)
        pygame.draw.rect(settings.screen, colour, button_rect)

        if button_rect.collidepoint(pygame.mouse.get_pos()):
            pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
            if pygame.mouse.get_pressed()[0] and self.clicking == False:
                self.page(page_id)
                self.clicking = True
            elif pygame.mouse.get_pressed()[0] != True:
                self.clicking = False
        else:
            pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)        
        

        self.button_elements.append((text_surface, text_rect))


    def one_player(self):
        settings.main_menu = False
        settings.playing_game = True
    def page(self, page_id: str = "main"):
        page_id.lower()
        if page_id == "main":
            settings.main_menu = True
            settings.playing_game = False
            settings.game_over = False
        elif page_id == "one player":
            settings.main_menu = True
            settings.playing_game = False
            settings.game_over = False

    def draw(self):
        # Draw all elements
        settings.screen.blits(self.text_elements)
        settings.screen.blits(self.button_elements)
        self.text_elements = []
        self.button_elements = []