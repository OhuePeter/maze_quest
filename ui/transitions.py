# ui/transitions.py

import pygame

from settings import WIDTH, HEIGHT

class FadeTransition:
    
    def __init__(self):

        self.alpha = 0

        self.active = False

        self.speed = 300

    def start(self):

        self.alpha = 255

        self.active = True

    def update(self, dt):

        if not self.active:
            return

        self.alpha -= self.speed * dt

        if self.alpha <= 0:

            self.alpha = 0

            self.active = False

    def draw(self, surface):

        if not self.active:
            return

        fade = pygame.Surface(
            (WIDTH, HEIGHT)
        )

        fade.set_alpha(
            int(self.alpha)
        )

        fade.fill((0, 0, 0))

        surface.blit(
            fade,
            (0, 0)
        )
