from ui.menus.menu import Menu
from ui.button import Button
import pygame

class PauseMenu(Menu):
    def __init__(self, screen):
        super().__init__(screen, font_size=64)
        self.title = "Paused"
        self.active = False  # Set the menu to be inactive by default

        center_x = screen.get_width() // 2
        button_width = 280
        x = center_x - button_width // 2

        # Create buttons
        resume_button = Button(
            x,
            300,
            button_width,
            70,
            "Resume",
            bg_color=(0, 128, 255),
            callback=self.resume_game,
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

        return_main_menu_button = Button(
            x,
            500,
            button_width,
            70,
            "Main Menu",
            bg_color=(255, 165, 0),
            callback=self.return_to_main_menu,
        )

        # Add buttons to the menu
        self.add_button(resume_button)
        self.add_button(quit_button)
        self.add_button(return_main_menu_button)

    def resume_game(self):
        print("Resuming game...")
        return "resume_game"  # You can return a value to indicate the action taken

    def return_to_main_menu(self):
        print("Returning to main menu...")
        return "return_to_main_menu"  # You can return a value to indicate the action taken

    def quit_game(self):
        print("Quitting game...")
        pygame.quit()
        raise SystemExit