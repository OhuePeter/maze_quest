# ui/hud.py

import pygame
from pathlib import Path

from settings import *

class HUD:

    def __init__(self):

        # -----------------------------
        # Load Logos
        # -----------------------------

        logo_dir = Path("assets/logos")

        try:

            self.queens_logo = pygame.image.load(
                logo_dir / "queens_logo.png"
            )

            self.queens_logo = pygame.transform.smoothscale(
                self.queens_logo,
                (120, 60)
            )

        except:

            self.queens_logo = None

        try:

            self.connected_minds_logo = pygame.image.load(
                logo_dir / "connected_minds_logo.png"
            )

            self.connected_minds_logo = pygame.transform.smoothscale(
                self.connected_minds_logo,
                (120, 60)
            )

        except:

            self.connected_minds_logo = None

        # -----------------------------
        # Fonts
        # -----------------------------

        self.title_font = pygame.font.SysFont(
            FONT_NAME,
            26,
            bold=True
        )

        self.body_font = pygame.font.SysFont(
            FONT_NAME,
            22
        )

        self.small_font = pygame.font.SysFont(
            FONT_NAME,
            16
        )

    def draw(
            self,
            screen,
            level,
            score,
            remaining,
            timer_text,
            wall_hits
        ):

            # -----------------------------
            # Background Panel
            # -----------------------------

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

            # -----------------------------
            # Title
            # -----------------------------

            title = self.title_font.render(
                "Connected Minds",
                True,
                NEON_BLUE
            )

            screen.blit(
                title,
                (1010, 15)
            )

            subtitle = self.small_font.render(
                "NeuroMaze Rehabilitation",
                True,
                WHITE
            )

            screen.blit(
                subtitle,
                (1010, 45)
            )

            # -----------------------------
            # Session Metrics
            # -----------------------------

            section_title = self.body_font.render(
                "Session Metrics",
                True,
                NEON_GREEN
            )

            screen.blit(
                section_title,
                (1010, 90)
            )

            metrics = [

                f"Level: {level}",

                f"Coins: {score}",

                f"Remaining: {remaining}",

                f"Time: {timer_text}",

                f"Wall Hits: {wall_hits}"
            ]

            y = 130

            for item in metrics:

                text = self.body_font.render(
                    item,
                    True,
                    WHITE
                )

                screen.blit(
                    text,
                    (1010, y)
                )

                y += 35

            # -----------------------------
            # Progress Bar
            # -----------------------------

            self.draw_progress(
                screen,
                level
            )

            # -----------------------------
            # Research Partner Logos
            # -----------------------------

            logo_title = self.body_font.render(
                "Research Partners",
                True,
                NEON_GREEN
            )

            screen.blit(
                logo_title,
                (1010, 410)
            )

            if self.queens_logo:

                screen.blit(
                    self.queens_logo,
                    (1030, 448)
                )

            if self.connected_minds_logo:

                screen.blit(
                    self.connected_minds_logo,
                    (1030, 520)
                )

            # -----------------------------
            # Lab Information
            # -----------------------------

            lab_lines = [

                "Compsci Lab",

                "Vision and Kinematics",

                "Group (ViKinG)",

                "",

                "Queen's University",

                "Kingston, Ontario"
            ]

            y = 560

            for line in lab_lines:

                text = self.body_font.render(
                    line,
                    True,
                    WHITE
                )

                screen.blit(
                    text,
                    (1005, y)
                )

                y += 24

            # -----------------------------
            # Footer
            # -----------------------------

            footer_lines = [

                "Research Prototype",

                "Motor Rehabilitation",

                "Connected Minds Program"
            ]

            y = HEIGHT - 85

            for line in footer_lines:

                text = self.small_font.render(
                    line,
                    True,
                    (180, 180, 180)
                )

                screen.blit(
                    text,
                    (1005, y)
                )

                y += 18

    def draw_progress(
            self,
            screen,
            level
        ):

            label = self.body_font.render(
                "Training Progress",
                True,
                WHITE
            )

            screen.blit(
                label,
                (1010, 318)
            )

            pygame.draw.rect(
                screen,
                (40, 50, 70),
                (1010, 348, 220, 22),
                border_radius=10
            )

            width = int(
                (level / 5) * 220
            )

            pygame.draw.rect(
                screen,
                NEON_GREEN,
                (1010, 348, width, 22),
                border_radius=10
            )

            progress_text = self.small_font.render(
                f"{int((level / 5) * 100)}%",
                True,
                WHITE
            )

            screen.blit(
                progress_text,
                (1100, 376)
            )
