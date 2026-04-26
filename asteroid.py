import pygame
import random
from circleshape import *
from constants import *
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        ran_num = random.uniform(20, 50)
        new_asteroid_a_rotation = self.velocity.rotate(ran_num)
        new_asteroid_b_rotation = self.velocity.rotate(-ran_num)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid_a = Asteroid(self.position[0], self.position[1], new_radius)
        asteroid_b = Asteroid(self.position[0], self.position[1], new_radius)
        asteroid_a.velocity = new_asteroid_a_rotation * 1.2
        asteroid_b.velocity = new_asteroid_b_rotation * 1.2