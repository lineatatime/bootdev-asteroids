import pygame as pg
import constants as c
from circleshape import CircleShape

class Shot(CircleShape):
    def __init__(self, x, y, radius=c.SHOT_RADIUS):
        super().__init__(x, y, c.SHOT_RADIUS)
    
    def draw(self, screen):
        pg.draw.circle(screen, color="white", center=self.position, radius=self.radius, width=2)
    
    def update(self, dt):
        self.position += self.velocity * dt