from ui.menus.menu import Menu
from ui.button import Button
import pygame

class MainMenu(Menu):

    def __init__(self, screen):
        super().__init__(screen, font_size = 64)
        self.title = "Space Birds"
        self.active = True  # Set the menu to be active by default

        center_x = screen.get_width() // 2
        button_width = 280
        x = center_x - button_width // 2

        # Create buttons
        play_button = Button(
            x,
            300,
            button_width,
            70,
            "Play",
            bg_color=(0, 128, 255),
            callback=self.start_game,
        )

        quit_button = Button(
            x,
            400,
            button_width,
            70,
            "Quit",
            bg_color=(255, 0, 0),
            callback=self.quit_game,
        )

        # Add buttons to the menu
        self.add_button(play_button)
        self.add_button(quit_button)

    def start_game(self):
        print("Starting game...")
        return "start_game"  # You can return a value to indicate the action taken

    def quit_game(self):
        print("Quitting game...")
        pygame.quit()
        raise SystemExit