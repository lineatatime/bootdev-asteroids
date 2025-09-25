import pygame as pg
import constants as c
from circleshape import CircleShape
from shoot import Shot

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, c.PLAYER_RADIUS)
        self.rotation = 0
        self.cooldown = 0
    
    # in the player class
    def triangle(self):
        forward = pg.Vector2(0, 1).rotate(self.rotation)
        right = pg.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        pg.draw.polygon(screen, color="white", points=self.triangle(), width=2)
    
    def rotate(self, dt):
        self.rotation += c.PLAYER_TURN_SPEED * dt
        # return self.rotation

    def shoot(self):
        if self.cooldown > 0:
            return
        self.cooldown = c.PLAYER_SHOOT_COOLDOWN
        shot = Shot(self.position.x, self.position.y)
        shot.velocity = pg.Vector2(0,1).rotate(self.rotation) * c.PLAYER_SHOOT_SPEED
    
    def move(self, dt):
        forward = pg.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * c.PLAYER_SPEED * dt

    def update(self, dt):
        self.cooldown -= dt
        keys = pg.key.get_pressed()

        if keys[pg.K_a]:
            self.rotate(-dt)
        if keys[pg.K_d]:
            self.rotate(dt)
        if keys[pg.K_s]:
            self.move(-dt)
        if keys[pg.K_w]:
            self.move(dt)
        if keys[pg.K_SPACE]:
            self.shoot()