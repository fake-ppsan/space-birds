import pygame

pygame.font.init()


class Button:

    def __init__(
        self,
        x,
        y,
        width,
        height,
        text='',
        font_size=36,
        bg_color=(0, 0, 0),
        text_color=(255, 255, 255),
        callback=None
    ):

        self.rect = pygame.Rect(x, y, width, height)

        # Store original size
        self.base_width = width
        self.base_height = height

        self.text = text
        self.font_size = font_size
        self.font = pygame.font.SysFont("bahnschrift", self.font_size)

        self.base_font_size = font_size  # Store the original font size

        self.text_color = text_color

        self.hover = False
        self.callback = callback
        self.pressed = False

        self.bg_color = pygame.Color(bg_color)
        self.hover_color = pygame.Color(
            min(self.bg_color.r + 40, 255),
            min(self.bg_color.g + 40, 255),
            min(self.bg_color.b + 40, 255),
        )

        self.current_color = pygame.Color(bg_color)

        self.current_size = 1.0
        self.hover_size = 1.08
        self.pressed_size = 0.9

        # Color interpolation
        self.t = 0.0
        self.transition_speed = 8.0

    def update(self, mouse_pos):
        self.hover = self.rect.collidepoint(mouse_pos)

    def draw(self, screen, dt):

        # ---------- Color interpolation ----------

        if self.hover:
            self.t += self.transition_speed * dt
        else:
            self.t -= self.transition_speed * dt

        self.t = max(0.0, min(1.0, self.t))

        self.current_color = self.bg_color.lerp(self.hover_color, self.t)

        # ---------- Size interpolation ----------
        if self.pressed:
            target_size = self.pressed_size
        elif self.hover:
            target_size = self.hover_size
        else:
            target_size = 1.0

        self.current_size += (
            target_size - self.current_size
        ) * self.transition_speed * dt

        scaled_font_size = int(self.base_font_size * self.current_size)
        scaled_font_size = max(scaled_font_size, 1)  # Ensure font size is at least 1

        self.font = pygame.font.SysFont("bahnschrift", scaled_font_size)

        # ---------- Build temporary rect ----------

        scaled_width = int(self.base_width * self.current_size)
        scaled_height = int(self.base_height * self.current_size)

        draw_rect = pygame.Rect(0, 0, scaled_width, scaled_height)
        draw_rect.center = self.rect.center

        shadow_rect = draw_rect.copy()
        shadow_rect.move_ip(4, 4)

        border_rect = draw_rect.inflate(4, 4)

        # ---------- Draw ----------

        pygame.draw.rect(
            screen,
            (0, 0, 0),
            shadow_rect,
            border_radius=12,
        )

        pygame.draw.rect(
            screen,
            (255, 255, 255),
            border_rect,
            border_radius=12,
        )

        pygame.draw.rect(
            screen,
            self.current_color,
            draw_rect,
            border_radius=12,
        )

        text_surface = self.font.render(
            self.text,
            True,
            self.text_color,
        )

        text_rect = text_surface.get_rect(center=draw_rect.center)

        screen.blit(text_surface, text_rect)

    def handle_event(self, event):

        if (
            event.type == pygame.MOUSEBUTTONDOWN
            and event.button == 1
            and self.hover
        ):

            self.pressed = True
        
        if event.type == pygame.MOUSEBUTTONUP and event.button == 1 and self.hover:
            if self.callback:
                self.callback()
                return self.callback()  # Call the callback function if it exists
            self.pressed = False
        
        if not self.hover:
            self.pressed = False    