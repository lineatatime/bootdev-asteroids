import pygame as pg
import constants as c
from player import Player


def main():
    pg.init()
    screen = pg.display.set_mode((c.SCREEN_WIDTH, c.SCREEN_HEIGHT))
    clock = pg.time.Clock()
    updatable = pg.sprite.Group()
    drawable = pg.sprite.Group()
    Player.containers = (updatable, drawable)
    player = Player(c.SCREEN_WIDTH/2, c.SCREEN_HEIGHT/2)
    dt = 0

    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                return
    
        updatable.update(dt)

        screen.fill("black")
        for d in drawable:
            d.draw(screen)
        pg.display.flip()

        dt = clock.tick(60)/1000


if __name__ == "__main__":
    main()
