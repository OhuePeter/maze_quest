# systems/particles.py

import random
import pygame

class Particle:

    def __init__(self, x, y):

        self.x = x
        self.y = y

        self.vx = random.uniform(-80, 80)
        self.vy = random.uniform(-80, 80)

        self.life = 1.0

        self.radius = random.randint(2, 5)

    def update(self, dt):

        self.x += self.vx * dt
        self.y += self.vy * dt

        self.life -= dt

    def draw(self, surface):

        if self.life <= 0:
            return

        alpha = int(255 * self.life)

        particle_surface = pygame.Surface(
            (20, 20),
            pygame.SRCALPHA
        )

        pygame.draw.circle(
            particle_surface,
            (0, 255, 180, alpha),
            (10, 10),
            self.radius
        )

        surface.blit(
            particle_surface,
            (self.x, self.y)
        )
    

class ParticleSystem:

    def __init__(self):

        self.particles = []

    def emit(self, x, y, amount=15):

        for _ in range(amount):

            self.particles.append(
                Particle(x, y)
            )

    def update(self, dt):

        for particle in self.particles:
            particle.update(dt)

        self.particles = [
            p for p in self.particles
            if p.life > 0
        ]

    def draw(self, surface):

        for particle in self.particles:
            particle.draw(surface)
