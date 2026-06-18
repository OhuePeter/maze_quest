# world/tilemap.py

import pygame

from settings import *


class TileMap:

    def __init__(self, parsed_level):

        self.walls = parsed_level["walls"]
        self.coins = parsed_level["coins"]
        self.exit_pos = parsed_level["exit"]

    def draw(self, screen):

        self.draw_walls(screen)
        self.draw_coins(screen)
        self.draw_exit(screen)

    def draw_walls(self, screen):

        for x, y in self.walls:

            rect = pygame.Rect(
                x * TILE_SIZE,
                y * TILE_SIZE,
                TILE_SIZE,
                TILE_SIZE
            )

            pygame.draw.rect(
                screen,
                WALL_COLOR,
                rect,
                border_radius=6
            )

            pygame.draw.rect(
                screen,
                NEON_BLUE,
                rect,
                2,
                border_radius=6
            )

    def draw_coins(self, screen):

        for x, y in self.coins:

            center = (
                x * TILE_SIZE + TILE_SIZE // 2,
                y * TILE_SIZE + TILE_SIZE // 2
            )

            pygame.draw.circle(
                screen,
                (255, 215, 0),
                center,
                8
            )

    def draw_exit(self, screen):

        if not self.exit_pos:
            return

        x, y = self.exit_pos

        rect = pygame.Rect(
            x * TILE_SIZE,
            y * TILE_SIZE,
            TILE_SIZE,
            TILE_SIZE
        )

        pygame.draw.rect(
            screen,
            NEON_GREEN,
            rect,
            border_radius=6
        )

        pygame.draw.rect(
            screen,
            WHITE,
            rect,
            2,
            border_radius=6
        )