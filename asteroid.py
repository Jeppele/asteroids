import pygame
from logger import log_event
from circleshape import CircleShape
from constants import *
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20, 50)
            first_new_asteroid_velocity = self.velocity.rotate(random_angle)
            second_new_asteroid_velocity = self.velocity.rotate(-random_angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            first_new_asteroid = Asteroid(
                x=self.position.x,
                y=self.position.y,
                radius=new_radius
            )
            second_new_asteroid = Asteroid(
                x=self.position.x,
                y=self.position.y,
                radius=new_radius
            )
            first_new_asteroid.velocity = first_new_asteroid_velocity * 1.2
            second_new_asteroid.velocity = second_new_asteroid_velocity * 1.2