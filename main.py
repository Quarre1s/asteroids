import pygame
import sys
from constants import *
from player import *
from asteroid import *
from asteroidfield import *
from shot import *
import circleshape
from logger import log_state, log_event



def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()

    clock = pygame.time.Clock()
    dt = 0
    running = True
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (updatable, drawable, shots)
    screen = pygame.display.set_mode(
       (SCREEN_WIDTH,
        SCREEN_HEIGHT)
        )
    field = AsteroidField()
    player1 = Player(
       (SCREEN_WIDTH / 2),
       (SCREEN_HEIGHT / 2)
       )
    
    while running:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
             return
        screen.fill("black")
        updatable.update(dt)
        for asteroid in asteroids:
           for shot in shots:
              if shot.collides_with(asteroid):
                 log_event("asteroid_shot")
                 shot.kill()
                 asteroid.split()
           if player1.collides_with(asteroid):
              log_event("player_hit")
              print("Game over!")
              sys.exit()
        for obj in drawable:
           obj.draw(screen)
        pygame.display.flip()
        clock.tick(60)
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
