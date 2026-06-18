# ui/menu.py

import math

import pygame

from settings import *


class MainMenu:

    def __init__(self):

        self.time = 0

        self.title_font = pygame.font.SysFont(
            FONT_NAME,
            84,
            bold=True
        )

        self.button_font = pygame.font.SysFont(
            FONT_NAME,
            34
        )

        self.buttons = []

        self.create_buttons()

    def create_buttons(self):

        center_x = WIDTH // 2

        start_button = pygame.Rect(
            center_x - 150,
            300,
            300,
            70
        )

        quit_button = pygame.Rect(
            center_x - 150,
            400,
            300,
            70
        )

        self.buttons = [
            ("START", start_button),
            ("QUIT", quit_button)
        ]

    def update(self, dt):

        self.time += dt

    def draw_background(self, screen):

        screen.fill(BACKGROUND)

        for i in range(40):

            x = (
                i * 35 +
                math.sin(
                    self.time + i
                ) * 10
            )

            pygame.draw.line(
                screen,
                (20, 80, 120),
                (x, 0),
                (x, HEIGHT),
                1
            )

    def draw_title(self, screen):

        pulse = (
            220 +
            int(
                35 *
                math.sin(
                    self.time * 3
                )
            )
        )

        title_color = (
            0,
            pulse,
            255
        )

        title = self.title_font.render(
            "NEUROMAZE",
            True,
            title_color
        )

        rect = title.get_rect(
            center=(WIDTH // 2, 160)
        )

        screen.blit(
            title,
            rect
        )

    def draw_buttons(self, screen):

        mouse_pos = pygame.mouse.get_pos()

        for text, rect in self.buttons:

            hovered = rect.collidepoint(
                mouse_pos
            )

            color = (
                NEON_GREEN
                if hovered
                else PANEL
            )

            pygame.draw.rect(
                screen,
                color,
                rect,
                border_radius=12
            )

            pygame.draw.rect(
                screen,
                NEON_BLUE,
                rect,
                2,
                border_radius=12
            )

            label = self.button_font.render(
                text,
                True,
                WHITE
            )

            label_rect = label.get_rect(
                center=rect.center
            )

            screen.blit(
                label,
                label_rect
            )

    def draw(self, screen):

        self.draw_background(screen)
        self.draw_title(screen)
        self.draw_buttons(screen)

    def handle_event(self, event):

        if event.type == pygame.MOUSEBUTTONDOWN:

            pos = pygame.mouse.get_pos()

            for text, rect in self.buttons:

                if rect.collidepoint(pos):

                    if text == "START":
                        return "start"

                    if text == "QUIT":
                        return "quit"

        return None