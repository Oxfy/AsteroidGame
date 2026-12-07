import random

import pygame

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface):
        self.screen = screen
        pygame.draw.circle(self.screen, 'white', self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <=ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            first_rotation = self.velocity.rotate(angle)
            second_rotation = self.velocity.rotate(-angle)
            self.radius = self.radius - ASTEROID_MIN_RADIUS
            asteroid_smaller_1 = Asteroid(self.position.x, self.position.y, self.radius)
            asteroid_smaller_2 = Asteroid(self.position.x, self.position.y, self.radius)
            asteroid_smaller_1.velocity = self.velocity * 1.2
            asteroid_smaller_2.velocity = self.velocity * 1.2
            asteroid_smaller_1.velocity =+ first_rotation
            asteroid_smaller_2.velocity =+ second_rotation
