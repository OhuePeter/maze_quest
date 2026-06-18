# systems/collision.py

from entities import player
import pygame
from settings import TILE_SIZE

class CollisionSystem:

    def __init__(self, walls):

        self.wall_rects = []

        for x, y in walls:

            wall = pygame.Rect(
                x * TILE_SIZE,
                y * TILE_SIZE,
                TILE_SIZE,
                TILE_SIZE
            )
            
            self.wall_rects.append(wall)        

    def move(self, player, dx, dy):

        hit = False

        # Move horizontally
        player.x += dx
        player.rect.x = int(player.x)

        for wall in self.wall_rects:

            if player.rect.colliderect(wall):

                if dx > 0:
                    player.rect.right = wall.left

                elif dx < 0:
                    player.rect.left = wall.right

                player.x = player.rect.x
                hit = True

        # Move vertically
        player.y += dy
        player.rect.y = int(player.y)

        for wall in self.wall_rects:

            if player.rect.colliderect(wall):

                if dy > 0:
                    player.rect.bottom = wall.top

                elif dy < 0:
                    player.rect.top = wall.bottom

                player.y = player.rect.y
                hit = True

        return hit
