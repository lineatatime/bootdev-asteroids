import pygame as pg
import constants as c
from player import Player

def main():
    pg.init()
    clock = pg.time.Clock()
    dt = 0
    screen = pg.display.set_mode((c.SCREEN_WIDTH, c.SCREEN_HEIGHT))
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                return
        screen.fill("black")
        player = Player(c.SCREEN_WIDTH/2, c.SCREEN_HEIGHT/2)
        player.draw(screen)
        pg.display.flip()
        dt = clock.tick(60)/100
    # print(f"Screen width: {c.SCREEN_WIDTH}")
    # print(f"Screen height: {c.SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
