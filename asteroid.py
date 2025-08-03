import pygame

from circleshape import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        px, py = self.position.x, self.position.y
        pygame.draw.circle(screen, "white",(px, py), self.radius)
    
    def update(self, dt):
        self.position += self.velocity * dt