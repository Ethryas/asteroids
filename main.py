import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from shot import Shot
from asteroidfield import *



def main():
    pygame.init()
    game_clock = pygame.time.Clock()
    dt = 0
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    updateables = pygame.sprite.Group()
    drawables = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Asteroid.containers = (updateables, drawables, asteroids)
    Player.containers = (updateables, drawables)
    AsteroidField.containers = (updateables)
    Shot.containers = (updateables, drawables, shots)
    field = AsteroidField()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updateables.update(dt)
        for asteroid in asteroids:
            if asteroid.is_smashed(player):
                print("Game over!")
                exit()
            for shot in shots:
                if asteroid.is_smashed(shot):
                    shot.kill()
                    asteroid.split()
                    break
        for drawable in drawables:
            drawable.draw(screen)
        pygame.display.flip()
        dt = game_clock.tick(60) / 1000

if __name__ == "__main__":
    main()
