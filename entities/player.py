# entities/player.py

import pygame

from settings import (
TILE_SIZE,
PLAYER_SPEED,
PLAYER_COLOR,
WHITE
)

class Player:

    def __init__(self, x, y):

        self.x = float(x)
        self.y = float(y)

        self.size = int(TILE_SIZE * 0.6)

        self.speed = PLAYER_SPEED

        self.rect = pygame.Rect(
            int(self.x),
            int(self.y),
            self.size,
            self.size
        )

    def update(self, dt, collision_system):

        keys = pygame.key.get_pressed()

        dx = 0
        dy = 0

        if keys[pygame.K_w]:
            dy -= self.speed * dt

        if keys[pygame.K_s]:
            dy += self.speed * dt

        if keys[pygame.K_a]:
            dx -= self.speed * dt

        if keys[pygame.K_d]:
            dx += self.speed * dt

        return collision_system.move(
            self,
            dx,
            dy
        )

    def draw(self, surface):

        glow_radius = self.size + 10

        glow_surface = pygame.Surface(
            (glow_radius * 2, glow_radius * 2),
            pygame.SRCALPHA
        )

        pygame.draw.circle(
            glow_surface,
            (0, 255, 180, 40),
            (glow_radius, glow_radius),
            glow_radius
        )

        surface.blit(
            glow_surface,
            (
                self.rect.centerx - glow_radius,
                self.rect.centery - glow_radius
            )
        )

        pygame.draw.circle(
            surface,
            PLAYER_COLOR,
            self.rect.center,
            self.size // 2
        )

        pygame.draw.circle(
            surface,
            WHITE,
            self.rect.center,
            self.size // 2,
            2
        )

