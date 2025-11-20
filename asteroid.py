import circleshape
import constants
import pygame
from logger import log_event
import random

class Asteroid(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, constants.LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            split_asteroids_angle = random.uniform(20, 50)
            split_asteroid_1_vector = self.velocity.rotate(split_asteroids_angle)
            split_asteroid_2_vector = self.velocity.rotate(-split_asteroids_angle)
            split_asteroids_radius = self.radius - constants.ASTEROID_MIN_RADIUS
            split_asteroid_1 = Asteroid(self.position.x, self.position.y, split_asteroids_radius)
            split_asteroid_2 = Asteroid(self.position.x, self.position.y, split_asteroids_radius)
            split_asteroid_1.velocity = split_asteroid_1_vector * 1.2
            split_asteroid_2.velocity = split_asteroid_2_vector * 1.2



