import sys
import pygame as pg
import constants as c
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shoot import Shot


def main():
    pg.init()
    screen = pg.display.set_mode((c.SCREEN_WIDTH, c.SCREEN_HEIGHT))
    clock = pg.time.Clock()
    asteroids = pg.sprite.Group()
    shots = pg.sprite.Group()
    updatable = pg.sprite.Group()
    drawable = pg.sprite.Group()
    Player.containers = (updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    player = Player(c.SCREEN_WIDTH/2, c.SCREEN_HEIGHT/2)
    field = AsteroidField()
    dt = 0

    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                return
    
        updatable.update(dt)

        for a in asteroids:
            if a.collision(player):
                print("Game over!")
                # pg.quit()
                sys.exit()

            for b in shots:
                if a.collision(b):
                    b.kill()
                    a.split()

        screen.fill("black")
        for d in drawable:
            d.draw(screen)
        pg.display.flip()

        dt = clock.tick(60)/1000


if __name__ == "__main__":
    main()
