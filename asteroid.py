import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, surface):
        color = "white"
        pygame.draw.circle(surface, color, self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position = self.position + (self.velocity * dt)

    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return 

        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20, 50)
            first_velocity = self.velocity.rotate(random_angle)
            secounds_velocity = self.velocity.rotate(random_angle*-1)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            first_new_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
            secnd_new_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
            first_new_asteroid.velocity = first_velocity*1.2
            secnd_new_asteroid.velocity = secounds_velocity*1.2


