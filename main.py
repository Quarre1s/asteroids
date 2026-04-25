import pygame
import constants
import player
import circleshape
from logger import log_state



def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")

    pygame.init()

    clock = pygame.time.Clock()
    dt = 0
    running = True
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    player.Player.containers = (updatable, drawable)
    screen = pygame.display.set_mode(
       (constants.SCREEN_WIDTH,
        constants.SCREEN_HEIGHT)
        )
    player1 = player.Player(
       (constants.SCREEN_WIDTH / 2),
       (constants.SCREEN_HEIGHT / 2)
       )
    
    while running:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
             return
        screen.fill("black")
        updatable.update(dt)
        for obj in drawable:
           obj.draw(screen)
        # player1.draw(screen)
        pygame.display.flip()
        clock.tick(60)
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
