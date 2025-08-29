import pygame
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS
import random

class Asteroid(CircleShape):
    def __init__(self,x,y,radius):
        super().__init__(x,y,radius)
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius)
    def update(self, dt):
        self.position += (self.velocity * dt)
    def split(self):
        if self.radius > ASTEROID_MIN_RADIUS:
            random_angle = random.uniform(20,50)
            split_1 = Asteroid(self.position.x, self.position.y, (self.radius-20))
            split_1.velocity = pygame.math.Vector2.rotate(self.velocity, random_angle)
            split_2 = Asteroid(self.position.x, self.position.y, (self.radius -20))
            split_2.velocity = pygame.math.Vector2.rotate(self.velocity, -random_angle)
            
        else:
            return
        