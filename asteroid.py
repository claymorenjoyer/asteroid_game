from circleshape import CircleShape
import pygame
from constants import LINE_WIDTH,ASTEROID_MIN_RADIUS
from logger import log_event
import random

class Asteroid(CircleShape):
    
    def __init__(self, x, y, radius):
        super().__init__(x,y,radius)
    
    def draw(self,screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH )

    def update(self,dt):
        self.position += self.velocity * dt

    def split(self):
        log_event("asteroid_split")
        angle = random.uniform(20,50)
        first_vec = self.velocity.rotate(angle)
        second_vec = self.velocity.rotate(-angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        self.kill()

        astero1 = Asteroid(self.position.x,self.position.y,new_radius)
        astero2 = Asteroid(self.position.x,self.position.y,new_radius)
        astero1.velocity = 1.2 * first_vec
        astero2.velocity = 1.2 * second_vec



