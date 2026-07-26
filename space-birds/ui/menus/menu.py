import pygame

pygame.font.init()

class Menu:
    def __init__(self, screen, font_size=36):
        
        self.screen = screen
        self.buttons = []
        self.active = False
        self.title_font_size = font_size
        self.title_font = pygame.font.SysFont("bahnschrift", self.title_font_size)
        self.title = ""

    def add_button(self, button):
        self.buttons.append(button)

    def update(self, mouse_pos):
        if not self.active:
            return  # Skip updating buttons if the menu is not active
        
        for button in self.buttons:
            button.update(mouse_pos)

    def draw(self, screen, dt):
        if not self.active:
            return  # Skip drawing buttons if the menu is not active
        if self.title == "Paused":
            overlay = pygame.Surface((screen.get_width(), screen.get_height()), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 128))  # Semi-transparent black overlay
            screen.blit(overlay, (0, 0))
        if self.title:
            title_surface = self.title_font.render(self.title, True, (255, 255, 255))
            title_rect = title_surface.get_rect(center=(self.screen.get_width() // 2, self.screen.get_height() * 0.18))
            self.screen.blit(title_surface, title_rect)
        for button in self.buttons:
            button.draw(self.screen, dt)

    def handle_event(self, event):
        if not self.active:
            return  # Skip handling events if the menu is not active
        for button in self.buttons:

            result = button.handle_event(event)

            if result is not None:
                return result  # Return the result of the button's callback if it exists