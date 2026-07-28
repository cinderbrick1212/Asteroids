from player import Player
import pygame
from logger import log_state
from constants import PLAYER_RADIUS, SCREEN_HEIGHT, SCREEN_WIDTH


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0.0
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2

    # Create the groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    # Add the Player class to the groups before instantiating the player
    Player.containers = (updatable, drawable)

    # Create the player instance
    player = Player(x, y, PLAYER_RADIUS)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # Update all objects in the updatable group
        updatable.update(dt)

        # Clear the screen
        screen.fill("black")

        # Draw all objects in the drawable group
        for obj in drawable:
            obj.draw(screen)

        pygame.display.flip()
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
