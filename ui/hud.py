# ui/hud.py

import pygame

from settings import *


class HUD:

    def __init__(self):

        self.title_font = pygame.font.SysFont(
            FONT_NAME,
            28,
            bold=True
        )

        self.body_font = pygame.font.SysFont(
            FONT_NAME,
            22
        )

    def draw(
        self,
        screen,
        level,
        score,
        remaining
    ):

        panel = pygame.Rect(
            980,
            0,
            300,
            HEIGHT
        )

        pygame.draw.rect(
            screen,
            PANEL,
            panel
        )

        pygame.draw.line(
            screen,
            NEON_BLUE,
            (980, 0),
            (980, HEIGHT),
            3
        )

        title = self.title_font.render(
            "NeuroMaze",
            True,
            NEON_BLUE
        )

        screen.blit(
            title,
            (1030, 40)
        )

        metrics = [
            f"Level: {level}",
            f"Coins: {score}",
            f"Remaining: {remaining}"
        ]

        y = 120

        for item in metrics:

            text = self.body_font.render(
                item,
                True,
                WHITE
            )

            screen.blit(
                text,
                (1020, y)
            )

            y += 40

        self.draw_progress(
            screen,
            level
        )

    def draw_progress(
        self,
        screen,
        level
    ):

        pygame.draw.rect(
            screen,
            (40, 50, 70),
            (1020, 300, 200, 20),
            border_radius=10
        )

        width = int(
            (level / 5) * 200
        )

        pygame.draw.rect(
            screen,
            NEON_GREEN,
            (1020, 300, width, 20),
            border_radius=10
        )

        label = self.body_font.render(
            "Training Progress",
            True,
            WHITE
        )

        screen.blit(
            label,
            (1020, 265)
        )